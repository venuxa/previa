"""Descarga los datos gratuitos de Football-Data.co.uk y crea datos.json para Previa."""
import csv, io, json, re, sys, time, unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

BASE = "https://www.football-data.co.uk/"
SALIDA = Path("datos.json")
CHILE, LONDRES = ZoneInfo("America/Santiago"), ZoneInfo("Europe/London")

# Código: (nombre, página donde está el enlace)
LIGAS = {
    "E0": ("Premier League", "englandm.php"), "SP1": ("LaLiga", "spainm.php"),
    "I1": ("Serie A", "italym.php"), "D1": ("Bundesliga", "germanym.php"),
    "F1": ("Ligue 1", "francem.php"), "P1": ("Liga de Portugal", "portugalm.php"),
    "N1": ("Eredivisie", "netherlandsm.php"), "B1": ("Liga de Bélgica", "belgiumm.php"),
    "SC0": ("Premiership de Escocia", "scotlandm.php"),
    "T1": ("Superliga de Turquía", "turkeym.php"), "G1": ("Superliga de Grecia", "greecem.php"),
}
EXTRA = {"ARG": ("Argentina", "argentina.php"), "BRA": ("Brasil", "brazil.php"), "MEX": ("México", "mexico.php")}
PAISES = {"Argentina": "Argentina", "Brazil": "Brasil", "Mexico": "México"}


def bajar(url):
    for intento in range(3):
        try:
            pedido = Request(url, headers={"User-Agent": "Mozilla/5.0 (Previa, uso personal)"})
            with urlopen(pedido, timeout=40) as r:
                b = r.read()
            try:
                return b.decode("utf-8-sig")
            except UnicodeDecodeError:
                return b.decode("latin-1")
        except Exception as e:
            error = e
            if getattr(e, "code", 500) in (400, 401, 403, 404):
                break
            time.sleep(3 * (intento + 1))
    raise RuntimeError(f"{url}: {error}")


def filas(texto):
    texto = texto.lstrip("\ufeff")
    r = list(csv.DictReader(io.StringIO(texto)))
    if not r or "Date" not in r[0]:
        raise RuntimeError("no es un archivo de partidos")
    return [{(k or "").strip(): (v or "").strip() if isinstance(v, str) else "" for k, v in x.items()} for x in r]


def tabla(url, pagina, final):
    """Prueba la dirección habitual. Si cambió, busca el enlace en su página."""
    try:
        return filas(bajar(url))
    except Exception:
        enlaces = re.findall(r'href=["\']?([^"\'> ]+\.csv)', bajar(BASE + pagina), re.I)
        bueno = next((x for x in enlaces if x.lower().endswith(final.lower())), None)
        if not bueno:
            raise
        return filas(bajar(urljoin(BASE, bueno)))


def fecha(t):
    for f in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(t, f)
        except ValueError:
            pass
    return None


def limpia(t):
    return re.sub(r"[;\n|]", " ", t or "")


