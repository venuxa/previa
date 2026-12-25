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
                          + [suma(x, "HY", "HR"), suma(x, "AY", "AR")]))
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
        q = [x.get("Max" + s) or x.get("B365" + s) or "" for s in "HDA"] + [x.get("Avg" + s, "") for s in "HDA"]
        o.append(";".join(map(limpia, [n, f"{c:%Y-%m-%dT%H:%M}", h, a] + q)))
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

    for a in avisos:
        print("AVISO", a)
    if not bien:
        sys.exit("No se pudo descargar ninguna liga. Se conservan los datos anteriores.")
    SALIDA.write_text(json.dumps({"act": act, "ligas": ligas, "avisos": [a.split(":")[0] for a in avisos],
                                  "fixtures": {"filas": "\n".join(filter(None, fx)), "act": act}}, ensure_ascii=False), "utf-8")
    print(f"Listo: {bien} descargas de ligas y {len(fx)} próximos partidos.")


if __name__ == "__main__":
    main()
