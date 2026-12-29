import json
from datetime import datetime,timedelta,timezone
import actualizar as A
d=json.load(open('datos.json'));L=d['ligas'];now=datetime.now(timezone.utc)
for k in A.ESPN_LIGAS:
    fs=[l.split(';') for l in L[k]['filas'].split('\n')];eq=A.equipos_de(L[k]['filas'].split('\n'))
    try:
        fin=datetime.fromisoformat(max(x[0] for x in fs)+'T12:00+00:00');ini=fin-timedelta(days=20)
        ev=A.espn_dias(k,ini,fin+timedelta(days=1))
        mine={(x[1],x[2]):x for x in fs if x[0]>=f"{ini:%Y-%m-%d}"}
        ok=mal=0;bad=[];vis=set()
        for f,h,a,est,g,q in ev:
            p=(A.eq_espn(h,eq),A.eq_espn(a,eq))
            if None in p: bad.append(('NOMBRE',h,a,p));continue
            x=mine.get(p)
            if not x: bad.append(('NO ESTA',str(f)[:10],p,est));continue
            vis.add(p);dd=abs((datetime.fromisoformat(x[0])-f.replace(tzinfo=None)).total_seconds())/3600
            if dd<=36 and (str(g),str(q))==(x[3],x[4]): ok+=1
            else: mal+=1;bad.append(('DISTINTO',p,str(f),est,g,q,x[:5]))
        print("RES",k,"espn",len(ev),"mios",len(mine),"ok",ok,"mal",mal,"faltan en espn",[m for m in mine if m not in vis][:5],"raros",bad[:6])
    except Exception as e: print("RES",k,"ERR",repr(e)[:300])
r=A.espn_faltan(now,d['fixtures']['filas'].split('\n'),L)
print("RES NUEVOS",len(r))
for x in r: print("RES >",x.rstrip(';'))