def clave(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", t)


def suma(x, a, b):
    return "" if not x.get(a) else str(int(float(x[a])) + int(float(x.get(b) or 0)))


def jugados(rs):
    o = []
    for x in rs:
        f, h, a = fecha(x.get("Date", "")), x.get("HomeTeam") or x.get("Home"), x.get("AwayTeam") or x.get("Away")
        g, k = x.get("FTHG") or x.get("HG"), x.get("FTAG") or x.get("AG")
        if not (f and h and a and g and k):
            continue
        o.append(";".join([f"{f:%Y-%m-%d}", limpia(h), limpia(a), str(int(float(g))), str(int(float(k)))]
                          + [x.get(c, "") for c in ("HS", "AS", "HST", "AST", "HC", "AC")]
                          + [suma(x, "HY", "HR"), suma(x, "AY", "AR"), limpia(x.get("Referee", ""))]))
    return o


def proximos(rs, ahora):
    o = []
    for x in rs:
        f, h, a = fecha(x.get("Date", "")), x.get("HomeTeam") or x.get("Home"), x.get("AwayTeam") or x.get("Away")
        if x.get("Div"):
            if x["Div"] not in LIGAS:
                continue
            n = LIGAS[x["Div"]][0]
        elif x.get("Country") in PAISES:
            n = f"{PAISES[x['Country']]}, {x.get('League', '')}"
        else:
            continue
        if not (f and h and a):
            continue
        try:
            t = datetime.strptime(x.get("Time") or "", "%H:%M")
            c = f.replace(hour=t.hour, minute=t.minute, tzinfo=LONDRES).astimezone(CHILE)
        except ValueError:
            c = f.replace(hour=12, tzinfo=CHILE)
        if c < ahora - timedelta(days=1):
            continue
        q = [x.get("Max" + s) or x.get("B365" + s) or "" for s in "HDA"] + [x.get("Avg" + s, "") for s in "HDA"] + [x.get("Referee", "")]
        o.append(";".join(map(limpia, [n, f"{c:%Y-%m-%dT%H:%M}", h, a] + q)))
    return o


LOL_API = "https://lol.fandom.com/api.php"


def lol(ahora):
    """Partidos de LoL de Leaguepedia: resultados de 5 meses y calendario de 3 semanas."""
    from urllib.parse import urlencode
    desde, hasta = ahora - timedelta(days=150), ahora + timedelta(days=21)
    o, offset = [], 0
    while offset < 5000:
        url = LOL_API + "?" + urlencode({
            "action": "cargoquery", "format": "json", "limit": 500, "offset": offset,
            "tables": "MatchSchedule", "order_by": "DateTime_UTC",
            "fields": "Team1,Team2,Team1Score,Team2Score,DateTime_UTC,BestOf,OverviewPage",
            "where": f"DateTime_UTC > '{desde:%Y-%m-%d}' AND DateTime_UTC < '{hasta:%Y-%m-%d}'"})
        for espera in (30, 60, 90, 0):
            d = json.loads(bajar(url))
            if "error" not in d:
                break
            info = d["error"].get("info", "error de Leaguepedia")
            if "rate" not in info.lower() or not espera:
                raise RuntimeError(info)
            time.sleep(espera)
        rs = [x.get("title", {}) for x in d.get("cargoquery", [])]
        for x in rs:
            t1, t2, f = x.get("Team1") or "", x.get("Team2") or "", x.get("DateTime UTC") or x.get("DateTime_UTC") or ""
            if not (t1 and t2 and f) or "TBD" in (t1, t2):
                continue
            torneo = re.sub(r"\s+", " ", (x.get("OverviewPage") or "").replace("/", " ").replace("_", " ")).strip()
            o.append(";".join(map(limpia, [f[:16], torneo, t1, t2, x.get("Team1Score") or "", x.get("Team2Score") or "", x.get("BestOf") or ""])))
        if len(rs) < 500:
            break
        offset += 500
        time.sleep(4)
    return o


ODDS_API = "https://api.oddspapi.io/v4/"


def odds_get(ruta, **params):
    import os
    from urllib.parse import urlencode
    clave = os.environ.get("ODDSPAPI_KEY", "")
    if not clave:
        raise RuntimeError("falta el secreto ODDSPAPI_KEY")
    url = ODDS_API + ruta + "?" + urlencode(dict(params, apiKey=clave))
    try:
        return json.loads(bajar(url))
    except RuntimeError as e:
        raise RuntimeError(str(e).replace(clave, "***"))


def es_valorant(x):
    t = " ".join(str(x.get(k) or "") for k in ("categoryName", "category", "tournamentName", "sportName", "slug"))
    return "valorant" in t.lower() or "vct" in t.lower()


def marcador(x):
    for a, b in (("participant1Score", "participant2Score"), ("homeScore", "awayScore")):
        if x.get(a) is not None and x.get(b) is not None:
            return str(x[a]), str(x[b])
    s = x.get("scores") or {}
    if isinstance(s, dict):
        r = s.get("result") or s.get("final") or {}
        if isinstance(r, dict) and r.get("participant1") is not None:
            return str(r["participant1"]), str(r.get("participant2", ""))
    return "", ""


def cuotas(x, pref=("181", "187975")):
    """Cuota de ganador de Pinnacle, si viene."""
    libros = x.get("bookmakerOdds") or {}
    libro = libros.get("pinnacle") or next(iter(libros.values()), None) or {}
    mercados = libro.get("markets") or {}
    for mid in list(pref) + list(mercados):
        m = mercados.get(mid)
        if not m:
            continue
        p = [o.get("players", {}).get("0", {}).get("price") for o in (m.get("outcomes") or {}).values()]
        p = [v for v in p if v]
        if len(p) == 2:
            return str(p[0]), str(p[1])
    return "", ""


def deporte(ahora, viejo, sport, filtro, pref, nombre):
    hoy = ahora.date()
    fx = odds_get("fixtures", sportId=sport, **{"from": f"{hoy - timedelta(days=4)}", "to": f"{hoy + timedelta(days=5)}"}) or []
    fx = [x for x in fx if filtro(x)]
    filas = {}
    for l in viejo.split("\n"):
        c = l.split(";")
        if len(c) >= 8:
            filas[c[8] if len(c) > 8 else c[0] + c[2] + c[3]] = l
    tids = sorted({str(x.get("tournamentId")) for x in fx if x.get("tournamentId") and x.get("startTime", "") > ahora.strftime("%Y-%m-%dT%H:%M")})
    odds = {}
    if tids:
        time.sleep(2)
        r = odds_get("odds-by-tournaments", bookmaker="pinnacle", tournamentIds=",".join(tids[:10])) or []
        for x in (r if isinstance(r, list) else r.get("data", [])):
            odds[str(x.get("fixtureId"))] = cuotas(x, pref)
    for x in fx:
        fid = str(x.get("fixtureId"))
        a, b = marcador(x)
        ca, cb = odds.get(fid, ("", ""))
        if not ca and fid in filas:
            v = filas[fid].split(";")
            ca, cb = v[6], v[7]
        f = (x.get("startTime") or "")[:16].replace("T", " ")
        filas[fid] = ";".join(map(limpia, [f, x.get("tournamentName") or nombre, x.get("participant1Name") or "", x.get("participant2Name") or "", a, b, ca, cb, fid]))
    corte = f"{hoy - timedelta(days=200)}"
    return sorted(l for l in filas.values() if l[:10] >= corte)


HL = "https://soccer.highlightly.net/matches"


def hl_get(params):
    import os
    from urllib.parse import urlencode
    clave = os.environ.get("HIGHLIGHTLY_KEY", "")
    if not clave:
        raise RuntimeError("falta el secreto HIGHLIGHTLY_KEY")
    pedido = Request(HL + "?" + urlencode(params), headers={"x-rapidapi-key": clave, "User-Agent": "Mozilla/5.0 (Previa)"})
    with urlopen(pedido, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))


