import json,time
from urllib.request import Request,urlopen
def b(u):
    with urlopen(Request(u,headers={"User-Agent":"Mozilla/5.0 (Previa, uso personal)"}),timeout=40) as r: return r.read().decode()
try: print("ROBOTS",b("https://site.api.espn.com/robots.txt")[:600])
except Exception as e: print("ROBOTS",e)
for s in "esp.1 ita.1 ger.1 fra.1 por.1 ned.1 bel.1 sco.1 tur.1 gre.1 arg.1 bra.1 mex.1 chi.1".split():
    B=f"https://site.api.espn.com/apis/site/v2/sports/soccer/{s}/"
    try:
        t=json.loads(b(B+"teams?limit=60"))["sports"][0]["leagues"][0]["teams"]
        print("EQ",s,json.dumps([x["team"]["displayName"] for x in t],ensure_ascii=False))
    except Exception as e: print("EQ",s,"ERR",e)
    try:
        ev=json.loads(b(B+"scoreboard?limit=200&dates=20261227-20270131"))["events"]
        print("EV",s,len(ev),json.dumps([[x["date"],x["status"]["type"]["name"],x["status"]["type"]["state"]]+[c["homeAway"][0]+":"+c["team"]["displayName"] for c in x["competitions"][0]["competitors"]] for x in ev[:14]],ensure_ascii=False))
    except Exception as e: print("EV",s,"ERR",e)
    time.sleep(.4)
