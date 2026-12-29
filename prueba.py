import json,time
from urllib.request import Request,urlopen
def b(u):
    try:
        with urlopen(Request(u,headers={"User-Agent":"Mozilla/5.0 (Previa, uso personal)"}),timeout=40) as r: return json.loads(r.read().decode())
    except Exception as e:
        return {"err":str(e)+" "+(e.read().decode()[:200] if hasattr(e,"read") else "")}
B="https://site.api.espn.com/apis/site/v2/sports/soccer/%s/"
print("EQ ned.1",json.dumps([x["team"]["displayName"] for x in b(B%"ned.1"+"teams?limit=60")["sports"][0]["leagues"][0]["teams"]],ensure_ascii=False))
for q in ("dates=20261227-20270131","dates=20261228-20270106","limit=100&dates=20261228-20270106","dates=20261228-20261231","dates=20270103","dates=202701",""):
    d=b(B%"esp.1"+"scoreboard?"+q); print("Q",q,len(d.get("events",[])),d.get("err",""),[x["date"] for x in d.get("events",[])][:4]); time.sleep(.3)
for s in "esp.1 ita.1 ger.1 fra.1 por.1 ned.1 bel.1 sco.1 tur.1 gre.1 arg.1 bra.1 mex.1 chi.1".split():
    d=b(B%s+"scoreboard?dates=20261228-20270106"); ev=d.get("events",[])
    print("EV",s,len(ev),d.get("err",""),json.dumps([[x["date"],x["status"]["type"]["name"],x["status"]["type"]["state"]]+[c["homeAway"][0]+":"+c["team"]["displayName"] for c in x["competitions"][0]["competitors"]] for x in ev[:12]],ensure_ascii=False)); time.sleep(.3)