def chile(ahora):
    """Primera División de Chile desde Highlightly: temporada actual y anterior."""
    jug, prox = [], []
    for temporada in (ahora.year - 1, ahora.year):
        offset = 0
        while True:
            d = hl_get({"countryCode": "CL", "leagueName": "Primera División", "season": temporada,
                        "limit": 100, "offset": offset})
            datos = d.get("data", [])
            for x in datos:
                try:
                    f = datetime.fromisoformat(x["date"].replace("Z", "+00:00")).astimezone(CHILE)
                except Exception:
                    continue
                h, a = x.get("homeTeam", {}).get("name", ""), x.get("awayTeam", {}).get("name", "")
                st = x.get("state", {}) or {}
                desc = st.get("description", "")
                sc = (st.get("score") or {}).get("current") or ""
                if desc.startswith("Finished") and "-" in sc:
                    g, k = [s.strip() for s in sc.split("-", 1)]
                    jug.append(";".join(map(limpia, [f"{f:%Y-%m-%d}", h, a, g, k] + [""] * 9)))
                elif desc in ("Not started", "To be announced") and f >= ahora - timedelta(hours=3) and f <= ahora + timedelta(days=21):
                    prox.append(";".join(map(limpia, ["Chile, Primera División", f"{f:%Y-%m-%dT%H:%M}", h, a] + [""] * 7)))
            offset += len(datos)
            total = (d.get("pagination") or {}).get("totalCount", 0)
            if not datos or offset >= total or offset >= 1000:
                break
            time.sleep(1)
    return sorted(set(jug)), sorted(set(prox))



def valorant(ahora, viejo):
    return deporte(ahora, viejo, 18, es_valorant, ("181", "187975"), "Valorant")


def es_tour(x):
    t = " ".join(str(x.get(k) or "") for k in ("categoryName", "tournamentName")).upper()
    return ("ATP" in t or "WTA" in t or "GRAND SLAM" in t or "AUSTRALIAN OPEN" in t) and "DOUBLES" not in t and "DOBLES" not in t


def tenis(ahora, viejo):
    return deporte(ahora, viejo, 12, es_tour, ("121",), "Tenis")



TD = "http://www.tennis-data.co.uk/"


def bajar_bytes(url):
    error = None
    for intento in range(3):
        try:
            with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0 (Previa, uso personal)"}), timeout=60) as r:
                return r.read()
        except Exception as e:
            error = e
            if getattr(e, "code", 500) in (400, 401, 403, 404):
                break
            time.sleep(3 * (intento + 1))
    raise RuntimeError(f"{url}: {error}")


def leer_xlsx(b):
    """Lee la primera hoja de un .xlsx sin librerías extra."""
    import zipfile
    import xml.etree.ElementTree as ET
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    z = zipfile.ZipFile(io.BytesIO(b))
    comp = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
            comp.append("".join(t.text or "" for t in si.iter("{%s}t" % ns["m"])))
    hoja = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))[0]
    filas = []
    for row in ET.fromstring(z.read(hoja)).iter("{%s}row" % ns["m"]):
        d = {}
        for c in row.findall("m:c", ns):
            col = re.sub(r"\d", "", c.get("r", ""))
            v = c.find("m:v", ns)
            if c.get("t") == "s" and v is not None:
                val = comp[int(v.text)]
            elif c.get("t") == "inlineStr":
                val = "".join(t.text or "" for t in c.iter("{%s}t" % ns["m"]))
            else:
                val = v.text if v is not None else ""
            d[col] = val
        filas.append(d)
    if not filas:
        return []
    cab = filas[0]
    return [{cab[k]: v for k, v in f.items() if k in cab} for f in filas[1:]]


def fecha_excel(v):
    try:
        return (datetime(1899, 12, 30) + timedelta(days=float(v))).strftime("%Y-%m-%d")
    except (TypeError, ValueError):
        f = fecha(str(v)) or None
        return f"{f:%Y-%m-%d}" if f else ""


def tenis_historia(ahora):
    """Resultados ATP y WTA de Tennis-Data.co.uk, del año pasado y este."""
    o, bien = [], 0
    for y in (ahora.year - 2, ahora.year - 1, ahora.year):
        for tour, carpeta in (("ATP", f"{y}"), ("WTA", f"{y}w")):
            filas = None
            for ext in ("xlsx", "xls"):
                try:
                    b = bajar_bytes(f"{TD}{carpeta}/{y}.{ext}")
                    if ext == "xlsx":
                        filas = leer_xlsx(b)
                    break
                except Exception:
                    continue
            if not filas:
                continue
            bien += 1
            for x in filas:
                f = fecha_excel(x.get("Date"))
                w, l = x.get("Winner", ""), x.get("Loser", "")
                if not (f and w and l):
                    continue
                o.append(";".join(map(limpia, [f, tour, x.get("Tournament", ""), x.get("Surface", ""), x.get("Round", ""),
                                                w, l, x.get("Wsets", ""), x.get("Lsets", ""), x.get("Comment", "")])))
    if not bien:
        raise RuntimeError("no se pudo bajar ningún año")
    return sorted(set(o))



FPL = "https://fantasy.premierleague.com/api/bootstrap-static/"
FPL_EQUIPOS = {"Man Utd": "Man United", "Spurs": "Tottenham"}
POSICION = {1: "Arquero", 2: "Defensa", 3: "Mediocampista", 4: "Delantero"}
ESTADO = {"i": "Lesionado", "s": "Suspendido", "d": "Duda", "n": "No puede jugar"}


def bajas_premier(ahora, viejo):
    """Bajas de la Premier desde el juego oficial Fantasy. La importancia sale de goles, asistencias y minutos."""
    d = json.loads(bajar(FPL))
    nombres = {t["id"]: FPL_EQUIPOS.get(t["name"], t["name"]) for t in d["teams"]}
    grupos = {}
    for x in d["elements"]:
        if x.get("element_type") in POSICION and x.get("status") != "u" and x.get("team") in nombres:
            grupos.setdefault(nombres[x["team"]], []).append(x)
    equipos, plantel, vueltas = {}, {}, {}
    for eq, js in grupos.items():
        tope = max((x["minutes"] for x in js), default=0) or 1
        goles = sum(x["goals_scored"] for x in js) or 1
        mejores = {x["id"] for x in sorted(js, key=lambda x: -x["total_points"])[:2]}
        goleador = max(js, key=lambda x: x["goals_scored"])

        def rol(x):
            parte, inv = x["minutes"] / tope, x["goals_scored"] + x["assists"]
            if (x["element_type"] > 2 and inv >= 3 and inv / goles >= 0.22) or (x["id"] in mejores and parte >= 0.5):
                return "Figura"
            return "Titular" if parte >= 0.55 else "Rotación" if parte >= 0.2 else "Pocos minutos"

        fuera = []
        for x in js:
            if x.get("status") not in ESTADO:
                continue
            # Recambio: alguien disponible del mismo puesto que juega, pero no siempre
            rec = [y for y in js if y["element_type"] == x["element_type"] and y.get("status") == "a"
                   and 0.12 <= y["minutes"] / tope < 0.7]
            rec.sort(key=lambda y: -y["minutes"])
            fuera.append({"n": x["web_name"], "pos": POSICION[x["element_type"]], "est": ESTADO[x["status"]], "rol": rol(x),
                          "gol": x["id"] == goleador["id"] and x["goals_scored"] >= 3, "g": x["goals_scored"], "a": x["assists"],
                          "min": round(100 * x["minutes"] / tope), "info": x.get("news") or "", "f": (x.get("news_added") or "")[:10],
                          "prob": x.get("chance_of_playing_next_round"), "rec": rec[0]["web_name"] if rec else ""})
        equipos[eq] = fuera
        plantel[eq] = [[x["web_name"], POSICION[x["element_type"]], rol(x)] for x in js]
        # Quienes estaban fuera y ya volvieron, durante tres días
        hoy, sanos = f"{ahora:%Y-%m-%d}", {x["web_name"] for x in js if x.get("status") == "a"}
        v = {n: f for n, f in viejo.get("vueltas", {}).get(eq, []) if n in sanos and f >= f"{ahora - timedelta(days=3):%Y-%m-%d}"}
        for x in viejo.get("equipos", {}).get(eq, []):
            if x["n"] in sanos:
                v.setdefault(x["n"], hoy)
        vueltas[eq] = sorted(v.items())
    return {"equipos": equipos, "plantel": plantel, "vueltas": vueltas, "act": f"{ahora:%Y-%m-%dT%H:%M:%SZ}"}


NOMBRE_NOTICIA = {"Ath Madrid": "Atlético de Madrid", "Ath Bilbao": "Athletic Club", "Sociedad": "Real Sociedad", "Betis": "Real Betis",
                  "Celta": "Celta de Vigo", "Vallecano": "Rayo Vallecano", "Espanol": "Espanyol", "Man United": "Manchester United",
                  "Man City": "Manchester City", "Nott'm Forest": "Nottingham Forest", "Milan": "AC Milan", "Paris SG": "PSG",
                  "Ein Frankfurt": "Eintracht Frankfurt", "M'gladbach": "Borussia Mönchengladbach", "Sp Lisbon": "Sporting de Lisboa",
                  "Leverkusen": "Bayer Leverkusen", "Dortmund": "Borussia Dortmund"}
CLAVES = re.compile(r"lesi[oó]n|lesiona|\bbajas?\b|\bduda|suspendid|sancionad|molestia|se retir|se pierde|injur|ruled out|sidelined|doubt|suspended|withdr", re.I)


def noticias(ahora, partidos):
    """Titulares de lesiones de los últimos cuatro días, desde el RSS de Google Noticias."""
    import xml.etree.ElementTree as ET
    from email.utils import parsedate_to_datetime
    from urllib.parse import urlencode
    nombres = []
    for f, a, b, tipo in sorted(partidos):
        for n in (a, b):
            if n and (n, tipo) not in nombres:
                nombres.append((n, tipo))
    o, fallas = {}, 0
    for n, tipo in nombres[:70]:
        busca = NOMBRE_NOTICIA.get(n, n)
        if "," in busca:
            busca = " ".join(reversed([p.strip() for p in busca.split(",", 1)]))
        url = "https://news.google.com/rss/search?" + urlencode({
            "q": f'"{busca}" {tipo} (lesión OR baja OR suspendido OR injury) when:4d', "hl": "es-419", "gl": "CL", "ceid": "CL:es-419"})
        try:
            items = ET.fromstring(bajar(url)).iter("item")
        except Exception as e:
            fallas += 1
            if fallas >= 3:
                if not o:
                    raise RuntimeError(str(e)[-80:])
                break
            continue
        palabra = clave(max(re.split(r"[ .]", busca), key=len))
        l = []
        for it in items:
            t, u = it.findtext("title") or "", it.findtext("link") or ""
            if u.startswith("https://") and CLAVES.search(t) and palabra in clave(t):
                try:
                    f = f"{parsedate_to_datetime(it.findtext('pubDate')):%Y-%m-%d}"
                except Exception:
                    f = ""
                l.append([f, t[:180], u])
        o[n] = sorted(l, reverse=True)[:4]
        time.sleep(0.6)
    return o


def main():
    ahora = datetime.now(timezone.utc)
    viejo = json.loads(SALIDA.read_text("utf-8")) if SALIDA.exists() else {}
    ligas, avisos, bien = dict(viejo.get("ligas", {})), [], 0
    act, y = f"{ahora:%Y-%m-%dT%H:%M:%SZ}", ahora.year % 100
    temporada = f"{y:02d}{y + 1:02d}" if ahora.month >= 8 else f"{y - 1:02d}{y:02d}"

    for k, (n, pagina) in LIGAS.items():
        try:
            j = jugados(tabla(f"{BASE}mmz4281/{temporada}/{k}.csv", pagina, f"{temporada}/{k}.csv"))
            if not j:
                raise RuntimeError("sin partidos jugados")
            ligas[k] = {"nombre": n, "filas": "\n".join(j), "act": act}
            bien += 1
        except Exception as e:
            avisos.append(f"{n}: {e}")

    for k, (n, pagina) in EXTRA.items():
        try:
            grupos = {}
            for x in tabla(f"{BASE}new/{k}.csv", pagina, f"{k}.csv"):
                grupos.setdefault((x.get("Country", ""), x.get("League", "")), []).append(x)
            hubo = False
            for (pais, liga), rs in grupos.items():
                rs = [x for x in rs if (f := fecha(x["Date"])) and f > ahora.replace(tzinfo=None) - timedelta(days=400)]
                if not rs:
                    continue
                ultima = max(rs, key=lambda x: fecha(x["Date"])).get("Season")
                actual = [x for x in rs if x.get("Season") == ultima]
                j = jugados(actual if len(actual) >= 40 else rs)
                if j:
                    ligas[clave(f"{pais}-{liga}")] = {"nombre": f"{PAISES.get(pais, pais)}, {liga}", "filas": "\n".join(j), "act": act}
                    hubo = True
            if not hubo:
                raise RuntimeError("sin partidos recientes")
            bien += 1
        except Exception as e:
            avisos.append(f"{n}: {e}")

    ep = []
    try:
        cj, ep = chile(ahora)
        if cj:
            ligas["chile-1"] = {"nombre": "Chile, Primera División", "filas": "\n".join(cj), "act": act}
            bien += 1
    except Exception as e:
        avisos.append(f"Chile: {str(e)[:150]}")

    fx, ok_fx = [], False
    for url, pagina, final in ((BASE + "fixtures.csv", "matches.php", "fixtures.csv"),
                               (BASE + "new_league_fixtures.csv", "matches_new_leagues.php", "fixtures.csv")):
        try:
            fx += proximos(tabla(url, pagina, final), ahora)
            ok_fx = True
        except Exception as e:
            avisos.append(f"Próximos partidos: {e}")
    if not ok_fx:
        fx = viejo.get("fixtures", {}).get("filas", "").split("\n")
    fx += ep

    lol_filas = viejo.get("lol", {}).get("filas", "")
    try:
        nuevo = lol(ahora)
        if nuevo:
            lol_filas = "\n".join(nuevo)
    except Exception as e:
        avisos.append(f"LoL: {e}")

    val_filas = viejo.get("val", {}).get("filas", "")
    if ahora.hour < 12 or not val_filas:
        try:
            val_filas = "\n".join(valorant(ahora, val_filas))
        except Exception as e:
            avisos.append(f"Valorant: {e}")

    ten_filas = viejo.get("ten", {}).get("filas", "")
    if ahora.hour < 12 or not ten_filas:
        try:
            time.sleep(2)
            ten_filas = "\n".join(tenis(ahora, ten_filas))
        except Exception as e:
            avisos.append(f"Tenis: {e}")

    tenh = viejo.get("tenh", {}).get("filas", "")
    try:
        tenh = "\n".join(tenis_historia(ahora))
    except Exception as e:
        avisos.append(f"Tennis-Data: {e}")

    bajas = viejo.get("bajas", {})
    try:
        bajas = bajas_premier(ahora, bajas)
    except Exception as e:
        avisos.append(f"Bajas de la Premier: {str(e)[:150]}")

    noti = viejo.get("noticias", {})
    try:
        ya, lim = f"{ahora.astimezone(CHILE):%Y-%m-%dT%H:%M}", f"{ahora.astimezone(CHILE) + timedelta(days=4):%Y-%m-%dT%H:%M}"
        pt = [(c[1], c[2], c[3], "") for c in (l.split(";") for l in fx) if len(c) > 3 and ya <= c[1] <= lim]
        ya, lim = f"{ahora:%Y-%m-%d %H:%M}", f"{ahora + timedelta(days=2):%Y-%m-%d %H:%M}"
        pt += [(c[0].replace(" ", "T"), c[2], c[3], "tenis") for c in (l.split(";") for l in ten_filas.split("\n")) if len(c) > 3 and ya <= c[0] <= lim]
        noti = {"act": act, "por": noticias(ahora, pt)}
    except Exception as e:
        avisos.append(f"Noticias: {str(e)[:150]}")

    for a in avisos:
        print("AVISO", a)
    if not bien:
        sys.exit("No se pudo descargar ninguna liga. Se conservan los datos anteriores.")
    SALIDA.write_text(json.dumps({"act": act, "ligas": ligas, "avisos": [a.split(":")[0] for a in avisos],
                                  "fixtures": {"filas": "\n".join(filter(None, fx)), "act": act},
                                  "lol": {"filas": lol_filas, "act": act},
                                  "val": {"filas": val_filas, "act": act},
                                  "ten": {"filas": ten_filas, "act": act},
                                  "tenh": {"filas": tenh, "act": act},
                                  "bajas": bajas, "noticias": noti}, ensure_ascii=False), "utf-8")
    print(f"Listo: {bien} descargas de ligas y {len(fx)} próximos partidos.")
    print(f"Bajas de la Premier: {sum(map(len, bajas.get('equipos', {}).values()))}. Titulares de lesiones: {sum(map(len, noti.get('por', {}).values()))}.")


if __name__ == "__main__":
    main()
