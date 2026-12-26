<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="utf-8">
<title>Previa: panel de partidos</title>
<meta name="robots" content="noindex,nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Barlow+Semi+Condensed:wght@500;700&display=swap">
<style>
:root{color-scheme:dark;--bg:#0d1117;--sheet:#161b22;--ink:#f0f3f6;--soft:#9aa4b2;--line:#2b323c;--est:#b8f03c;--estbg:#1e2a12;--cri:#f5b84a;--cribg:#2e2413;--ok:#2ecc71;--bad:#ff6b6b;
box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;--bg:#0d1117;--sheet:#161b22;--ink:#f0f3f6;--soft:#9aa4b2;--line:#2b323c;--est:#b8f03c;--estbg:#1e2a12;--cri:#f5b84a;--cribg:#2e2413;--ok:#2ecc71;--bad:#ff6b6b}}
:root[data-theme="dark"]{color-scheme:dark;--bg:#0d1117;--sheet:#161b22;--ink:#f0f3f6;--soft:#9aa4b2;--line:#2b323c;--est:#b8f03c;--estbg:#1e2a12;--cri:#f5b84a;--cribg:#2e2413;--ok:#2ecc71;--bad:#ff6b6b}
*,*:before,*:after{box-sizing:inherit}
html{scroll-padding-top:env(safe-area-inset-top,0px);background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--ink);font:1rem/1.5 Inter,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.wrap{max-width:80rem;margin:auto;padding:1.25rem 1rem 4rem}
h1,h2,h3,.big{font-family:"Barlow Semi Condensed","Arial Narrow",sans-serif;line-height:1.1;margin:0;overflow-wrap:anywhere}
h1{font-size:1.6rem}h2{font-size:1.6rem}h3{font-size:1.2rem}
header{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;align-items:baseline;border-bottom:3px solid var(--ink);margin-bottom:1.5rem}
nav{display:flex;gap:1.25rem;flex-wrap:wrap}
nav a{color:var(--soft);text-decoration:none;padding:.6rem 0;border-bottom:4px solid transparent}
nav a[aria-current]{color:var(--ink);font-weight:700;border-color:var(--est)}
a{color:var(--est)}
p{margin:.4rem 0;max-width:68ch}.soft{color:var(--soft)}.ok{color:var(--ok)}.bad{color:var(--bad)}
button,.btn{font:inherit;font-weight:700;min-height:44px;padding:.5rem 1rem;border:2px solid var(--ink);background:transparent;color:var(--ink);border-radius:3px;cursor:pointer;text-decoration:none;display:inline-block}
button.main,.btn.main{background:var(--ink);color:var(--sheet)}
button:disabled{opacity:.5;cursor:default}
:focus-visible{outline:3px solid var(--est);outline-offset:2px}
input,select,textarea{font:inherit;width:100%;min-height:44px;padding:.5rem .6rem;background:var(--sheet);color:var(--ink);border:1px solid var(--soft);border-radius:3px}
textarea{min-height:5.5rem}
label{display:block;font-weight:700}label small{display:block;font-weight:400;color:var(--soft)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,13rem),1fr));gap:1rem;align-items:end}
.two{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.row{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin:1rem 0}
.match{display:grid;grid-template-columns:1fr auto 1fr;gap:1rem;align-items:center;background:var(--sheet);padding:1rem;text-decoration:none;color:var(--ink);border-bottom:1px solid var(--line)}
.match:hover{background:var(--estbg)}
.match .big{font-size:1.35rem;font-weight:700}.match>:first-child{text-align:right}
.match .mid{text-align:center;font-size:.9rem;color:var(--soft)}
.board{background:var(--sheet);border-top:6px solid var(--ink);padding:1.25rem 1rem;margin:1rem 0}
.vs{display:grid;grid-template-columns:1fr auto 1fr;gap:.75rem;align-items:center;margin-bottom:1rem}
.vs h2{font-size:clamp(1.5rem,6vw,2.6rem)}.vs h2:first-child{text-align:right}
.cmp{display:grid;grid-template-columns:1fr 6.5rem 1fr;gap:.6rem;padding:.7rem 0;border-top:1px solid var(--line)}
.cmp>:first-child{text-align:right}.cmp>:nth-child(2){text-align:center;color:var(--soft);font-size:.9rem}
.cmp>*{white-space:pre-line;overflow-wrap:anywhere;min-width:0}
.f{display:inline-block;width:1.6rem;text-align:center;font-weight:700;margin:1px;border:1px solid currentColor}
.voices{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:1rem}
.voice{padding:1.1rem;background:var(--estbg)}.voice h3{color:var(--est)}
.voice.c{background:var(--cribg)}.voice.c h3{color:var(--cri)}
.voice ul{padding-left:1.1rem;margin:.6rem 0 0}.voice li{margin:.45rem 0}
section{margin:2rem 0}
.check{display:flex;gap:.7rem;align-items:flex-start;font-weight:400;padding:.5rem 0}.check input{width:1.4rem;min-height:1.4rem;flex:none;margin:0}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;background:var(--sheet)}th,td{text-align:left;padding:.6rem;border-bottom:1px solid var(--line);white-space:nowrap;font-variant-numeric:tabular-nums}td.w{white-space:normal;min-width:11rem}
td button{min-height:38px;padding:.2rem .6rem;margin-right:.3rem}
.nums{display:flex;flex-wrap:wrap;gap:1rem 2.5rem;margin:1rem 0}.nums .big{display:block;font-size:1.8rem;font-weight:700;font-variant-numeric:tabular-nums}
progress{width:100%;height:14px;accent-color:var(--est)}
#aviso:not(:empty){background:var(--cribg);padding:.7rem 1rem;margin-bottom:1rem}
.split{display:grid;gap:1.5rem}.split>*{min-width:0}.split.det>.lista{display:none}
@media(min-width:900px){.split,.split.det{grid-template-columns:minmax(19rem,2fr) 3fr}.split.det>.lista{display:block}.split .volver{display:none}}
.fila{display:grid;grid-template-columns:1fr 44px;background:var(--sheet);border-bottom:1px solid var(--line)}.fila .match{border:0;background:none}.fila[data-on]{box-shadow:inset 5px 0 0 var(--est)}
.fav{border:0;padding:0;font-size:1.3rem;color:var(--soft)}.fav[aria-pressed=true]{color:var(--cri)}
.esc{width:2.1rem;height:2.5rem;flex:none;vertical-align:middle}.vs .esc{width:3.4rem;height:4rem;display:block;margin:0 0 .4rem}.vs>:first-child .esc{margin-left:auto}
.eq{display:flex;align-items:center;gap:.55rem;min-width:0;overflow-wrap:anywhere}.match>:first-child.eq{justify-content:flex-end}.match .eq .esc{width:1.7rem;height:2rem}td .esc{width:1.4rem;height:1.65rem;margin-right:.45rem}
.riv{background:var(--sheet);border-top:1px solid var(--line);padding:1rem}.riv .two{margin-top:.6rem}.riv p{font-size:.93rem}
.pick{display:grid;grid-template-columns:1fr auto;gap:.3rem 1rem;background:var(--sheet);border-top:1px solid var(--line);padding:1rem;color:inherit;text-decoration:none}.pick .big{font-size:1.7rem;font-weight:700}
.lig{display:flex;justify-content:space-between;gap:1rem;align-items:center;flex-wrap:wrap;background:var(--sheet);border-bottom:1px solid var(--line);padding:.8rem 1rem}
.tabs{display:flex;overflow-x:auto;border-bottom:1px solid var(--line);margin:1rem 0}.tabs button{border:0;border-bottom:4px solid transparent;border-radius:0;color:var(--soft);white-space:nowrap;padding:.5rem .8rem}.tabs button[aria-pressed=true]{color:var(--ink);border-color:var(--est)}
.prob{display:flex;height:2.2rem;gap:2px;margin:.5rem 0}.prob>*{background:var(--est)}.prob>:nth-child(2){background:var(--line)}.prob>:nth-child(3){background:var(--cri)}
.probt{display:grid;grid-template-columns:1fr auto 1fr;gap:1rem;font-weight:700}.probt>:last-child{text-align:right}
.med{display:grid;grid-template-columns:1fr auto;gap:.1rem 1rem;padding:.7rem 0;border-top:1px solid var(--line)}.med b{font-size:1.25rem;font-variant-numeric:tabular-nums}
.pista{grid-column:1/-1;position:relative;height:8px;background:var(--line);margin:.35rem 0}.pista i{position:absolute;inset:0 auto 0 0;background:var(--est)}.pista u{position:absolute;top:-4px;height:16px;width:3px;background:var(--ink)}
th button{border:0;padding:0;min-height:0;color:inherit}th[aria-sort] button{text-decoration:underline}
@media(max-width:480px){.cmp{grid-template-columns:1fr 4.6rem 1fr}.f{width:1.3rem;font-size:.85rem}}
.tit{position:relative;display:inline-block;font-size:.8rem;padding:.1rem .45rem;border-radius:1rem;border:1px solid var(--line);cursor:pointer;white-space:nowrap;color:var(--soft)}
.tit.ok{color:var(--ok,#2a9d5c);border-color:currentColor}.tit.mid{color:#f5b301;border-color:currentColor}.tit.bad{color:var(--bad);border-color:currentColor}
.tit .tip{display:none;position:absolute;z-index:5;left:0;top:1.6rem;width:14rem;white-space:normal;background:var(--sheet);color:var(--ink);border:1px solid var(--line);padding:.5rem;border-radius:.4rem;font-size:.8rem}
.tit:hover .tip,.tit:focus .tip,.tit.abre .tip{display:block}
.cel>div{margin:.15rem 0;white-space:nowrap}.ley{font-size:.8rem}
.pests{display:flex;gap:.4rem;margin:.4rem 0}.pes{padding:.35rem .8rem;border-radius:1rem;border:1px solid var(--line);background:none;color:var(--soft);cursor:pointer}.pes.on{background:var(--ink);color:var(--sheet)}
.bajas{border:1px solid var(--line);border-radius:.8rem;padding:.8rem;margin:.8rem 0;grid-column:1/-1}
.bh{display:flex;align-items:center;gap:.5rem;margin-bottom:.6rem}.bh .cnt{margin-left:auto;border:1px solid var(--line);border-radius:1rem;padding:0 .5rem;font-size:.8rem}
.bcol{border:1px solid var(--line);border-radius:.6rem;padding:.6rem}.bcol .eq{justify-content:flex-start;margin-bottom:.4rem}
.bj{display:flex;gap:.6rem;align-items:center;padding:.45rem 0;border-top:1px solid var(--line)}.bj .mid,.bi.mid{color:#f5b301}.bj .bad{color:var(--bad)}
.bi{display:inline-grid;place-items:center;width:1.5rem;height:1.5rem;border-radius:.35rem;border:1px solid currentColor;font-size:.8rem;flex:none}
.resu{background:var(--sheet);border:1px solid var(--line);border-radius:.8rem;padding:.8rem 1rem;margin-bottom:1rem}.resu p{color:var(--soft);line-height:1.5}
.riv,section,.board{border-radius:.8rem}table{border-collapse:collapse}th{color:var(--soft);font-weight:600}td,th{border-bottom:1px solid var(--line)}
.vrow{display:flex;gap:.7rem;align-items:flex-start;padding:.6rem 0;border-top:1px solid var(--line)}.vic{font-size:1.4rem}.vrow .ok{color:var(--ok)}.vrow .bad{color:var(--bad)}
.bars{background:var(--sheet);border:1px solid var(--line);border-radius:.8rem;padding:.8rem;margin-bottom:1rem}
.bwrap{display:flex;gap:.5rem;align-items:flex-end;justify-content:space-between}
.bcol2{flex:1;display:flex;flex-direction:column;align-items:center;gap:.25rem;min-width:0}
.btr{width:100%;max-width:2.6rem;height:9rem;background:var(--bg);border-radius:.4rem;display:flex;align-items:flex-end;overflow:hidden}
.bfill{width:100%;border-radius:.4rem .4rem 0 0}.bfill.ok{background:var(--ok)}.bfill.mid{background:#f5b301}.bfill.bad{background:var(--bad)}
.bp{font-size:.8rem;font-weight:700}.bl{font-size:.72rem;color:var(--soft);text-align:center}
.tend{background:var(--sheet);border:1px solid var(--line);border-radius:.8rem;padding:.8rem;margin-bottom:1rem;overflow-x:auto}.tend td,.tend th{text-align:center;padding:.45rem .3rem}.tend td:first-child,.tend th:first-child{text-align:left;color:var(--soft)}.tc{font-weight:700}.tc.ok{color:var(--ok)}.tc.mid{color:#f5b301}.tc.bad{color:var(--bad)}
.calc{background:var(--sheet);border:1px solid var(--line);border-radius:.8rem;padding:.8rem;margin-bottom:1rem}.crow{display:grid;grid-template-columns:1fr auto 5.5rem;gap:.3rem .6rem;align-items:center;padding:.5rem 0;border-top:1px solid var(--line)}.crow input{width:100%;padding:.35rem;border-radius:.4rem;border:1px solid var(--line);background:var(--bg);color:var(--ink)}.crow>span:last-child{grid-column:1/-1;font-weight:700}.crow .ok{color:var(--ok)}.crow .bad{color:var(--bad)}

:root{--acc:#b8f03c}
.acc{color:var(--acc)}.big{font-size:1.6rem}
nav a[aria-current]{color:var(--ink);border-bottom-color:var(--acc)!important}
button[aria-pressed="true"],.pes.on{background:var(--acc)!important;color:#0d1117!important;border-color:var(--acc)!important}
.cmpx{background:var(--sheet);border:1px solid var(--line);border-radius:1rem;padding:1rem;margin-bottom:1rem}
.cmph{display:flex;justify-content:space-between;align-items:center;margin-bottom:.6rem}
.cmpg{display:grid;grid-template-columns:1fr 1.4fr 1fr;align-items:center;gap:.5rem;text-align:center}
.ct{display:flex;flex-direction:column;align-items:center;gap:.2rem;font-weight:600;font-size:.9rem}
.ct .num{font-size:1.9rem;line-height:1.1}
.pill{border:1px solid var(--line);border-radius:.8rem;padding:.4rem .6rem;font-size:.8rem;margin-bottom:.5rem}
.cbar{height:.5rem;background:#3a414c;border-radius:1rem;overflow:hidden}.cbar>div{height:100%;background:var(--acc);border-radius:1rem}
section,.board,.riv,.bars,.tend,.calc,.bajas,.resu{border-radius:1rem!important}
.vered{background:var(--sheet);border:1px solid var(--acc);border-radius:1rem;padding:1rem;margin-bottom:1rem}.vbox{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin-top:.8rem}.vbox>div{display:flex;flex-direction:column;gap:.2rem;background:var(--bg);border-radius:.8rem;padding:.7rem}
.arb{background:var(--sheet);border:1px solid var(--line);border-radius:1rem;padding:1rem;margin-bottom:1rem;display:grid;grid-template-columns:1fr 2fr;gap:1rem;align-items:center}.arb>div:first-child{display:flex;flex-direction:column}.big2{font-size:1.15rem}.arbn{display:grid;grid-template-columns:repeat(3,1fr);gap:.5rem;text-align:center;border-left:1px solid var(--line);padding-left:1rem}.arbn>div{display:flex;flex-direction:column}.arb>p{grid-column:1/-1;margin:0}
.bjlist,.just{margin-top:1rem;border-top:1px solid var(--line);padding-top:.8rem}.bjit{display:flex;flex-direction:column;padding:.4rem 0;border-top:1px solid var(--line)}.bjit .bad{color:var(--bad)}.bjit .mid{color:#f5b301}.just p{line-height:1.55}
.bajas h3{margin:0}.bjt{flex:1;min-width:0;overflow-wrap:anywhere;font-size:.92rem}.bj{align-items:flex-start}.bj.off{opacity:.55}.tag{display:inline-block;margin-left:.4rem;font-size:.72rem;border:1px solid var(--line);border-radius:1rem;padding:0 .45rem;color:var(--soft)}.tag.fig{color:var(--acc);border-color:var(--acc)}
.bj .bx{min-height:36px;min-width:36px;padding:0;border:0;color:var(--soft);font-size:1.2rem;flex:none}.bmas{width:100%;margin-top:.6rem;border:1px dashed var(--line);border-radius:.6rem}.bform{display:grid;gap:.6rem;margin-top:.6rem}.bform[hidden]{display:none}.bform p{margin:0}.bcol details{margin-top:.4rem}.bcol summary{cursor:pointer;padding:.4rem 0;color:var(--soft)}.noti{font-size:.9rem;margin:.5rem 0}
.bajas .two>*,.calc .two>*{min-width:0}@media(max-width:560px){.bajas .two,.calc .two,.bjlist .two{grid-template-columns:1fr}}
.xgs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,21rem),1fr));gap:.8rem}.xg{background:var(--bg);border-radius:.8rem;padding:.7rem .8rem;min-width:0}.xg h4{margin:0 0 .3rem;font-size:1rem}.xrow{display:grid;grid-template-columns:minmax(0,1fr) auto auto 4.6rem;gap:.2rem .7rem;align-items:center;padding:.5rem 0;border-top:1px solid var(--line)}.xn{display:flex;flex-direction:column;font-size:.92rem;overflow-wrap:anywhere}.xn .soft{font-size:.78rem}.xj{font-size:.85rem;white-space:nowrap}.xrow input{min-height:40px;padding:.3rem .45rem;border-radius:.4rem}.xout{grid-column:1/-1;font-weight:700;font-size:.9rem}.xout:empty{display:none}.xout.ok{color:var(--ok)}.xout.bad{color:var(--bad)}.xm{margin:.3rem 0 0;font-size:.82rem}.xm:empty{display:none}.vered summary{cursor:pointer;padding:.6rem 0;font-weight:700}
@media(max-width:480px){.vbox{grid-template-columns:1fr}.xrow{grid-template-columns:minmax(0,1fr) auto 4.6rem}.xj{grid-column:1;grid-row:2}.xrow input{grid-row:1/3;grid-column:3}}
.mot p{margin:.35rem 0}
.juegos,.dias{display:grid;gap:.5rem;margin-bottom:.6rem}.juegos{grid-template-columns:repeat(4,1fr)}.dias{grid-template-columns:1fr 1fr;margin-bottom:1rem}.juegos button,.dias button{border:1px solid var(--line);border-radius:.8rem;background:var(--sheet);padding:.5rem;line-height:1.25;min-width:0}.num{display:block;font-weight:400;font-size:.8rem;opacity:.75}@media(max-width:480px){.juegos{grid-template-columns:1fr 1fr}}
.canchas{display:grid;grid-template-columns:1fr 1fr;gap:.8rem}@media(max-width:1100px){.canchas{grid-template-columns:1fr}}.canchas>*{min-width:0}.mitt{justify-content:flex-start;margin-bottom:.4rem}.mitt .esc{width:1.5rem;height:1.8rem}
.pasto{background:repeating-linear-gradient(0deg,#143524 0 3.2rem,#173c29 3.2rem 6.4rem);border:2px solid #3f6b52;border-radius:.6rem;padding:.8rem .2rem;display:flex;flex-direction:column;gap:.7rem;justify-content:space-around;min-height:26rem}.linea{display:flex;justify-content:space-evenly;align-items:flex-start}.banca{flex-wrap:wrap;justify-content:flex-start;gap:.4rem}.banca .jug{flex:0 0 5rem}
.jug{flex:1 1 0;min-width:0;max-width:6rem;border:0;background:none;padding:.15rem .05rem;display:flex;flex-direction:column;align-items:center;gap:.15rem;color:#f0f3f6;font-weight:600;line-height:1.15}.jug[aria-pressed="true"]{background:rgba(184,240,60,.18)!important;color:#f0f3f6!important;border-radius:.6rem}
.jc{display:grid;place-items:center;width:2.4rem;height:2.4rem;border-radius:50%;background:#0d1117;border:2px solid #f0f3f6;font-size:.85rem}.jc.dud{border-color:#f5b301;border-style:dashed}.jn{font-size:.74rem;max-width:100%;overflow-wrap:anywhere;text-align:center}.jv{font-size:.68rem;background:#0d1117;border-radius:1rem;padding:.1rem .4rem;white-space:nowrap;color:#c5ccd6}.jv.go{background:var(--acc);color:#0d1117}.jdet:not(:empty){margin-top:.8rem;border-top:1px solid var(--line);padding-top:.6rem}.jdet .mid{color:#f5b301}.jdet h4,.calc h4{margin:.6rem 0 .3rem}
</style>
</head>
<body><div class="wrap">
<header><h1>Previa</h1><nav id="nav"></nav></header>
<div id="aviso" role="status"></div><main id="app"></main>
</div>
<script type="text/plain" id="base">
2026-08-21;Arsenal;Coventry;3;0;20;4;6;1;8;2;1;1
2026-08-22;Hull;Man United;2;0;8;21;4;5;1;6;2;1
2026-08-22;Everton;Crystal Palace;2;0;16;11;5;4;4;0;0;1
2026-08-22;Ipswich;Sunderland;2;1;10;11;3;4;3;5;0;3
2026-08-22;Nott'm Forest;Leeds;0;1;12;11;2;3;3;2;2;1
2026-08-22;Brentford;Tottenham;3;0;26;9;8;4;7;3;1;1
2026-08-23;Brighton;Aston Villa;4;0;21;6;6;0;5;2;2;4
2026-08-23;Man City;Bournemouth;2;1;13;5;6;4;8;3;1;2
2026-08-23;Newcastle;Liverpool;2;2;13;27;4;7;2;6;5;3
2026-08-24;Fulham;Chelsea;2;3;14;18;6;6;6;4;2;3
2026-08-28;Crystal Palace;Man City;1;4;9;18;1;9;2;6;1;2
2026-08-29;Liverpool;Nott'm Forest;2;2;13;12;4;3;3;5;4;2
2026-08-29;Bournemouth;Everton;1;1;17;13;5;7;10;7;3;2
2026-08-29;Coventry;Hull;0;1;11;6;3;2;6;2;1;4
2026-08-29;Tottenham;Newcastle;0;2;17;11;6;2;9;7;1;2
2026-08-30;Chelsea;Brighton;4;3;17;15;6;6;4;7;1;3
2026-08-30;Leeds;Brentford;1;1;12;22;2;5;5;6;0;4
2026-08-30;Sunderland;Fulham;1;0;12;11;4;0;3;4;0;2
2026-08-30;Man United;Ipswich;5;2;33;9;11;5;8;4;1;3
2026-08-31;Aston Villa;Arsenal;0;1;7;7;0;2;2;4;3;1
2026-09-04;Ipswich;Liverpool;0;2;14;10;5;7;4;3;1;3
2026-09-05;Newcastle;Bournemouth;2;2;8;17;2;5;4;3;2;3
2026-09-05;Brentford;Sunderland;1;1;12;14;2;5;4;3;3;2
2026-09-05;Brighton;Leeds;1;1;20;10;5;5;7;6;3;3
2026-09-05;Fulham;Crystal Palace;2;3;25;10;6;5;7;1;0;0
2026-09-05;Man City;Coventry;1;0;15;12;4;3;4;5;1;2
2026-09-05;Nott'm Forest;Tottenham;0;0;12;11;2;0;2;10;2;2
2026-09-05;Hull;Aston Villa;0;0;11;13;4;1;3;4;2;0
2026-09-06;Everton;Man United;2;2;18;14;6;3;4;3;3;3
2026-09-06;Arsenal;Chelsea;2;1;16;13;9;5;5;3;2;4
2026-09-12;Aston Villa;Nott'm Forest;1;2;7;22;5;7;6;1;2;5
2026-09-12;Bournemouth;Brentford;2;2;20;8;10;2;2;1;5;1
2026-09-12;Chelsea;Hull;2;2;12;14;7;5;10;4;1;5
2026-09-12;Crystal Palace;Ipswich;2;3;11;12;4;6;6;3;2;3
2026-09-12;Liverpool;Fulham;0;0;14;10;3;4;5;8;0;1
2026-09-12;Tottenham;Everton;0;0;14;12;2;3;5;6;0;2
2026-09-12;Sunderland;Arsenal;0;2;12;11;3;5;4;2;7;2
2026-09-13;Coventry;Brighton;0;5;14;22;6;7;5;3;1;0
2026-09-13;Man United;Man City;0;1;16;6;3;2;6;7;1;3
2026-09-14;Leeds;Newcastle;4;1;15;7;6;5;5;5;1;2
2026-09-18;Brentford;Chelsea;3;0;13;12;6;2;4;12;2;0
2026-09-19;Tottenham;Aston Villa;2;3;20;15;7;6;11;1;1;2
2026-09-19;Brighton;Arsenal;3;0;17;11;5;2;5;6;4;1
2026-09-19;Everton;Ipswich;1;0;21;13;2;4;4;4;2;2
2026-09-19;Newcastle;Hull;2;1;12;22;5;4;4;7;1;4
2026-09-19;Nott'm Forest;Coventry;0;1;24;10;3;3;6;2;2;0
2026-09-20;Bournemouth;Liverpool;0;1;9;12;2;3;3;3;1;2
2026-09-20;Leeds;Crystal Palace;0;0;13;12;2;4;4;3;2;3
2026-09-20;Man City;Sunderland;5;3;16;17;6;9;6;5;0;1
2026-09-20;Fulham;Man United;1;1;12;29;6;6;3;13;3;0
2026-10-10;Arsenal;Leeds;2;1;13;11;6;5;2;4;1;4
2026-10-10;Aston Villa;Brentford;2;2;20;14;7;4;2;2;2;5
2026-10-10;Chelsea;Bournemouth;5;1;10;9;6;4;1;7;0;4
2026-10-10;Ipswich;Fulham;2;1;11;13;5;5;2;5;2;4
2026-10-10;Sunderland;Brighton;0;2;12;13;3;4;7;5;0;2
2026-10-10;Man United;Tottenham;1;1;12;12;4;3;4;4;4;4
2026-10-11;Crystal Palace;Nott'm Forest;3;1;13;24;7;6;5;8;2;2
2026-10-11;Hull;Everton;2;2;9;15;5;7;7;6;2;0
2026-10-11;Liverpool;Man City;0;3;13;15;6;4;5;6;5;2
2026-10-12;Coventry;Newcastle;4;1;9;19;6;6;2;6;1;1
2026-10-17;Everton;Chelsea;0;2;6;18;5;7;5;7;3;4
2026-10-17;Brentford;Liverpool;1;2;10;21;2;5;3;9;6;3
2026-10-17;Fulham;Hull;1;0;18;5;6;0;10;2;3;2
2026-10-17;Man City;Ipswich;3;2;19;8;6;3;2;3;1;2
2026-10-17;Newcastle;Aston Villa;0;1;16;15;1;3;4;5;6;2
2026-10-18;Bournemouth;Sunderland;2;0;29;3;6;0;5;3;3;3
2026-10-18;Brighton;Crystal Palace;5;0;17;5;9;1;8;5;2;1
2026-10-18;Leeds;Man United;1;1;12;13;5;3;2;3;2;2
2026-10-18;Nott'm Forest;Arsenal;0;1;14;9;2;1;8;6;1;1
2026-10-19;Tottenham;Coventry;3;1;16;12;5;1;4;4;1;3
2026-10-23;Ipswich;Nott'm Forest;1;1;7;17;3;5;0;5;1;1
2026-10-24;Aston Villa;Man City;2;1;8;15;2;7;4;7;4;4
2026-10-24;Arsenal;Everton;2;0;20;8;4;3;12;3;1;3
2026-10-24;Coventry;Fulham;0;1;13;12;2;3;4;6;0;2
2026-10-24;Chelsea;Tottenham;0;2;7;15;4;4;4;6;5;3
2026-10-25;Crystal Palace;Newcastle;0;2;17;10;4;2;7;4;3;3
2026-10-25;Hull;Brentford;1;1;12;14;2;6;5;6;0;1
2026-10-25;Liverpool;Brighton;2;0;13;17;4;1;4;2;0;2
2026-10-25;Man United;Bournemouth;0;3;17;10;5;4;5;4;4;1
2026-10-25;Sunderland;Leeds;0;0;15;11;4;4;4;5;1;2
2026-10-31;Chelsea;Man United;2;0;19;12;10;5;8;7;1;7
2026-10-31;Bournemouth;Leeds;2;0;11;10;5;1;4;4;2;2
2026-10-31;Brentford;Nott'm Forest;2;0;7;15;1;1;3;4;1;3
2026-10-31;Coventry;Sunderland;3;1;12;17;4;2;4;4;2;3
2026-10-31;Hull;Ipswich;2;2;9;15;3;3;6;3;3;3
2026-10-31;Man City;Brighton;0;1;21;7;6;3;8;2;0;3
2026-10-31;Tottenham;Crystal Palace;2;0;34;2;9;1;19;0;1;2
2026-10-31;Aston Villa;Fulham;1;1;16;14;3;5;7;7;1;3
2026-11-01;Liverpool;Arsenal;0;1;17;10;0;3;7;4;4;4
2026-11-02;Newcastle;Everton;0;1;17;16;2;5;4;5;5;2
2026-11-06;Everton;Coventry;3;1;15;15;7;4;2;2;1;1
2026-11-07;Leeds;Tottenham;1;0;16;7;4;4;6;4;1;2
2026-11-07;Arsenal;Hull;1;0;21;7;10;2;7;4;2;3
2026-11-07;Fulham;Newcastle;1;1;11;9;5;5;3;3;0;5
2026-11-07;Nott'm Forest;Man City;3;1;11;12;5;4;3;7;0;2
2026-11-08;Brighton;Brentford;2;0;20;5;6;0;7;3;4;3
2026-11-08;Crystal Palace;Liverpool;1;3;19;20;7;8;4;7;2;4
2026-11-08;Ipswich;Bournemouth;1;2;10;15;2;4;2;7;2;3
2026-11-08;Sunderland;Chelsea;1;0;9;10;2;4;2;2;5;4
2026-11-08;Man United;Aston Villa;4;4;26;12;9;6;8;1;1;1
2026-11-21;Man City;Fulham;1;1;15;5;3;4;8;6;1;3
2026-11-21;Aston Villa;Sunderland;0;0;19;7;7;1;7;2;2;2
2026-11-21;Bournemouth;Nott'm Forest;2;0;19;18;7;1;6;4;1;3
2026-11-21;Chelsea;Leeds;1;4;14;21;3;8;3;2;1;3
2026-11-21;Coventry;Crystal Palace;3;2;11;14;7;5;4;6;1;2
2026-11-21;Tottenham;Ipswich;2;0;18;11;9;3;8;6;4;1
2026-11-21;Newcastle;Arsenal;2;2;12;13;3;4;6;3;3;3
2026-11-22;Hull;Brighton;2;0;11;15;5;8;3;4;2;5
2026-11-22;Liverpool;Man United;4;0;28;10;11;3;15;5;1;1
2026-11-23;Brentford;Everton;4;0;21;4;7;2;6;3;0;2
2026-11-27;Nott'm Forest;Chelsea;3;2;10;9;7;3;1;2;2;3
2026-11-28;Leeds;Coventry;3;0;22;8;6;3;9;3;1;1
2026-11-28;Man United;Brentford;0;4;25;12;8;4;5;5;3;1
2026-11-28;Ipswich;Aston Villa;2;2;14;21;5;8;4;7;2;5
2026-11-29;Everton;Liverpool;1;1;14;21;4;3;5;9;2;1
2026-11-29;Brighton;Newcastle;0;1;26;6;8;2;3;5;3;4
2026-11-29;Crystal Palace;Hull;2;3;9;11;4;5;5;5;1;4
2026-11-29;Fulham;Bournemouth;1;2;8;11;3;6;3;2;2;6
2026-11-29;Sunderland;Tottenham;0;2;7;10;1;4;1;5;3;2
2026-11-29;Arsenal;Man City;2;2;13;15;5;5;6;3;4;4
2026-12-01;Coventry;Ipswich;2;0;21;13;8;2;4;7;0;2
2026-12-02;Chelsea;Crystal Palace;2;1;24;9;10;2;12;1;1;4
2026-12-02;Hull;Nott'm Forest;1;1;17;12;6;4;8;2;3;1
2026-12-02;Liverpool;Sunderland;2;1;27;10;7;2;10;2;1;1
2026-12-02;Man City;Leeds;2;0;11;9;3;1;5;5;0;0
2026-12-02;Aston Villa;Everton;2;1;14;14;4;3;9;6;3;4
2026-12-02;Bournemouth;Brighton;0;0;13;15;4;3;1;7;1;2
2026-12-02;Brentford;Arsenal;1;1;13;17;4;6;3;3;1;2
2026-12-02;Newcastle;Man United;2;1;12;13;5;3;4;3;3;3
2026-12-03;Tottenham;Fulham;1;1;12;9;1;2;5;1;1;2
2026-12-05;Chelsea;Liverpool;3;0;23;9;10;2;7;3;4;6
2026-12-05;Aston Villa;Crystal Palace;3;3;22;5;7;4;12;0;1;5
2026-12-05;Bournemouth;Hull;0;2;24;6;8;4;13;2;1;2
2026-12-05;Leeds;Ipswich;2;1;10;6;3;1;3;2;2;3
2026-12-05;Man United;Coventry;3;1;25;10;10;6;4;5;1;2
2026-12-05;Nott'm Forest;Brighton;0;0;14;16;2;1;5;4;1;2
2026-12-05;Brentford;Man City;1;1;14;17;4;7;7;4;1;1
2026-12-06;Everton;Fulham;2;2;20;15;6;6;11;5;1;2
2026-12-06;Newcastle;Sunderland;0;1;20;5;4;3;16;0;4;3
2026-12-06;Tottenham;Arsenal;1;1;13;10;4;4;3;3;2;1
2026-12-12;Fulham;Brentford;0;2;22;13;7;4;8;2;3;1
2026-12-12;Ipswich;Newcastle;0;3;13;12;2;3;5;4;4;2
2026-12-12;Liverpool;Leeds;0;0;18;12;7;1;9;3;2;1
2026-12-12;Man City;Chelsea;3;3;15;7;6;3;13;5;2;4
2026-12-13;Arsenal;Bournemouth;4;1;13;18;8;3;5;6;0;1
2026-12-13;Brighton;Everton;2;1;18;13;6;3;1;6;2;2
2026-12-13;Sunderland;Nott'm Forest;2;2;13;13;3;5;3;2;2;3
2026-12-13;Coventry;Aston Villa;0;6;14;17;0;8;4;6;2;2
2026-12-13;Crystal Palace;Man United;2;1;9;25;4;8;0;10;2;1
2026-12-14;Hull;Tottenham;2;0;11;21;5;6;5;12;4;3
2026-12-19;Brentford;Newcastle;1;4;16;19;3;10;3;8;1;4
2026-12-19;Bournemouth;Coventry;1;1;22;7;8;3;14;3;1;1
2026-12-19;Leeds;Fulham;3;0;15;5;7;2;5;1;3;4
2026-12-19;Man City;Hull;2;1;25;6;5;4;5;4;1;4
2026-12-19;Liverpool;Tottenham;2;1;21;18;7;7;7;5;4;3
2026-12-20;Brighton;Ipswich;4;0;26;6;9;4;12;1;1;2
2026-12-20;Nott'm Forest;Everton;2;1;18;8;5;3;4;3;2;3
2026-12-20;Sunderland;Crystal Palace;2;2;16;7;5;4;7;2;2;2
2026-12-20;Arsenal;Man United;3;2;11;16;6;6;4;6;2;4
2026-12-21;Chelsea;Aston Villa;0;2;19;8;5;3;8;0;2;6
</script>
<script>
const J={futbol:'Fútbol',valorant:'Valorant',lol:'League of Legends',tenis:'Tenis'};
const G={
futbol:[['once','Alineación o convocatoria confirmada','La mayoría de los onces se publica cerca de una hora antes. Lo anterior es una estimación.'],['bajas','Lesionados y suspendidos revisados','Pesa más perder al arquero, al central titular o al goleador que a un suplente.'],['local','Rendimiento separado de local y visita','La tabla general esconde equipos que solo rinden en casa.'],['cal','Descanso y calendario','Mira partidos entre semana, viajes y si reservarán titulares.'],['xg','Goles esperados, no solo resultados','Un equipo que gana creando poco suele bajar su nivel.'],['motiv','Qué se juega cada uno','Título, descenso o nada cambian la alineación y el ritmo.']],
valorant:[['roster','Los cinco titulares confirmados','Un suplente cambia roles y coordinación. Los resultados anteriores valen menos.'],['mapas','Mapas fuertes y débiles de cada uno','Compara porcentaje de victorias por mapa y cuál suele vetar cada equipo.'],['formato','Formato: BO1, BO3 o BO5','Un BO1 es mucho más impredecible que una serie larga.'],['parche','Resultados del parche actual','Cambios de agentes o de rotación de mapas dejan viejos los datos.'],['lados','Rondas en ataque y defensa','Ayuda a ver si el equipo depende de un solo lado.'],['rival','Nivel de los rivales recientes','Cinco victorias en clasificatorias no equivalen a cinco en un torneo internacional.']],
tenis:[['sup','Superficie del torneo','Arcilla, pasto y cemento cambian mucho a cada jugador.'],['fis','Estado físico','Revisa si viene de partidos largos o de una lesión.'],['h2hs','Enfrentamientos en la misma superficie','El historial en otra superficie vale menos.']],
lol:[['roster','Los cinco titulares confirmados','Presta atención a cambios de jungla y soporte, que afectan a todo el mapa.'],['parche','Parche del torneo','Revisa si favorece los campeones que domina cada equipo.'],['draft','Selección de campeones','Campeones cómodos por jugador y prioridad en los bloqueos.'],['early','Ventaja de oro al minuto 15','Muestra quién gana la fase inicial, aunque luego pierda la partida.'],['obj','Control de dragones y Barón','Suele separar equipos ordenados de equipos que dependen de peleas.'],['formato','Formato y selección de lado','Un BO1 es más incierto. En series, mira quién elige lado.']]};
const $=s=>document.querySelector(s),app=$('#app');
function h(t,p,...k){const e=document.createElement(t);for(const a in p||{}){const v=p[a];if(v==null||v===false)continue;if(a.startsWith('on'))e[a]=v;else if(a==='class')e.className=v;else if(['value','checked','disabled'].includes(a))e[a]=v;else e.setAttribute(a,v)}e.append(...k.flat(3).filter(x=>x!=null&&x!==false));return e}
const pad=n=>String(n).padStart(2,'0'),dia=(d=new Date)=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate()),mes=()=>dia().slice(0,7);
const sigMes=()=>{const d=new Date;return dia(new Date(d.getFullYear(),d.getMonth()+1,1)).slice(0,7)};
const clp=n=>new Intl.NumberFormat('es-CL',{style:'currency',currency:'CLP',maximumFractionDigits:0}).format(n);
const num=v=>{const n=parseFloat(String(v??'').replace(',','.'));return Number.isFinite(n)?n:null},pc=x=>Math.round(x*100)+'%';
const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,6);
const fecha=s=>{const d=new Date(s);return !s||isNaN(d)?'Sin fecha':d.toLocaleString('es-CL',{weekday:'short',day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})};
let db=null,S={partidos:{},apuestas:{},config:{},datos:{}},dsel='',tab='res',eqLiga='E0',orden='pts',L={},filtro='futbol',liga='todas',modo='cargando';
const aviso=t=>$('#aviso').textContent=t;
const LS='previa-v1',guarda=()=>{try{localStorage.setItem(LS,JSON.stringify({partidos:S.partidos,config:S.config}));return true}catch(e){aviso('Este navegador no permite guardar cambios.');return false}};
async function save(c,id,d){S[c][id]=d;return guarda()}
async function del(c,id){delete S[c][id];return guarda()}
const emp=n=>n==1?'1 empate':n+' empates';
const txt=v=>v==null?'':Array.isArray(v)?v.join('\n'):String(v);
const forma=s=>[...txt(s).toUpperCase()].filter(x=>'GEP'.includes(x));
const ult=s=>txt(s).split('\n').map(l=>{const c=l.split('|').map(x=>x.trim()),m=(c[3]||'').match(/^(\d+)\s*-\s*(\d+)$/);if(c.length<4||!m)return null;const g=+m[1],k=+m[2];return{f:c[0],r:c[1],l:c[2],g,k,pos:+c[4]||null,t:c[5]||'',x:g>k?'G':g<k?'P':'E'}}).filter(Boolean);
const pts=l=>l.reduce((t,x)=>t+(x.x=='G'?3:x.x=='E'?1:0),0),dec=(n,d=1)=>n.toFixed(d).replace('.',',');
const fdat=p=>k=>forma(p['forma'+k]).length?forma(p['forma'+k]):ult(p['ult'+k]).slice(0,5).map(x=>x.x);
const nk=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
function comunes(p){const A=ult(p.seaA||p.ultA),B=ult(p.seaB||p.ultB),o=[];for(const n of new Set(A.map(x=>nk(x.r)))){const y=B.filter(x=>nk(x.r)===n);if(y.length)o.push({n:A.find(x=>nk(x.r)===n).r,A:A.filter(x=>nk(x.r)===n),B:y})}return o}
function valor(p){const f=p.juego==='futbol',q=[[p.a,num(p.cA),num(p.pA)],['Empate',num(p.cE),num(p.pE)],[p.b,num(p.cB),num(p.pB)]].filter(x=>f||x[0]!=='Empate');return q.every(x=>x[1]>1&&x[2]>0)?q.map(([n,c,pr])=>({n,c,pr:pr/100,v:pr/100*c-1})):[]}
const h2h=s=>txt(s).split('\n').map(l=>{const m=l.match(/(\d+)\s*-\s*(\d+)\s*$/);if(!m)return null;const f=l.match(/\d{4}-\d{2}-\d{2}/);return{f:f?f[0]:'',a:+m[1],b:+m[2],t:l.trim()}}).filter(Boolean);
function analisis(p){const E=[],C=[],fa=fdat(p)('A'),fb=fdat(p)('B'),H=h2h(p.h2h),a=p.a,b=p.b;
 const rec=(n,f)=>f.length&&E.push(`${n} ganó ${f.filter(x=>x=='G').length} de sus últimos ${f.length}${f.includes('E')?`, con ${emp(f.filter(x=>x=='E').length)}`:''}.`);rec(a,fa);rec(b,fb);
 if(H.length){const x=H.filter(r=>r.a>r.b).length,y=H.filter(r=>r.b>r.a).length;E.push(`Entre ellos: ${x} para ${a}, ${y} para ${b}${H.length-x-y?` y ${emp(H.length-x-y)}`:''}.`)}
 for(const[n,k]of[[a,'A'],[b,'B']]){const u=ult(p['ult'+k]);if(p.juego!=='futbol'||!u.length)continue;E.push(`${n}: ${dec(u.reduce((t,x)=>t+x.g,0)/u.length)} goles a favor y ${dec(u.reduce((t,x)=>t+x.k,0)/u.length)} en contra por partido, en los últimos ${u.length}.`);
  const po=u.filter(x=>x.pos),al=po.filter(x=>x.pos<=10),ba=po.filter(x=>x.pos>10);if(al.length&&ba.length)E.push(`${n} sacó ${dec(pts(al)/al.length)} puntos por partido ante rivales de la mitad alta y ${dec(pts(ba)/ba.length)} ante la mitad baja.`)}
 if(p._ten){const T=p._ten,sp=SUP[T.su];E.push(`Elo${sp?' mezclado con '+sp:''}: ${a} ${T.eA} y ${b} ${T.eB}.`);
  for(const[n,x]of[[a,T.A],[b,T.B]]){E.push(`${n}: ${x.gy}-${x.py} en el último año${sp?`, ${x.gs}-${x.ps} en ${sp}`:''}.`);if(x.tor)E.push(`${n} ya ganó ${x.tor} partido${x.tor>1?'s':''} en este torneo.`);
   if(x.ret)C.push(`${n} se retiró en su último partido. Puede estar lesionado.`);if(x.dias!=null&&x.dias>45)C.push(`${n} no juega hace ${x.dias} días. Puede venir de lesión o de una pausa larga.`);if(x.dias===null)C.push(`No tengo partidos recientes de ${n}.`)}
  if(T.h2.length)E.push(`Se enfrentaron ${T.h2.length} vez${T.h2.length>1?'es':''} desde que hay datos.`);if(!sp)C.push('No pude saber la superficie del torneo. El Elo no la considera.');C.push('Las lesiones no salen en los datos. Revisa noticias antes de apostar.')}
 if(p._elo){const[x,y,na,nb]=p._elo;E.push(`Elo: ${a} ${x} y ${b} ${y}, con ${na} y ${nb} ${p.juego==='tenis'?'partidos':'series'} jugados en estos meses.`);if(na<5||nb<5)C.push('Uno de los dos tiene muy pocos resultados guardados. El Elo todavía no es confiable.');C.push(p.juego==='tenis'?'El Elo no distingue superficie ni cansancio. Revisa si el torneo es en arcilla, pasto o cemento.':'El Elo solo mira resultados: no sabe de cambios de plantel ni del parche. En pretemporada los equipos cambian mucho.')}
 const cm=comunes(p);if(cm.length){const x=cm.flatMap(c=>c.A),y=cm.flatMap(c=>c.B);if(p.juego==='futbol')E.push(`Ante sus ${cm.length} rivales en común, ${a} sacó ${pts(x)} de ${x.length*3} puntos y ${b} ${pts(y)} de ${y.length*3}.`);else E.push(`Tienen ${cm.length} rivales en común.`);
  if(cm.some(c=>c.A.some(i=>c.B.every(j=>i.l&&j.l&&i.l!==j.l))))C.push('Contra algunos rivales en común, uno jugó de local y el otro de visita. La comparación no es pareja.')}
 const V=valor(p);if(V.length){const m=V.slice().sort((x,y)=>y.v-x.v)[0];if(m.v<=0)C.push('Ninguna cuota paga más que la probabilidad de referencia. No hay un error de cuota a la vista.');else C.push(`${m.n} paga más que la referencia (+${dec(m.v*100)}%). Antes de creerlo, revisa si la referencia está vieja o si hay una baja de última hora.`)}
 if(p.divA&&p.divB&&nk(p.divA)!==nk(p.divB))C.push(`Vienen de divisiones distintas: ${p.divA} y ${p.divB}. Sus estadísticas no se pueden comparar directamente.`);
 if(/amistoso|friendly/i.test(txt(p.torneo)))C.push('Es un amistoso. Los equipos suelen probar jugadores y el resultado importa poco.');
 const q=[[a,num(p.cA)],['Empate',num(p.cE)],[b,num(p.cB)]].filter(x=>x[1]>1);
 const full=num(p.cA)>1&&num(p.cB)>1&&(p.juego!=='futbol'||num(p.cE)>1);
 if(full){const s=q.reduce((t,x)=>t+1/x[1],0);E.push('Según las cuotas y sin el margen de la casa: '+q.map(x=>`${x[0]} ${pc(1/x[1]/s)}`).join(', ')+'.');
  const fav=q.slice().sort((x,y)=>x[1]-y[1])[0],pr=1/fav[1]/s;C.push(`Incluso si las cuotas aciertan, el resultado más probable (${fav[0]}) falla cerca de ${Math.round((1-pr)*100)} de cada 100 veces.`);
  if(s>1.07)C.push(`El margen de la casa es ${((s-1)*100).toFixed(1).replace('.',',')}%. Es alto y juega en tu contra.`)}
 else C.push('Faltan cuotas. Sin ellas no se puede saber si el precio compensa el riesgo.');
 if(fa.length<5||fb.length<5)C.push('Hay menos de cinco resultados recientes por equipo. La forma dice poco.');
 if(!H.length)C.push('No hay historial entre ellos.');else{if(H.length<3)C.push('El historial tiene menos de tres enfrentamientos.');if(H.some(r=>r.f&&Date.now()-new Date(r.f)>365*864e5))C.push('Parte del historial tiene más de un año. Quizás ya no son los mismos equipos.')}
 for(const[n,z]of[[a,'A'],[b,'B']]){const v=bajasDe(p,z);if(!v)C.push(`No se han revisado las bajas de ${n}.`);else{const im=v.filter(x=>!x.fuera&&['Figura','Titular'].includes(x.rol));if(im.length)C.push(`${n} tiene bajas o dudas que importan: ${im.map(x=>x.n).join(', ')}. Sus resultados anteriores pueden no servir.`)}}
 const falta=G[p.juego].filter(x=>!(p.check||{})[x[0]]).length;if(falta)C.push(`Quedan ${falta} puntos de la revisión sin confirmar.`);
 if(!txt(p.fuentes).trim())C.push('Los datos no tienen fuente anotada.');
 if(p.act&&new Date(p.fecha)>Date.now()&&Date.now()-new Date(p.act)>2*864e5)C.push('Los datos se actualizaron hace más de dos días.');
 if(!E.length)E.push('Aún no hay datos para comparar. Edita el partido y agrega forma, historial o cuotas.');
 return{E,C}}
const link=(t,x,c)=>h('a',{href:x,class:c},t);

/* escudos propios: colores e iniciales, no son los oficiales */
const COL={arsenal:'d71920,ffffff','aston villa':'6b1233,9cc4e8',bournemouth:'c8102e,111111',brentford:'d20000,ffffff',brighton:'0057b8,ffffff',chelsea:'1a4fa3,ffffff',coventry:'6cb4e8,ffffff','crystal palace':'1b458f,c4122e',everton:'123a8c,ffffff',fulham:'ffffff,111111',hull:'f18a00,111111',ipswich:'2356a8,ffffff',leeds:'ffffff,1d428a',liverpool:'c8102e,ffffff','man city':'7ab8e6,ffffff','man united':'c70101,111111',newcastle:'111111,ffffff',"nott'm forest":'d3131b,ffffff',sunderland:'e1101a,ffffff',tottenham:'ffffff,132257',inter:'1b4fa0,111111',milan:'c8102e,111111',juventus:'111111,ffffff',napoli:'2a9be0,ffffff',roma:'8e1f2f,f0b323',lazio:'9ccbee,ffffff','real madrid':'ffffff,a58a3a',barcelona:'a5123c,1d3f94','ath madrid':'c8102e,ffffff','bayern munich':'d0102a,ffffff',dortmund:'fde100,111111','paris sg':'12326b,d5203a','boca juniors':'12408f,f5b700','river plate':'ffffff,d5202a','colo colo':'ffffff,111111','u. de chile':'1a3f8f,ffffff'};
let nE=0;function esc(t){const k=can(t);let c=COL[k];if(!c){let z=7;for(const x of k)z=(z*31+x.charCodeAt(0))>>>0;const P=['0b6573','8b2a5b','1d6b42','a8322c','3d4f9e','8a5a00','4a4a55'];c=P[z%7]+','+(z%2?'ffffff':P[(z+3)%7])}const[a,b]=c.split(','),w=txt(t).replace(/[^\p{L}\d ]/gu,'').split(/\s+/).filter(Boolean),i=(w.length>1?w[0][0]+w[1][0]:txt(t).slice(0,3)).toUpperCase();
 const N='http://www.w3.org/2000/svg',E=(n,o,x)=>{const e=document.createElementNS(N,n);for(const q in o)e.setAttribute(q,o[q]);if(x)e.textContent=x;return e},id='e'+nE++,v=E('svg',{viewBox:'0 0 40 48',class:'esc','aria-hidden':'true'}),d='M3 4H37V26C37 36 29 42 20 46C11 42 3 36 3 26Z',cp=E('clipPath',{id});cp.append(E('path',{d}));
 v.append(cp,E('path',{d,fill:'#'+a}),E('rect',{x:0,y:0,width:40,height:13,fill:'#'+b,'clip-path':`url(#${id})`}),E('path',{d,fill:'none',stroke:'#6d7890','stroke-width':1.5}));const osc=parseInt(a.slice(0,2),16)*.3+parseInt(a.slice(2,4),16)*.59+parseInt(a.slice(4),16)*.11<150;v.append(E('text',{x:20,y:32,'text-anchor':'middle','font-size':i.length>2?13:16,'font-weight':700,'font-family':'Arial Narrow,Arial,sans-serif',fill:osc?'#fff':'#111'},i));return v}
const PRIN=[['Inglaterra','Premier League','E0','englandm'],['España','LaLiga','SP1','spainm'],['Italia','Serie A','I1','italym'],['Alemania','Bundesliga','D1','germanym'],['Francia','Ligue 1','F1','francem'],['Portugal','Liga de Portugal','P1','portugalm'],['Países Bajos','Eredivisie','N1','netherlandsm'],['Bélgica','Liga de Bélgica','B1','belgiumm'],['Escocia','Premiership de Escocia','SC0','scotlandm'],['Turquía','Superliga de Turquía','T1','turkeym'],['Grecia','Superliga de Grecia','G1','greecem'],['Argentina','Primera División','argentina','argentina'],['Brasil','Serie A','brazil','brazil'],['México','Liga MX','mexico','mexico'],['Chile','Primera División','chile','']];
let soloPrin=true;const SEC=['E1','E2','E3','EC','SC1','SC2','SC3','D2','I2','SP2','F2'];
const lista=t=>txt(t).split(/[,\n]/).map(x=>x.trim()).filter(Boolean),ape=x=>nk(x).replace(/[’']/g,"'").split(' ').pop();
/* cuántos titulares de aquel partido siguen hoy */
function siguen(p,s,f){const pl=lista(p['plantel'+s]).map(ape);if(!pl.length)return null;const l=txt(p['alin'+s]).split('\n').map(x=>x.split('|').map(y=>y.trim())).find(x=>x[0]===f);if(!l)return null;const T=lista(l[l.length-1]);if(!T.length)return null;const no=T.filter(x=>!pl.includes(ape(x)));return{n:T.length-no.length,t:T.length,no}}
function epoca(p,f){const a=new Date(f+'T12:00'),b=new Date((txt(p.fecha)||dia()).slice(0,10)+'T12:00'),d=Math.round((b-a)/864e5);if(isNaN(d))return'';const Y=b.getFullYear(),m=b.getMonth()+1,cie=m>=9?new Date(Y,8,4):m>=3&&m<=5?new Date(Y,1,6):null;
 const hace=d<45?`hace ${d} días`:d<730?`hace ${Math.floor(d/30.4)} meses`:`hace ${Math.floor(d/365)} años`;return{hace,d,mismo:cie&&a>=cie&&['E0','E1','D1','I1','SP1','F1'].includes(p._k)}}
function plantel(p,s,f){const e=epoca(p,f),q=siguen(p,s,f);if(!e)return null;let t,c,ti;
 if(q){const pc=Math.round(q.n/q.t*100);t='👥 '+pc+'%';c=pc>=80?'ok':pc>=60?'mid':'bad';ti=`Siguen ${q.n} de ${q.t} titulares`+(q.no.length?'. Ya no están: '+q.no.join(', '):'')}
 else if(e.mismo){t='👥 ≈';c='ok';ti='Plantel casi igual'}else if(e.d>365){t='⚠';c='bad';ti='Hace más de un año: probablemente otro plantel'}else{t='?';c='';ti='Titulares sin revisar'}
 return h('span',{class:'tit '+c,title:ti+' ('+e.hace+')',tabindex:'0',onclick:ev=>{ev.target.classList.toggle('abre')}},t,h('span',{class:'tip'},ti+', '+e.hace))}
const leyenda=()=>h('p',{class:'soft ley'},'👥 % de titulares de ese partido que siguen hoy · ? sin revisar · ⚠ hace más de un año. Toca el ícono para ver el detalle.');
/* datos y modelo */
const DIV={E0:'Premier League',E1:'Championship',E2:'League One',E3:'League Two',EC:'National League',SC0:'Premiership de Escocia',SC1:'Championship de Escocia',SC2:'League One de Escocia',SC3:'League Two de Escocia',D1:'Bundesliga',D2:'2. Bundesliga',I1:'Serie A',I2:'Serie B de Italia',SP1:'LaLiga',SP2:'LaLiga 2',F1:'Ligue 1',F2:'Ligue 2',N1:'Eredivisie',B1:'Liga de Bélgica',P1:'Liga de Portugal',T1:'Superliga de Turquía',G1:'Superliga de Grecia'};
const PAIS={Argentina:'Argentina',Brazil:'Brasil',Mexico:'México',USA:'Estados Unidos'};
const AL={'manchester united':'man united','manchester city':'man city','nottingham forest':"nott'm forest",'hull city':'hull','leeds united':'leeds','newcastle united':'newcastle','tottenham hotspur':'tottenham'};
const can=t=>{const k=nk(txt(t).trim());return AL[k]||k};
let mem={};
const M=['g','t','o','c','k'],MN={g:'Goles',t:'Tiros',o:'Tiros al arco',c:'Córners',k:'Tarjetas'};
function ligas(){if(mem.l)return mem.l;const o={};const add=(k,n,f,act)=>{o[k]={n,act,p:f.split('\n').filter(Boolean).map(l=>{const c=l.split(';'),v=i=>c[i]===''||c[i]==null?null:+c[i];return{f:c[0],h:c[1],a:c[2],r:c[13]||'',q:[c[14],c[15],c[16],c[17],c[18]].map(Number),H:{g:v(3),t:v(5),o:v(7),c:v(9),k:v(11)},A:{g:v(4),t:v(6),o:v(8),c:v(10),k:v(12)}}}).sort((x,y)=>x.f.localeCompare(y.f))}};
 add('E0','Premier League',$('#base').textContent.trim(),'2026-12-24');for(const[k,d]of Object.entries(S.datos))if(d.filas&&k!=='fixtures')add(k,d.nombre,d.filas,d.act);return mem.l=o}
function fixtures(){if(mem.f)return mem.f;const o={};for(const l of txt(S.datos.fixtures?.filas).split('\n').filter(Boolean)){const c=l.split(';'),[k,f,a,b,xa,xe,xb,va,ve,vb,arb,vo,vu]=c,V=[va,ve,vb].map(Number),s=V.every(x=>x>1)?V.reduce((t,x)=>t+1/x,0):0,P=i=>s?dec(100/V[i]/s):'';
  o['fx-'+nk(f.slice(0,10)+a+b).replace(/[^a-z0-9]/g,'')]={juego:'futbol',torneo:k,fecha:f,a,b,arb:arb||'',pO:+vo>1&&+vu>1?1/vo/(1/vo+1/vu):null,cA:xa,cE:xe,cB:xb,pA:P(0),pE:P(1),pB:P(2),pf:'mejor cuota y promedio del mercado de Football-Data.co.uk, sin el margen de la casa',fuentes:'https://football-data.co.uk/matches.php',act:S.datos.fixtures.act}}return mem.f=o}

function lolR(g='lol'){if(mem['e'+g])return mem['e'+g];const loc=t=>{const d=new Date(t.replace(' ','T')+':00Z');return isNaN(d)?t:dia(d)+'T'+pad(d.getHours())+':'+pad(d.getMinutes())};
 const R=txt(S[g]?.filas).split('\n').filter(Boolean).map(l=>{const c=l.split(';'),[f,t,a,b,x,y]=c,v=g!=='lol';return{f:loc(f),t,a,b,x:x===''||x==null?null:+x,y:y===''||y==null?null:+y,bo:v?'':c[6],cA:v?c[6]||'':'',cB:v?c[7]||'':''}});
 const elo={},E=t=>elo[t]??1500;for(const r of R)if(r.x!=null&&r.y!=null&&r.x!==r.y){const ea=1/(1+10**((E(r.b)-E(r.a))/400)),s=r.x>r.y?1:0,k=24*Math.min(2,1+Math.abs(r.x-r.y)/3);r.ea=ea;elo[r.a]=E(r.a)+k*(s-ea);elo[r.b]=E(r.b)-k*(s-ea)}
 return mem['e'+g]={R,elo,E}}

const SUP={Hard:'cemento',Clay:'arcilla',Grass:'pasto',Carpet:'carpeta'};
function tenH(){if(mem.tenh)return mem.tenh;const P={},key=n=>{const t=nk(txt(n)).replace(/[^a-z .,'-]/g,'').trim();let sur,ini;if(t.includes(',')){[sur,ini]=t.split(',').map(x=>x.trim())}else{const w=t.split(/\s+/);if(w.length>1&&/\.$/.test(w[w.length-1])){ini=w.pop();sur=w.join(' ')}else return null}return sur.replace(/\s+/g,' ')+'|'+(ini||'')[0]};
 const R=txt(S.tenh?.filas).split('\n').filter(Boolean).map(l=>{const[f,tour,t,su,rd,w,lo,ws,ls,c]=l.split(';');return{f,tour,t,su,rd,w,l:lo,ws,ls,c}});
 const g=k=>P[k]||(P[k]={e:1500,n:0,s:{},m:[]}),K=n=>250/Math.pow(n+5,.4);
 for(const r of R){const kw=key(r.w),kl=key(r.l);if(!kw||!kl)continue;const W=g(kw),L=g(kl);W.name=r.w;L.name=r.l;
  const ea=1/(1+10**((L.e-W.e)/400));W.e+=K(W.n)*(1-ea);L.e-=K(L.n)*(1-ea);W.n++;L.n++;
  if(r.su){const sw=W.s[r.su]||(W.s[r.su]={e:1500,n:0}),sl=L.s[r.su]||(L.s[r.su]={e:1500,n:0}),es=1/(1+10**((sl.e-sw.e)/400));sw.e+=K(sw.n)*(1-es);sl.e-=K(sl.n)*(1-es);sw.n++;sl.n++}
  W.m.push({...r,gano:1,riv:r.l});L.m.push({...r,gano:0,riv:r.w,ret:/retir/i.test(r.c)})}
 const idx={};for(const k in P){const sur=k.split('|')[0];(idx[sur.split(' ').pop()]||(idx[sur.split(' ').pop()]=[])).push(k)}
 const busca=n=>{const d=key(n);if(d&&P[d])return d;const w=nk(txt(n)).replace(/[^a-z '-]/g,'').trim().split(/\s+/);if(w.length<2)return null;
  for(let i=1;i<w.length;i++){const sur=w.slice(i).join(' '),c=(idx[w[w.length-1]]||[]).filter(k=>k.split('|')[0]===sur&&k.split('|')[1]===w[0][0]);if(c.length)return c[0]}return null};
 return mem.tenh={P,R,busca}}
function tenSup(t){const n=nk(txt(t));if(/australian|us open|miami|indian wells|cincinnati|shanghai|paris|vienna|dubai|doha/.test(n)&&!/roland|french/.test(n))return'Hard';if(/roland|french|madrid|rome|roma|monte|barcelona|hamburg/.test(n))return'Clay';if(/wimbledon|halle|queen|s-hertogenbosch|eastbourne/.test(n))return'Grass';
 const{R}=tenH(),w=n.split(/\s+/).filter(x=>x.length>3);for(let i=R.length-1;i>=0;i--){const r=nk(R[i].t);if(w.some(x=>r.includes(x)))return R[i].su}return''}
function tenExtra(o){const H=tenH(),ka=H.busca(o.a),kb=H.busca(o.b);if(!ka||!kb)return o;const A=H.P[ka],B=H.P[kb],su=tenSup(o.torneo),f=(txt(o.fecha)||'9999').slice(0,10);
 const el=x=>{const s=su&&x.s[su];return s&&s.n>=5?(x.e+s.e)/2:x.e},ea=1/(1+10**((el(B)-el(A))/400));
 const info=x=>{const m=x.m.filter(r=>r.f<f),u=m[m.length-1],y=m.filter(r=>r.f>=dia(new Date(Date.now()-365*864e5))),ys=y.filter(r=>r.su===su),tor=m.filter(r=>(new Date(f)-new Date(r.f))/864e5<=10&&nk(r.t).split(' ').some(w=>w.length>3&&nk(o.torneo||'').includes(w)));
  return{dias:u?Math.round((new Date(f)-new Date(u.f))/864e5):null,ret:u&&u.ret,ultG:u?u.gano:null,gy:y.filter(r=>r.gano).length,py:y.length-y.filter(r=>r.gano).length,gs:ys.filter(r=>r.gano).length,ps:ys.length-ys.filter(r=>r.gano).length,tor:tor.filter(r=>r.gano).length,f5:m.slice(-5).map(r=>r.gano?'G':'P').join('')}};
 const h2=A.m.filter(r=>r.f<f&&H.busca(r.riv)===kb);
 o.pA=dec(ea*100);o.pB=dec((1-ea)*100);o.pf=`Elo de tenis con ${H.R.length} partidos de Tennis-Data${su?', mezclado con el Elo en '+SUP[su]:''}`;
 o._ten={su,A:info(A),B:info(B),eA:Math.round(el(A)),eB:Math.round(el(B)),h2:h2.map(r=>`${r.f} ${r.gano?'2-0':'0-2'} ${SUP[r.su]||''}`)};
 if(!txt(o.formaA))o.formaA=o._ten.A.f5;if(!txt(o.formaB))o.formaB=o._ten.B.f5;
 o.h2h=h2.slice().reverse().map(r=>`${r.f} ${r.gano?'1-0':'0-1'}`).join('\n');return o}
function lolFx(g='lol'){const{R}=lolR(g),o={},lim=dia(new Date(Date.now()-864e5));for(const r of R)if(r.x==null&&r.f.slice(0,10)>=lim)o[g+'-'+nk(r.f+r.a+r.b).replace(/[^a-z0-9]/g,'')]={juego:g,torneo:r.t,fecha:r.f,a:r.a,b:r.b,formato:r.bo?'Bo'+r.bo:'',cA:r.cA,cB:r.cB,fuentes:g==='lol'?'https://lol.fandom.com':'https://oddspapi.io',pf:'',act:S[g]?.act};return o}
function lolEnrich(p){const{R,E}=lolR(p.juego),f=txt(p.fecha)||'9999',o={...p};const jug=R.filter(r=>r.x!=null&&r.f<f);
 for(const[t,s]of[[p.a,'A'],[p.b,'B']]){const m=jug.filter(r=>r.a===t||r.b===t).reverse().map(r=>{const yo=r.a===t;return`${r.f.slice(0,10)} | ${yo?r.b:r.a} | - | ${yo?r.x+'-'+r.y:r.y+'-'+r.x} | | ${r.t}`});o['sea'+s]=m.join('\n');if(!txt(o['ult'+s]))o['ult'+s]=m.slice(0,10).join('\n')}
 if(!txt(o.h2h))o.h2h=jug.filter(r=>(r.a===p.a&&r.b===p.b)||(r.a===p.b&&r.b===p.a)).reverse().map(r=>`${r.f.slice(0,10)} ${r.a===p.a?r.x+'-'+r.y:r.y+'-'+r.x}`).join('\n');
 const na=jug.filter(r=>r.a===p.a||r.b===p.a).length,nb=jug.filter(r=>r.a===p.b||r.b===p.b).length;
 if(!p.pA&&na>=5&&nb>=5){const ea=1/(1+10**((E(p.b)-E(p.a))/400));o.pA=dec(ea*100);o.pB=dec((1-ea)*100);o.pf=`Elo propio con ${jug.length} series de ${p.juego==='lol'?'Leaguepedia':'OddsPapi'}`}
 o._elo=[Math.round(E(p.a)),Math.round(E(p.b)),na,nb];if(p.juego==='tenis'&&S.tenh){o.pA='';o.pB='';const t=tenExtra({...o,pA:'',pB:''});if(t._ten){delete t._elo;return t}}return o}
function todos(){const o={},fx={...fixtures(),...lolFx('lol'),...lolFx('valorant'),...lolFx('tenis')},key=p=>txt(p.fecha).slice(0,10)+can(p.a)+can(p.b),m={};for(const[i,p]of Object.entries(fx)){o[i]=p;m[key(p)]=i}
 for(const[i,p]of Object.entries(S.partidos)){const j=p.juego==='futbol'&&m[key(p)],x=j&&fx[j];if(x)delete o[j];o[i]=x&&!p.cA?{...p,pO:x.pO,arb:p.arb||x.arb,cA:x.cA,cE:x.cE,cB:x.cB,pA:x.pA,pE:x.pE,pB:x.pB,pf:x.pf}:p}return o}
function buscaLiga(a,b){const x=can(a),y=can(b);for(const[k,l]of Object.entries(ligas())){const s=l.s||(l.s=new Set(l.p.flatMap(p=>[can(p.h),can(p.a)])));if(s.has(x)&&s.has(y))return k}return null}
function modelo(k,a,b,f,bj){const L=ligas()[k].p.filter(p=>p.f<f),x=can(a),y=can(b),R={n:L.length};if(L.length<20)return null;
 for(const m of M){const q=L.filter(p=>p.H[m]!=null&&p.A[m]!=null);if(q.length<20)continue;const h=q.reduce((t,p)=>t+p.H[m],0)/q.length,v=q.reduce((t,p)=>t+p.A[m],0)/q.length;
  const fz=(t,at)=>{let s=0,n=0;for(const p of q){if(can(p.h)===t){s+=at?p.H[m]/h:p.A[m]/v;n++}else if(can(p.a)===t){s+=at?p.A[m]/v:p.H[m]/h;n++}}return(s+8)/(n+8)};
  R[m]={fa:fz(x,1)*fz(y,0),fb:fz(y,1)*fz(x,0),h,v,l:h+v};R[m].a=h*R[m].fa;R[m].b=v*R[m].fb}
 if(R.g&&R.o){R.g.a=R.g.h*(R.g.fa+R.o.fa)/2;R.g.b=R.g.v*(R.g.fb+R.o.fb)/2}
 if(!R.g)return null;const po=(l,i)=>{let r=Math.exp(-l);for(let j=1;j<=i;j++)r*=l/j;return r};let A=0,E=0,B=0,am=0;const mk=[];
 for(let i=0;i<11;i++)for(let j=0;j<11;j++){const z=po(R.g.a,i)*po(R.g.b,j);i>j?A+=z:i<j?B+=z:E+=z;if(i&&j)am+=z;mk.push([i+'-'+j,z])}const s=A+E+B;
 R.p=[A/s,E/s,B/s];R.am=am/s;R.mk=mk.sort((u,w)=>w[1]-u[1]).slice(0,5);R.mas=(m,n)=>{let t=0;const l=R[m].a+R[m].b;for(let i=0;i<=n;i++)t+=po(l,i);return 1-t};
 R.lm=n=>{const q=L.filter(p=>p.H.g+p.A.g>n).length;return q/L.length};R.lam=L.filter(p=>p.H.g&&p.A.g).length/L.length;return R}
function tablaL(k,f='9999'){const T={},yr=k==='chile-1'?(ligas()[k].p.filter(p=>p.f<f).pop()?.f||'').slice(0,4):'';for(const p of ligas()[k].p){if(p.f>=f||!p.f.startsWith(yr))continue;for(const[t,x,y]of[[p.h,p.H,p.A],[p.a,p.A,p.H]]){const r=T[t]||(T[t]={t,n:0,pts:0,dg:0,s:{},z:{},c:{}});r.n++;r.pts+=x.g>y.g?3:x.g===y.g?1:0;r.dg+=x.g-y.g;for(const m of M)if(x[m]!=null&&y[m]!=null){r.s[m]=(r.s[m]||0)+x[m];r.z[m]=(r.z[m]||0)+y[m];r.c[m]=(r.c[m]||0)+1}}}
 return Object.values(T).sort((x,y)=>y.pts-x.pts||y.dg-x.dg||(y.s.g||0)-(x.s.g||0)).map((r,i)=>({...r,pos:i+1}))}
const prom=(r,m,z)=>r.c[m]?r[z?'z':'s'][m]/r.c[m]:null;
function enrich(p){if(['lol','valorant','tenis'].includes(p.juego))return S[p.juego]?lolEnrich(p):p;if(p.juego!=='futbol')return p;const k=buscaLiga(p.a,p.b);if(!k)return p;const f=(txt(p.fecha)||'9999').slice(0,10),L=ligas()[k],T=tablaL(k,f),o={...p,_k:k};
 if(!txt(o.h2h)){const x=can(p.a),y=can(p.b),H=[];for(const l of Object.values(ligas()))for(const z of l.p)if(z.f<f&&((can(z.h)===x&&can(z.a)===y)||(can(z.h)===y&&can(z.a)===x)))H.push(`${z.f} ${can(z.h)===x?z.H.g+'-'+z.A.g:z.A.g+'-'+z.H.g}`);o.h2h=[...new Set(H)].sort().reverse().join('\n')}
 for(const[t,s]of[[p.a,'A'],[p.b,'B']]){const r=T.find(x=>can(x.t)===can(t));if(!r)continue;const sea=L.p.filter(x=>x.f<f&&(can(x.h)===can(t)||can(x.a)===can(t))).reverse().map(x=>{const h=can(x.h)===can(t),v=h?x.a:x.h;return`${x.f} | ${v} | ${h?'L':'V'} | ${h?x.H.g+'-'+x.A.g:x.A.g+'-'+x.H.g} | ${T.find(z=>z.t===v)?.pos||''}`});o['sea'+s]=sea.join('\n');if(!txt(o['ult'+s]))o['ult'+s]=sea.slice(0,10).join('\n');
  o['pos'+s]=o['pos'+s]||r.pos+'°';o['div'+s]=o['div'+s]||L.n;if(!txt(o['st'+s]))o['st'+s]=M.filter(m=>r.c[m]).flatMap(m=>[`${MN[m]} a favor: ${dec(prom(r,m))}`,`${MN[m]} en contra: ${dec(prom(r,m,1))}`]).join('\n')}
 return o}
let manana=false;
function vLista(on){const favs=S.config.favs?.ids||[],now=Date.now()-3*36e5,T=Object.entries(todos()).filter(([,p])=>J[p.juego]);if(!J[filtro])filtro='futbol';
 const hoy=new Date(),man=new Date(hoy.getFullYear(),hoy.getMonth(),hoy.getDate()+1,12),dd=manana?dia(man):dia(hoy),del=(g,f)=>T.filter(([,p])=>p.juego===g&&txt(p.fecha).startsWith(f)),D=del(filtro,dd);
 const l=D.sort((x,y)=>favs.includes(y[0])-favs.includes(x[0])||txt(x[1].fecha).localeCompare(txt(y[1].fecha))),gr={};for(const x of l)(gr[x[1].torneo||J[x[1].juego]]||=[]).push(x);
 const nd=d=>{const t=d.toLocaleDateString('es-CL',{weekday:'long',day:'numeric'}).replace(',','');return t[0].toUpperCase()+t.slice(1)},tb=(id,t,n,on,fn)=>h('button',{type:'button',id,'aria-pressed':String(on),onclick:()=>{fn();render()}},t,h('span',{class:'num'},n));
 const sig=T.filter(([,p])=>p.juego===filtro&&txt(p.fecha).slice(0,10)>dia(man)).map(([,p])=>p.fecha.slice(0,10)).sort()[0];
 return h('div',{class:'lista'},h('div',{class:'juegos',role:'group','aria-label':'Tipo de juego'},Object.entries(J).map(([k,t])=>tb('j-'+k,t,del(k,dd).length,filtro===k,()=>filtro=k))),
 h('div',{class:'dias',role:'group','aria-label':'Fecha'},tb('d-hoy','Hoy, '+nd(hoy).toLowerCase(),del(filtro,dia(hoy)).length,!manana,()=>manana=false),tb('d-man',nd(man),del(filtro,dia(man)).length,manana,()=>manana=true)),
 modo==='cargando'?h('p',{},'Cargando tus partidos…'):!l.length?h('div',{class:'board'},h('h3',{},`No hay partidos de ${J[filtro]} este día`),h('p',{},sig?`Los próximos son el ${new Date(sig+'T12:00').toLocaleDateString('es-CL',{weekday:'long',day:'numeric',month:'long'})}. Aparecerán aquí un día antes.`:'Todavía no hay otros cargados.')):null,
 Object.entries(gr).map(([t,x])=>h('section',{},h('h3',{},t),x.map(([id,p])=>h('div',{class:'fila','data-on':id===on?'1':null},h('a',{class:'match',href:'#partido-'+id},h('span',{class:'big eq'},p.a,esc(p.a)),h('span',{class:'mid'},txt(p.fecha).slice(11,16)||'Sin hora',p.fecha&&new Date(p.fecha)<now?h('div',{},'Jugado'):null),h('span',{class:'big eq'},esc(p.b),p.b)),
  h('button',{type:'button',class:'fav',id:'f-'+id,'aria-label':'Favorito','aria-pressed':String(favs.includes(id)),onclick:async()=>{await save('config','favs',{ids:favs.includes(id)?favs.filter(z=>z!==id):[...favs,id]});render()}},favs.includes(id)?'★':'☆'))))))}
function med(t,v,l,f=dec){const mx=Math.max(v,l)*1.35||1;return h('div',{class:'med'},h('span',{},t),h('b',{},f(v)),h('div',{class:'pista'},h('i',{style:`width:${v/mx*100}%`}),l?h('u',{style:`left:${l/mx*100}%`}):null),l?h('span',{class:'soft'},'Promedio de la liga: '+f(l)):null)}
function vModelo(p){const k=p._k;if(p.juego!=='futbol')return h('p',{class:'board'},'El cálculo automático es solo para fútbol. Para este juego usa la pestaña Análisis.');if(!k)return h('p',{class:'board'},'No tengo resultados de estos dos equipos en una misma liga. Si juegan en divisiones distintas, no los comparo, porque sus números no valen lo mismo.');
 const R=modelo(k,p.a,p.b,(txt(p.fecha)||'9999').slice(0,10));if(!R)return h('p',{class:'board'},'Aún hay muy pocos partidos de esta liga para calcular.');
 const eq=m=>R[m]?[(()=>{const A=R[m].a,B=R[m].b,d=A-B,f=d>=0?p.a:p.b,w=Math.round(A/(A+B)*100);return h('div',{class:'cmpx'},h('div',{class:'cmph'},h('span',{class:'soft'},MN[m]+' esperados'),h('b',{class:'acc big'},dec(A+B,2))),h('div',{class:'cmpg'},h('div',{class:'ct'},esc(p.a),h('span',{},p.a),h('b',{class:'acc num'},dec(A,2))),h('div',{class:'cmid'},h('div',{class:'pill'},h('b',{class:'acc'},'+'+dec(Math.abs(d),2)),h('span',{class:'soft'},' a favor de '+f)),h('div',{class:'cbar'},h('div',{style:`width:${w}%`}))),h('div',{class:'ct'},esc(p.b),h('span',{},p.b),h('b',{class:'num'},dec(B,2)))))})(),med('Promedio de la liga',R[m].l,0)]:[h('p',{},'Esta liga no trae '+MN[m].toLowerCase()+'.')];
 const mas=(m,ns)=>R[m]?ns.map(n=>med(`Más de ${dec(n)} ${MN[m].toLowerCase()}`,R.mas(m,Math.floor(n)),0,pc)):[];
 const arbi=()=>{if(!p.arb)return null;const q=ligas()[k].p.filter(x=>x.r===p.arb&&x.H.k!=null&&x.A.k!=null);return q.length?{n:q.length,t:q.reduce((t,x)=>t+x.H.k+x.A.k,0)/q.length}:null},AR=arbi();
 const fav=R.p[0]>=R.p[2]?[p.a,R.p[0]]:[p.b,R.p[2]],tot=m=>R[m]?dec(R[m].a+R[m].b,2):null;
 const resumen=h('div',{class:'resu'},h('h3',{},'Análisis del partido'),h('p',{},`${fav[0]} tiene más opciones de ganar según el modelo (${pc(fav[1])}); el empate está en ${pc(R.p[1])}. Se esperan ${dec(R.g.a+R.g.b,2)} goles: ${p.a} ${dec(R.g.a,2)} y ${p.b} ${dec(R.g.b,2)}. Más de 2,5 goles: ${pc(R.mas('g',2))}; ambos marcan: ${pc(R.am)}.`+[['t','tiros'],['o','tiros al arco']].filter(([m])=>R[m]).map(([m,n])=>` ${n[0].toUpperCase()+n.slice(1)} esperados: ${tot(m)}.`).join('')));
 const bar=(t,L)=>h('div',{class:'bars'},h('h3',{},t),h('div',{class:'bwrap'},L.map(([n,v])=>{const c=v>=.7?'ok':v>=.45?'mid':'bad';return h('div',{class:'bcol2'},h('span',{class:'bp'},pc(v)),h('div',{class:'btr'},h('div',{class:'bfill '+c,style:`height:${Math.round(v*100)}%`})),h('span',{class:'bl'},n))})));
 const lin=m=>{if(!R[m])return[];const l=R[m].a+R[m].b,b=Math.max(0,Math.round(l)-3);return[0,1,2,3,4,5].map(i=>b+i+.5)};
 const barM=(m,t)=>R[m]?bar(t,lin(m).map(n=>['+'+dec(n),R.mas(m,Math.floor(n))])):null;
 const barG=()=>bar('Goles: probabilidad',[['Ambos marcan',R.am],...[0.5,1.5,2.5,3.5,4.5].map(n=>['+'+dec(n),R.mas('g',Math.floor(n))])]);
 const cola=(l,n)=>{let r=Math.exp(-l),t=r;for(let j=1;j<=n;j++){r*=l/j;t+=r}return Math.max(0,1-t)};
 const pcc=v=>h('span',{class:'tc '+(v>=.7?'ok':v>=.45?'mid':'bad')},v<.01&&v>0?dec(v*100,1)+'%':pc(v));
 const tend=(m,t)=>{if(!R[m])return null;const a=R[m].a,b=R[m].b,l=a+b,ini=Math.max(0,Math.floor(Math.min(a,b))-1),L=Array.from({length:10},(_,i)=>ini+i);
  return h('div',{class:'tend'},h('h3',{},t),tabla(['',p.a,p.b,'Partido'],[[ 'Esperado',h('b',{},dec(a,2)),h('b',{},dec(b,2)),h('b',{},dec(l,2))],...L.map(n=>['Más de '+n+',5',pcc(cola(a,n)),pcc(cola(b,n)),pcc(R.mas(m,n))])]))};
 const T={res:()=>[tVered(p,R),tElo(p,R),tDesc(p),tForma(p,R),resumen,h('p',{class:'soft'},'Desde aquí hacia abajo, los números son solo del modelo, sin cuotas ni bajas.'),h('div',{class:'probt'},h('span',{},p.a+' '+pc(R.p[0])),h('span',{},'Empate '+pc(R.p[1])),h('span',{},p.b+' '+pc(R.p[2]))),h('div',{class:'prob','aria-hidden':'true'},R.p.map(x=>h('span',{style:`width:${x*100}%`}))),med('Goles esperados',R.g.a+R.g.b,R.g.l,x=>dec(x,2)),med('Ambos marcan',R.am,R.lam,pc),med('Más de 2,5 goles',R.mas('g',2),R.lm(2),pc),...['t','o'].filter(m=>R[m]).map(m=>med(MN[m]+' esperados'.replace('os',m==='k'?'as':'os'),R[m].a+R[m].b,R[m].l))],
 g:()=>[barG(),tend('g','Tendencia de goles'),...eq('g'),med('Ambos marcan',R.am,R.lam,pc),...[1,2,3].map(n=>med(`Más de ${n},5 goles`,R.mas('g',n),R.lm(n),pc)),h('h3',{},'Marcadores más probables'),h('p',{},R.mk.map(([a,z])=>`${a} (${pc(z)})`).join(', '))],
 t:()=>[tSenal(p,R),barM('t','Tiros: probabilidad'),tend('t','Tendencia de tiros'),barM('o','Tiros al arco: probabilidad'),tend('o','Tendencia de tiros al arco'),...eq('t'),...eq('o')],c:()=>[barM('c','Córners: probabilidad'),tend('c','Tendencia de córners'),...eq('c'),...mas('c',[8.5,9.5,10.5])],k:()=>[tArb(p,R),barM('k','Tarjetas: probabilidad'),tend('k','Tendencia de tarjetas'),...eq('k'),...mas('k',[3.5,4.5,5.5])]};
 const rf=[p.pA,p.pE,p.pB].map(num),df=rf.every(x=>x>0)?Math.max(...rf.map((x,i)=>Math.abs(x/100-R.p[i]))):0;
 return h('div',{class:'board'},(T[tab]||T.res)(),rf.every(x=>x>0)&&tab==='res'?h('p',{},`Referencia del mercado: ${p.a} ${dec(rf[0],0)}%, empate ${dec(rf[1],0)}%, ${p.b} ${dec(rf[2],0)}%.`,df>=.12?h('b',{class:'bad'},' Mi cálculo se aleja mucho de ella. Lo más probable es que al cálculo le falte información, no que la cuota esté mal.'):null):null,h('p',{class:'soft'},`Estimación simple con ${R.n} partidos de ${ligas()[k].n}. No considera bajas, descanso ni motivación.`))}
function chips(f){return h('span',{},f.length?f.map(x=>h('span',{class:'f '+(x=='G'?'ok':x=='P'?'bad':''),title:{G:'Ganó',E:'Empató',P:'Perdió'}[x]},x)):'Sin datos')}
function confirmar(t,fn){const b=h('button',{type:'button'},t);let ok=0;b.onclick=()=>{if(ok)return fn();ok=1;b.textContent='¿Seguro? '+t;setTimeout(()=>{ok=0;b.textContent=t},4000)};return b}
const tabla=(hd,rows)=>h('div',{class:'scroll'},h('table',{},h('thead',{},h('tr',{},hd.map(x=>h('th',{},x)))),h('tbody',{},rows.map(r=>h('tr',{},r.map(c=>h('td',{},c)))))));
const res=x=>[h('span',{class:'f '+(x.x=='G'?'ok':x.x=='P'?'bad':'')},x.x),` ${x.g}-${x.k} ${({L:'local',V:'visita'})[x.l]||x.l}`];
function proms(p,r){const P=s=>txt(s).split('\n').map(l=>{const i=l.lastIndexOf(':');return i>0?[l.slice(0,i).trim(),l.slice(i+1).trim()]:null}).filter(Boolean),A=P(p.stA),B=P(p.stB);if(!A.length&&!B.length)return null;const ks=[...new Set([...A,...B].map(x=>x[0]))],g=(l,k)=>(l.find(x=>x[0]===k)||[,'Sin datos'])[1];return h('section',{class:'board'},h('h3',{},'Promedios por partido'),ks.map(k=>r(k,g(A,k),g(B,k))))}
function tPrensa(p){const m=S.noti?.previas||{},k=Object.keys(m).find(z=>{const[a,b]=z.split('|');return can(a)===can(p.a)&&can(b)===can(p.b)}),l=k?m[k]:null,x='https://x.com/search?f=live&q='+encodeURIComponent(`"${p.a}" "${p.b}"`);
 return h('section',{class:'calc'},h('h3',{},'Lo que dicen los que saben'),l&&l.length?l.map(([f,t,u])=>h('p',{class:'noti'},/^https:\/\//.test(u)?h('a',{href:u,target:'_blank',rel:'noopener'},t):t,f?h('span',{class:'soft'},' '+f.split('-').reverse().join('-')):null)):h('p',{class:'soft'},l?'No encontré previas de prensa para este partido.':'Las previas de la prensa se buscan solas cuando el partido está cerca.'),
  h('p',{},h('a',{href:x,target:'_blank',rel:'noopener',class:'btn'},'Ver qué dicen en X')),h('p',{class:'soft'},'Son titulares para que tú los leas. No cambian los porcentajes ni la recomendación. Ojo: muchos sitios de pronósticos ganan plata si apuestas.'))}
function tNoti(p){if(!['tenis','futbol','lol','valorant'].includes(p.juego))return null;const q=n=>'https://news.google.com/search?hl=es-419&gl=CL&ceid=CL:es-419&q='+encodeURIComponent(`"${n}" ${p.juego==='tenis'?'lesión OR injury OR retiro':'lesión OR baja OR injury'}`);
 const N=S.noti?.por||{};return h('section',{class:'calc'},h('h3',{},'Titulares de lesiones'),h('div',{class:'two'},[p.a,p.b].map(n=>{const l=N[n];return h('div',{},h('b',{},n),l&&l.length?l.map(([f,t,u])=>h('p',{class:'noti'},/^https:\/\//.test(u)?h('a',{href:u,target:'_blank',rel:'noopener'},t):t,f?h('span',{class:'soft'},' '+f.split('-').reverse().join('-')):null)):h('p',{class:'soft'},l?'Sin titulares de lesiones en los últimos cuatro días.':'Se buscan solos cuando el partido está cerca.'),h('a',{href:q(n),target:'_blank',rel:'noopener'},'Buscar más'))})))}
function arbInfo(p,R){if(!p.arb||!p._k)return null;const L=ligas()[p._k].p,q=L.filter(x=>x.r===p.arb&&x.H.k!=null&&x.A.k!=null);if(!q.length)return{n:0};const t=q.reduce((s,x)=>s+x.H.k+x.A.k,0)/q.length;return{n:q.length,t,liga:R&&R.k?R.k.l:null}}
function tArb(p,R){if(!p.arb)return h('section',{class:'calc'},h('h3',{},'Árbitro'),h('p',{class:'soft'},'Todavía no se sabe quién dirige este partido.'));const A=arbInfo(p,R);
 return h('section',{class:'arb'},h('div',{},h('span',{class:'soft'},'Árbitro'),h('b',{class:'big2'},p.arb)),h('div',{class:'arbn'},h('div',{},h('span',{class:'soft'},'Tarjetas por partido'),h('b',{class:'acc big'},A.n?dec(A.t,2):'Sin datos')),h('div',{},h('span',{class:'soft'},'Partidos dirigidos'),h('b',{class:'big'},A.n)),h('div',{},h('span',{class:'soft'},'Promedio de la liga'),h('b',{class:'big'},A.liga?dec(A.liga,2):'—'))),
  A.n&&A.liga?h('p',{class:A.t>A.liga+.5?'bad':A.t<A.liga-.5?'ok':'soft'},A.t>A.liga+.5?'Saca más tarjetas que el promedio.':A.t<A.liga-.5?'Saca menos tarjetas que el promedio.':'Está cerca del promedio de la liga.'):null)}
/* ---- mercados de Xperto ---- */
const PO=(l,n)=>{const r=[Math.exp(-l)];for(let i=1;i<=n;i++)r.push(r[i-1]*l/i);return r};
function reja(la,lb){const x=PO(la,10),y=PO(lb,10),r={1:0,X:0,2:0,o15:0,o25:0,o35:0,am:0,s:0};for(let i=0;i<11;i++)for(let j=0;j<11;j++){const z=x[i]*y[j];r.s+=z;r[i>j?1:i<j?2:'X']+=z;if(i+j>1)r.o15+=z;if(i+j>2)r.o25+=z;if(i+j>3)r.o35+=z;if(i&&j)r.am+=z}
 for(const k in r)if(k!=='s')r[k]/=r.s;for(const[c,v]of[['h',x],['a',y]]){let t=0;for(const n of[0,1,2]){t+=v[n];r[c+n]=1-t}}return r}
/* goles esperados que explican las cuotas del mercado */
function delMerc(m,tot){let a=tot*.55,b=tot*.45,st=.4;const e=(u,v)=>{if(u<.1||v<.1)return 9;const r=reja(u,v);return(r[1]-m.p[0])**2+(r[2]-m.p[2])**2+(m.o?(r.o25-m.o)**2:.02*(u+v-tot)**2)};let f=e(a,b);
 while(st>.012){let ok=false;for(const[u,v]of[[a+st,b],[a-st,b],[a,b+st],[a,b-st],[a+st,b+st],[a-st,b-st],[a+st,b-st],[a-st,b+st]]){const g=e(u,v);if(g<f){f=g;a=u;b=v;ok=true}}if(!ok)st/=2}return[a,b]}
const PM=.6; /* peso del mercado frente al modelo */
function xpro(R,m,fA=1,fB=1){const a0=R.g.a*fA,b0=R.g.b*fB;let a=a0,b=b0,r=reja(a,b);if(m){const[u,v]=delMerc(m,a0+b0);a=u**PM*a0**(1-PM);b=v**PM*b0**(1-PM);const z=reja(a,b);['1','X','2'].forEach((k,i)=>z[k]=PM*m.p[i]+(1-PM)*r[k]);if(m.o)z.o25=PM*m.o+(1-PM)*r.o25;r=z}
 const w=m?.25:.5;r.am=(1-w)*r.am+w*R.lam;r.la=a;r.lb=b;return r}
const mercDe=p=>{const g=[p.pA,p.pE,p.pB].map(num);return g.every(x=>x>0)?{p:g.map(x=>x/100),o:p.pO||null}:null};
const mercJug=x=>{const q=x.q||[];if(![0,1,2].every(i=>q[i]>1))return null;const s=1/q[0]+1/q[1]+1/q[2];return{p:[0,1,2].map(i=>1/q[i]/s),o:q[3]>1&&q[4]>1?1/q[3]/(1/q[3]+1/q[4]):null}};
/* [grupo, clave, nombre, probabilidad, acierta(golesLocal, golesVisita)] */
function xmerc(r,A,B){const o=[['Quién gana','1','Gana '+A,r[1],(x,y)=>x>y],['Quién gana','X','Empate',r.X,(x,y)=>x===y],['Quién gana','2','Gana '+B,r[2],(x,y)=>x<y]];
 for(const n of[2,3])o.push([`Más o menos de ${n},5`,'o'+n,`Más de ${n},5 goles`,r['o'+n+'5'],(x,y)=>x+y>n],[`Más o menos de ${n},5`,'u'+n,`Menos de ${n},5 goles`,1-r['o'+n+'5'],(x,y)=>x+y<=n]);
 o.push(['Ambos anotan','si','Ambos anotan: sí',r.am,(x,y)=>x>0&&y>0],['Ambos anotan','no','Ambos anotan: no',1-r.am,(x,y)=>!(x>0&&y>0)]);
 for(const[c,N,f]of[['h',A,(x,y)=>x],['a',B,(x,y)=>y]])for(const n of[0,1,2])o.push([(c==='h'?'Goles del local: ':'Goles de la visita: ')+N,c+n,`${N}: más de ${n},5`,r[c+n],(x,y)=>f(x,y)>n],[(c==='h'?'Goles del local: ':'Goles de la visita: ')+N,c+n+'u',`${N}: menos de ${n},5`,1-r[c+n],(x,y)=>f(x,y)<=n]);
 o.push(['Doble oportunidad','1X',`${A} o empate`,r[1]+r.X,(x,y)=>x>=y],['Doble oportunidad','X2',`${B} o empate`,r[2]+r.X,(x,y)=>x<=y],['Doble oportunidad','12','No hay empate',r[1]+r[2],(x,y)=>x!==y]);return o}
function ajuste(p){const Q0=z=>{const b=bajasDe(p,z),it=(b||[]).filter(x=>x.k>=.02),sm=f=>Math.min(.2,it.filter(f).reduce((t,x)=>t+x.k,0));return{rev:b!==null,it,at:sm(x=>!x.atras),de:sm(x=>x.atras)}};const PA=Q0('A'),PB=Q0('B');return{PA,PB,fA:(1-PA.at)*(1+PB.de),fB:(1-PB.at)*(1+PA.de)}}
const xCuotas=id=>(S.config.xperto||{})[id]||{};
/* veredicto de precio para una cuota escrita */
const precio=(q,c)=>{const v=q*c-1;return v>.1?['bad',`⚠ +${dec(v*100)}%: demasiado bueno, revisa bajas`]:v>.02?['ok',`👍 Buen precio, +${dec(v*100)}%`]:v<-.02?['bad',`👎 Mal precio, ${dec(v*100)}%`]:['','🤷 Precio justo']};
/* qué dicen los tiros sobre los goles */
function tSenal(p,R){if(!R.o||!R.t)return h('section',{class:'calc'},h('h3',{},'¿Muchos o pocos goles?'),h('p',{class:'soft'},'Esta liga no trae tiros, así que aquí no hay señal.'));
 const L=ligas()[p._k].p.filter(x=>x.f<(txt(p.fecha)||'9999').slice(0,10)&&x.H.o!=null&&x.A.o!=null),sG=L.reduce((t,x)=>t+x.H.g+x.A.g,0),sO=L.reduce((t,x)=>t+x.H.o+x.A.o,0),cl=sG/sO,T=n=>{let g=0,o=0,c=0,r=0,k=0;for(const x of L){const[Y,Z]=can(x.h)===can(n)?[x.H,x.A]:can(x.a)===can(n)?[x.A,x.H]:[];if(!Y)continue;k++;g+=Y.g;o+=Y.o;c+=Z.g;r+=Z.o}return{k,o:o/k,r:r/k,cv:o?g/o:0,cc:r?c/r:0}};
 const A=T(p.a),B=T(p.b),es=R.o.a+R.o.b,dif=es/R.o.l-1,[tt,cc,ex]=dif>.08?['Señal de más goles','ok','Se esperan más tiros al arco que en un partido normal de esta liga. Apoya “más de 2,5” y “ambos anotan: sí”.']:dif<-.08?['Señal de pocos goles','mid','Se esperan menos tiros al arco que en un partido normal de esta liga. Apoya “menos de 2,5” y “menos de 3,5”.']:['Sin señal clara','','Se esperan tiros al arco parecidos a los de un partido normal de esta liga. Los tiros no inclinan la balanza.'];
 const ra=(n,x)=>x.cv>cl*1.2?`${n} convierte más de lo normal: un gol cada ${dec(1/x.cv)} tiros al arco, contra ${dec(1/cl)} de la liga. Puede ser gran puntería o buena racha, y las rachas suelen enfriarse.`:x.cv&&x.cv<cl*.8?`${n} llega, pero convierte poco: un gol cada ${dec(1/x.cv)} tiros al arco, contra ${dec(1/cl)} de la liga. Puede mejorar si sigue llegando igual.`:null;
 return h('section',{class:'calc'},h('h3',{},'¿Muchos o pocos goles?'),h('p',{},h('b',{class:'big2 '+(cc==='mid'?'tc mid':cc)},tt)),h('p',{},ex),
  h('div',{class:'tend'},tabla(['Tiros al arco por partido',p.a,p.b],[['A favor',dec(A.o),dec(B.o)],['En contra',dec(A.r),dec(B.r)],['Convierte',pc(A.cv),pc(B.cv)],['Le convierten',pc(A.cc),pc(B.cc)]])),
  [ra(p.a,A),ra(p.b,B)].filter(Boolean).map(x=>h('p',{},x)),h('p',{class:'soft'},`Esperados en este partido: ${dec(es)}. Normal en la liga: ${dec(R.o.l)}. Los tiros ya están dentro del cálculo de goles, así que no sumes esta señal como si fuera extra.`))}
/* n: equipos, ch: cupos a Champions, d: descensos directos, r: repechaje */
const FMT={E0:{n:20,ch:4,d:3},SP1:{n:20,ch:4,d:3},I1:{n:20,ch:4,d:3},D1:{n:18,ch:4,d:2,r:1},F1:{n:18,ch:3,d:2,r:1},P1:{n:18,d:2,r:1},N1:{n:18,d:2,r:1},T1:{n:18,d:3},'brazil-serie-a':{n:20,d:4},'chile-1':{n:16,d:2}};
const dias=n=>n===1?'1 día':n+' días';
/* descanso y próximos partidos de un equipo, sumando liga y copas */
function agenda(p,t){const f=(txt(p.fecha)||'9999').slice(0,10),dd=(a,b)=>Math.round((new Date(b)-new Date(a))/864e5),es=(a,b)=>can(a)===can(t)||can(b)===can(t),riv=(a,b)=>can(a)===can(t)?b:a,l=[];
 for(const z of ligas()[p._k].p)if(es(z.h,z.a))l.push({f:z.f,r:riv(z.h,z.a),c:''});for(const z of Object.values(todos()))if(z.juego==='futbol'&&z.fecha&&es(z.a,z.b))l.push({f:z.fecha.slice(0,10),r:riv(z.a,z.b),c:''});for(const[g,c,h,a]of S.copas?.p||[])if(es(h,a))l.push({f:g,r:riv(h,a),c});
 const v=new Map();for(const x of l)if(x.f!==f&&!v.has(x.f))v.set(x.f,x);const o=[...v.values()].sort((x,y)=>x.f.localeCompare(y.f)),ant=o.filter(x=>x.f<f).pop(),sig=o.find(x=>x.f>f);
 const des=ant?dd(ant.f,f):null,pr=sig?dd(f,sig.f):null;return{ant,sig,des,pr,rota:pr!=null&&pr<=4?pr:null,n14:o.filter(x=>x.f<f&&dd(x.f,f)<=14).length,cop:o.filter(x=>x.c&&Math.abs(dd(x.f,f))<=7)}}
function tDesc(p){const A=agenda(p,p.a),B=agenda(p,p.b),fe=x=>x.split('-').reverse().slice(0,2).join('-'),q=x=>x?`${x.c||'Liga'}, contra ${x.r}, el ${fe(x.f)}`:'Sin datos',d=A.des!=null&&B.des!=null?A.des-B.des:0;
 const tx=A.des==null||B.des==null?'Me falta el último partido de alguno de los dos.':Math.min(A.des,B.des)>=5&&Math.abs(d)<4?'Los dos llegan descansados.':Math.abs(d)>=2?`${d>0?p.a:p.b} llega con ${dias(Math.abs(d))} más de descanso.`:Math.max(A.des,B.des)<=4?'Los dos llegan con poco descanso.':'Llegan con un descanso parecido.';
 const cp=[[p.a,A],[p.b,B]].filter(([,z])=>z.cop.length);
 return h('section',{class:'calc'},h('h3',{},'Descanso y otros torneos'),h('p',{},tx),h('div',{class:'tend'},tabla(['',p.a,p.b],[['Descanso',...[A,B].map(z=>z.des==null?'Sin datos':h('span',{class:z.des<=3?'bad':''},dias(z.des)))],['Último partido',q(A.ant),q(B.ant)],['Partidos en 14 días',A.n14,B.n14],['Próximo partido',...[A,B].map(z=>z.sig?`${q(z.sig)}, ${dias(z.pr)} después`:'Sin datos')]])),
  S.copas?.p?cp.length?cp.map(([n,z])=>h('p',{},h('b',{},n+': '),`esta semana también juega ${z.cop.map(x=>`${x.c} contra ${x.r} el ${fe(x.f)}`).join(' y ')}.`)):h('p',{class:'soft'},'No encontré partidos de copa de ninguno de los dos en la misma semana.'):h('p',{class:'soft'},'Todavía no tengo los partidos de copa. Aquí cuento solo la liga.'),h('p',{class:'soft'},'Las copas que reviso: Champions, Europa, Conference, Libertadores, Sudamericana y las copas de Inglaterra, España, Italia, Alemania, Francia y Chile.'))}
function motiva(p){const k=p._k,f=(txt(p.fecha)||'9999').slice(0,10),T=tablaL(k,f),F=FMT[k],ok=F&&T.length===F.n,tot=ok?2*(F.n-1):null,o={T,ok,tot};
 for(const[s,t]of[['A',p.a],['B',p.b]]){const x=T.find(z=>can(z.t)===can(t));if(!x){o[s]=null;continue}const q=tot?tot-x.n:null,r={x,q,fecha:x.n+1,why:[],lv:'Normal'};o[s]=r;
  if(ok&&q>=0){const mg=q<=3?3:q<=10?6:8,mx=z=>z.pts+3*(tot-z.n),L=T[0],S=T[1],lin=F.n-F.d-(F.r||0),baja=T[lin],salv=T[lin-1],lucha=[];
   if(x===L&&x.pts>Math.max(...T.slice(1).map(mx))){r.lv='Baja';r.why.push('Ya es campeón, puede relajarse o poner suplentes.')}
   else if(T.filter(z=>z!==x&&z.pts>mx(x)).length>=F.n-F.d){r.lv='Baja';r.why.push('Ya descendió.')}
   else{if(x===L)lucha.push(`Va primero, con ${x.pts-S.pts} punto${x.pts-S.pts===1?'':'s'} de ventaja.`);else if(L.pts-x.pts<=mg&&L.pts-x.pts<=3*q)lucha.push(`Pelea el título: está a ${L.pts-x.pts} del primero.`);
    if(F.ch&&!lucha.length){const c=T[F.ch-1],d=T[F.ch];if(x.pos<=F.ch&&x.pts-d.pts<=mg)lucha.push(`Está en puestos de Champions, con ${x.pts-d.pts} de ventaja.`);else if(x.pos>F.ch&&c.pts-x.pts<=(q>10?5:mg))lucha.push(`Pelea por entrar a la Champions: está a ${c.pts-x.pts}.`)}
    if(x.pos>lin)lucha.push(x.pos>F.n-F.d?`Está en zona de descenso, a ${salv.pts-x.pts} de salvarse.`:`Está en puesto de repechaje por no descender, a ${salv.pts-x.pts} de salvarse.`);else if(x.pts-baja.pts<=(q>10?5:mg))lucha.push(`Está cerca del descenso: lo separan ${x.pts-baja.pts}.`);
    if(lucha.length){r.lv=q<=10?'Muy alta':'Alta';r.why.push(...lucha);if(q>10)r.why.push('Todavía queda mucho torneo, así que no es a vida o muerte.')}else if(q<=8){r.lv='Baja';r.why.push('No pelea nada importante a esta altura. Puede jugar relajado o probar suplentes.')}else r.why.push('Está en mitad de tabla y queda torneo por delante.')}}
  else r.why.push('En esta liga el formato o la cantidad de equipos no me permite calcular qué se juega.');
  const c=agenda(p,t);Object.assign(r,c);if(c.des!=null&&c.des<=3)r.why.push(`Jugó hace ${dias(c.des)}${c.ant.c?` por ${c.ant.c}`:''}: puede llegar cansado.`);if(c.rota)r.why.push(`Vuelve a jugar en ${dias(c.rota)}${c.sig.c?` por ${c.sig.c}`:''}: puede guardar titulares.`)}
 return o}
function tForma(p,R){const m=motiva(p),f=(txt(p.fecha)||'9999').slice(0,10),yr=p._k==='chile-1'?(m.A||m.B)&&ligas()[p._k].p.filter(z=>z.f<f).pop().f.slice(0,4):'',L=ligas()[p._k].p.filter(x=>x.f<f&&x.f.startsWith(yr||'')),sg=L.reduce((t,x)=>t+x.H.g+x.A.g,0),LO=L.filter(x=>x.H.o!=null&&x.A.o!=null),so=LO.reduce((t,x)=>t+x.H.o+x.A.o,0),cv=so&&LO.length>L.length/2?sg/L.length/(so/LO.length):0;
 const de=(n,l)=>l.filter(x=>can(x.h)===can(n)||can(x.a)===can(n)).map(x=>can(x.h)===can(n)?{c:1,y:x.H,z:x.A}:{c:0,y:x.A,z:x.H}),sum=(l,g)=>l.reduce((t,x)=>t+g(x),0),pt=l=>sum(l,x=>x.y.g>x.z.g?3:x.y.g===x.z.g?1:0),fz=n=>{const l=de(n,L);if(!l.length)return-9;const g=sum(l,x=>x.y.g-x.z.g)/l.length;return cv?(g+cv*sum(l,x=>(x.y.o||0)-(x.z.o||0))/l.length)/2:g};
 const rk=m.T.map(z=>[can(z.t),fz(z.t)]).sort((a,b)=>b[1]-a[1]).map(z=>z[0]),D=[p.a,p.b].map((n,i)=>{const l=de(n,L),u=l.slice(-5),c=l.filter(x=>x.c===(i?0:1)),e=l.length?pt(l)/l.length:0,r=u.length?pt(u)/u.length:0;return{l,u,c,e,r,rk:rk.indexOf(can(n))+1}});
 if(D.some(d=>d.l.length<3)||!m.A||!m.B)return null;
 const ten=d=>d.r-d.e>.4?h('span',{class:'ok'},'▲ Va subiendo'):d.r-d.e<-.4?h('span',{class:'bad'},'▼ Va bajando'):'Parejo',let5=d=>h('span',{},d.u.map(x=>{const g=x.y.g>x.z.g?'G':x.y.g===x.z.g?'E':'P';return h('span',{class:'f '+(g==='G'?'ok':g==='P'?'bad':''),title:x.y.g+'-'+x.z.g},g)}));
 const dif=D[1].rk-D[0].rk,txd=Math.abs(dif)<=3?'Están parejos en nivel.':`${dif>0?p.a:p.b} muestra ${Math.abs(dif)>=9?'bastante más':'más'} nivel esta temporada.`,col={'Muy alta':'ok',Alta:'ok',Normal:'',Baja:'bad'};
 return h('section',{class:'calc'},h('h3',{},'Forma y nivel'),h('p',{},txd),h('div',{class:'tend'},tabla(['',p.a,p.b],[['Últimos 5',...D.map(let5)],['Puntos en los últimos 5',...D.map(d=>`${pt(d.u)} de ${d.u.length*3}`)],['Goles en los últimos 5',...D.map(d=>`${sum(d.u,x=>x.y.g)} a favor, ${sum(d.u,x=>x.z.g)} en contra`)],['Momento',...D.map(ten)],['Puntos por partido',...D.map(d=>dec(d.e,2))],['Puntos donde juega hoy',...D.map((d,i)=>`${d.c.length?dec(pt(d.c)/d.c.length,2):'–'} ${i?'de visita':'en casa'}`)],['Puesto en la tabla',...[m.A,m.B].map(z=>z.x.pos+'°')],['Puesto por nivel',...D.map(d=>`${d.rk}° de ${rk.length}`)]])),h('p',{class:'soft'},`El puesto por nivel ordena a los equipos por ${cv?'goles y tiros al arco':'diferencia de gol'}. Si es mejor que su puesto en la tabla, puede que merezca más puntos.`),
  h('h3',{},'Qué se juegan'),h('p',{class:'soft'},m.ok?`Fecha ${m.A.fecha===m.B.fecha?m.A.fecha:m.A.fecha+' y '+m.B.fecha} de ${m.tot}.`:`Partido número ${m.A.fecha} del torneo.`),h('div',{class:'two'},[[p.a,m.A],[p.b,m.B]].map(([n,z])=>h('div',{class:'mot'},h('b',{},n),m.ok?h('p',{},'Motivación: ',h('b',{class:col[z.lv]},z.lv.toLowerCase())):null,h('p',{class:'soft'},`${z.x.pos}° con ${z.x.pts} puntos.`),z.why.map(w=>h('p',{},w))))),h('p',{class:'soft'},'La motivación no cambia los porcentajes, solo pesa en el análisis.'))}
/* señales del análisis: a y b dicen si empujan los goles de cada equipo hacia arriba o abajo. No tocan los porcentajes */
function senales(p,PA,PB,mo){const o=[],y=l=>l.length<2?l.join(''):l.slice(0,-1).join(', ')+' y '+l[l.length-1],add=(s,x,z,t)=>o.push(s==='A'?{a:x,b:z,t}:{a:z,b:x,t});
 for(const[s,n,Q,m]of[['A',p.a,PA,mo.A],['B',p.b,PB,mo.B]]){const at=Q.it.filter(x=>!x.atras),de=Q.it.filter(x=>x.atras),nom=x=>x.n+(x.gol?' (su goleador)':x.rol==='Figura'?' (figura)':'')+(x.sr?', sin recambio claro':'');
  if(at.length)add(s,Q.at>=.09?-2:-1,0,`A ${n} le falta${at.length>1?'n':''} arriba ${y(at.map(nom))}.`);if(de.length)add(s,0,Q.de>=.07?2:1,`A ${n} le falta${de.length>1?'n':''} atrás ${y(de.map(nom))}.`);
  if(m&&mo.ok){if(m.lv==='Baja')add(s,-1,1,`${n} tiene poca motivación. ${m.why[0]}`);if(m.lv==='Muy alta')add(s,1,0,`${n} se juega mucho. ${m.why[0]}`)}
  if(m&&m.des!=null&&m.des<=3)add(s,-1,0,`${n} jugó hace ${dias(m.des)}${m.ant.c?` por ${m.ant.c}`:''} y puede llegar cansado.`);if(m&&m.sig&&m.sig.c&&m.rota)add(s,-1,0,`${n} juega ${m.sig.c} en ${dias(m.rota)} y puede guardar titulares.`);
  const l=ult(p['sea'+s]||p['ult'+s]),u=l.slice(0,5);if(l.length>=8){const d=pts(u)/u.length-pts(l)/l.length;if(d>.4)add(s,1,0,`${n} viene en alza: ${pts(u)} de ${u.length*3} puntos en los últimos ${u.length}.`);if(d<-.4)add(s,-1,1,`${n} viene a la baja: ${pts(u)} de ${u.length*3} puntos en los últimos ${u.length}.`)}}
 return o}
const empuja=(k,z)=>k==='1'?z.a-z.b:k==='2'?z.b-z.a:k==='X'?0:/^o|^si$/.test(k)?z.a+z.b:/^u|^no$/.test(k)?-(z.a+z.b):(k[0]==='h'?z.a:z.b)*(k.endsWith('u')?-1:1);
/* ---- cancha: alineación probable ---- */
let jsel={};
function tCancha(p){if(p.juego!=='futbol')return null;const f=(txt(p.fecha)||'').slice(0,10),c=(S.cancha||[]).find(z=>can(z.h)===can(p.a)&&can(z.a)===can(p.b)&&Math.abs(new Date(z.f)-new Date(f))<3*864e5);
 if(!c)return h('section',{class:'calc'},h('h3',{},'Alineación probable'),h('p',{class:'soft'},p._k==='E0'?'Aparece cuando faltan menos de nueve días para el partido.':'Solo la tengo para la Premier. Las otras ligas no publican estos datos en una fuente gratis.'));
 const ap=x=>nk(x).split(/[\s.]+/).pop(),lados=[['A',p.a,c.H,p.b],['B',p.b,c.A,p.a]].map(([s,n,z,riv])=>{const fu=(bajasDe(p,s)||[]).filter(x=>!x.fuera&&x.est!=='Duda'),no=(bajCfg(p).no||[]).filter(x=>x[0]===s).map(x=>nk(x.slice(1)));
   const falta=x=>!no.includes(nk(x.n))&&(['i','s','n'].includes(x.est)||x.prob===0||fu.some(y=>nk(y.n)===nk(x.n)||(y.src!=='auto'&&ap(y.n).length>2&&ap(y.n)===ap(x.n)))),ok=z.jug.filter(x=>!falta(x)),cup=[1,...z.forma],once=[1,2,3,4].flatMap(k=>ok.filter(x=>x.p===k).slice(0,cup[k-1]));
   for(const x of ok)if(once.length<11&&x.p>1&&!once.includes(x))once.push(x);
   const fil=k=>once.filter(x=>x.p===k),md=fil(3).slice().sort((a,b)=>a.of-b.of),filas=[fil(1),fil(2),...(md.length>4?[md.slice(0,2),md.slice(2)]:[md]),fil(4)].filter(x=>x.length);
   return{s,n,riv,once,filas,banca:ok.filter(x=>!once.includes(x)).slice(0,7),forma:[2,3,4].map(k=>fil(k).length).join('-')}});
 const vsT=x=>x.vs.reduce((t,z)=>({n:t.n+1,m:t.m+z[2],g:t.g+z[3],a:t.a+z[4],gc:t.gc+z[5],at:t.at+z[6]}),{n:0,m:0,g:0,a:0,gc:0,at:0}),pl=(n,a,b)=>`${n} ${n===1?a:b}`;
 const det=h('div',{class:'jdet',role:'status'}),bts=[];
 const muestra=(L,x)=>{jsel[p._id]=L.s+x.n;bts.forEach(b=>b.el.setAttribute('aria-pressed',String(b.k===jsel[p._id])));const v=vsT(x);
  det.replaceChildren(...[h('h4',{},`${x.n}, ${POS[x.p-1].toLowerCase()} de ${L.n}`),
   h('p',{},h('b',{},'Esta temporada: '),x.p===1?`${pl(x.pj,'partido','partidos')}, ${pl(x.gc,'gol recibido','goles recibidos')}, ${pl(x.at,'atajada','atajadas')} y ${x.vi} con el arco en cero.`:`${pl(x.pj,'partido','partidos')}, ${pl(x.g,'gol','goles')} y ${pl(x.a,'asistencia','asistencias')}${x.p===2?`, ${x.vi} con el arco en cero`:''}. Fue titular en ${x.t5} de los últimos ${x.u5} del equipo.`),
   x.est==='d'?h('p',{class:'mid'},`Está en duda${x.prob!=null?`: ${x.prob}% de jugar`:''}.`):null,
   h('p',{},h('b',{},`Contra ${L.riv}: `),v.n?(x.p===1?`${pl(v.n,'partido','partidos')}, ${pl(v.gc,'gol recibido','goles recibidos')} y ${pl(v.at,'atajada','atajadas')}.`:`${pl(v.n,'partido','partidos')}, ${pl(v.g,'gol','goles')} y ${pl(v.a,'asistencia','asistencias')} en ${v.m} minutos.`):'no hay partidos suyos en la Premier desde agosto de 2023.'),
   v.n?h('div',{class:'tend'},tabla(['Fecha','Resultado','Minutos',...(x.p===1?['Recibió','Atajó']:['Goles','Asist.'])],x.vs.map(z=>[h('span',{},z[0].split('-').reverse().join('-'),z[7]?h('div',{class:'soft'},'con '+z[7]):null),`${z[8]} ${z[1]==='L'?'local':'visita'}`,z[2],...(x.p===1?[z[5],z[6]]:[z[3],z[4]])]))):null].filter(Boolean))};
 const ficha=(L,x)=>{const v=vsT(x),k=L.s+x.n,b=h('button',{type:'button',class:'jug','aria-pressed':String(jsel[p._id]===k),onclick:()=>{muestra(L,x);det.scrollIntoView({block:'nearest'})}},h('span',{class:'jc'+(x.est==='d'?' dud':''),'aria-hidden':'true'},x.num||x.n.replace(/[^\p{L} .-]/gu,'').split(/[ .-]+/).filter(Boolean).map(w=>w[0]).slice(0,2).join('').toUpperCase()),h('span',{class:'jn'},x.n),h('span',{class:'jv'+(x.p>1&&v.g?' go':'')},!v.n?'–':x.p===1?`${v.gc} rec. en ${v.n}`:`${v.g} G · ${v.a} A`));bts.push({k,el:b});return b};
 const mitad=L=>h('div',{},h('div',{class:'eq mitt'},esc(L.n),h('b',{},L.n),h('span',{class:'soft'},L.forma)),h('div',{class:'pasto'},L.filas.slice().reverse().map(r=>h('div',{class:'linea'},r.map(x=>ficha(L,x))))),L.banca.length?h('details',{},h('summary',{},'Podrían entrar'),h('div',{class:'linea banca'},L.banca.map(x=>ficha(L,x)))):null);
 const ver=lados.flatMap(L=>L.once.filter(x=>x.p>1).map(x=>({L,x,v:vsT(x)}))).filter(z=>z.v.g+z.v.a>0).sort((a,b)=>b.v.g-a.v.g||b.v.a-a.v.a||a.v.n-b.v.n).slice(0,4);
 const pre=lados.flatMap(L=>[...L.once,...L.banca].map(x=>[L,x])).find(([L,x])=>L.s+x.n===jsel[p._id]);const out=h('section',{class:'calc'},h('h3',{},'Alineación probable'),h('p',{class:'soft'},'Debajo de cada nombre: goles y asistencias contra el rival de este partido. Toca a un jugador para ver el detalle.'),h('div',{class:'canchas'},lados.map(mitad)),det,
  ver.length?h('div',{},h('h4',{},'Los que más daño le han hecho al rival'),h('ul',{},ver.map(z=>h('li',{},h('b',{},z.x.n),` contra ${z.L.riv}: ${pl(z.v.g,'gol','goles')} y ${pl(z.v.a,'asistencia','asistencias')} en ${pl(z.v.n,'partido','partidos')}.`)))):null,
  h('p',{class:'soft'},'Es una estimación con los titulares de los últimos partidos, sin las bajas. La oficial sale cerca de una hora antes. Las posiciones son aproximadas: la fuente solo dice arquero, defensa, mediocampista o delantero. El historial es de la Premier desde 2023, hasta seis partidos, y no cambia los porcentajes.'));
 if(pre)muestra(...pre);return out}
/* ---- Elo de fútbol, segunda opinión ---- */
function eloFut(p){const k=p._k,f=(txt(p.fecha)||'9999').slice(0,10),b=S.eloF?.[k]?.e||{},L=ligas()[k].p.filter(x=>x.f<f);if(!Object.keys(b).length&&L.length<150)return null;const e={},u={};for(const n in b)e[can(n)]=b[n];const g=t=>e[t]??(e[t]=1500);
 for(const x of L){const h=can(x.h),a=can(x.a),d=x.H.g-x.A.g,E=1/(1+10**(-(g(h)+30-g(a))/400)),z=12*(d?Math.log(Math.abs(d)+1)+1:1)*((d>0?1:d?0:.5)-E);e[h]+=z;e[a]-=z;(u[h]||=[]).push(z);(u[a]||=[]).push(-z)}
 const A=can(p.a),B=can(p.b);if(!u[A]||!u[B])return null;const d=g(A)+30-g(B),E=1/(1+10**(-d/400)),pd=Math.min(.25*Math.exp(-((d/800)**2)),1.9*Math.min(E,1-E)),en=new Set(L.slice(-L.length).filter(x=>k!=='chile-1'||x.f.slice(0,4)===L[L.length-1].f.slice(0,4)).flatMap(x=>[can(x.h),can(x.a)])),or=[...en].sort((x,y)=>e[y]-e[x]),t5=t=>u[t].slice(-5).reduce((x,y)=>x+y,0);
 return{p:[E-pd/2,pd,1-E-pd/2],A:{e:g(A),r:or.indexOf(A)+1,t:t5(A)},B:{e:g(B),r:or.indexOf(B)+1,t:t5(B)},n:or.length}}
const eloDif=(E,r)=>(E.p[0]-E.p[2])-(r[1]-r[2]);
function tElo(p,R){const E=eloFut(p);if(!E)return null;const r=xpro(R,mercDe(p)),df=eloDif(E,r),mx=l=>l.indexOf(Math.max(...l)),n=[r[1],r.X,r[2]],ig=mx(E.p)===mx(n),q=[p.a,'el empate',p.b],s=x=>(x>=0?'+':'')+Math.round(x);
 return h('section',{class:'calc'},h('h3',{},'Elo: segunda opinión'),h('p',{},h('b',{class:Math.abs(df)>=.12||!ig?'tc mid':'ok'},!ig?'No coinciden. ':Math.abs(df)>=.12?'Coinciden a medias. ':'Coinciden. '),!ig?`El Elo pone primero a ${q[mx(E.p)]} y nuestro cálculo a ${q[mx(n)]}. Partido para ir con más cuidado.`:Math.abs(df)>=.12?`Los dos ponen primero a ${q[mx(n)]}, pero el Elo ve mejor a ${df>0?p.a:p.b}.`:`Los dos ven el partido parecido.`),
  h('div',{class:'tend'},tabla(['',p.a,'Empate',p.b],[['Según el Elo',...E.p.map(x=>pc(x))],['Nuestro cálculo',...n.map(x=>pc(x))],['Puntaje Elo',Math.round(E.A.e),'',Math.round(E.B.e)],['Puesto por Elo',`${E.A.r}° de ${E.n}`,'',`${E.B.r}° de ${E.n}`],['Últimos 5 partidos',s(E.A.t),'',s(E.B.t)]])),
  h('p',{class:'soft'},'El Elo es un puntaje que sube al ganar y baja al perder, más si el rival es fuerte. Viene de temporadas anteriores, así que recuerda más que la tabla. No mira goles esperados, bajas ni cuotas, y solo opina de quién gana. No cambia los porcentajes de arriba.'))}
function tVered(p,R){const{PA,PB}=ajuste(p),mk=mercDe(p),r=xpro(R,mk),r0=xpro(R,null),M=xmerc(r,p.a,p.b),L=ligas()[p._k].p.filter(x=>x.f<(txt(p.fecha)||'9999').slice(0,10));
 const cas=L.filter(x=>can(x.h)===can(p.a)),fue=L.filter(x=>can(x.a)===can(p.b)),id=p._id,cu={...xCuotas(id)};
 const ev=m=>{const f=l=>l.filter(x=>m[4](x.H.g,x.A.g)).length,g=m[0];const t=[];if(!g.startsWith('Goles de la visita')&&cas.length)t.push(`${p.a} en casa: ${f(cas)} de ${cas.length}`);if(!g.startsWith('Goles del local')&&fue.length)t.push(`${p.b} de visita: ${f(fue)} de ${fue.length}`);if(g.startsWith('Goles del local')&&fue.length)t.push(`contra ${p.b} de visita: ${f(fue)} de ${fue.length}`);if(g.startsWith('Goles de la visita')&&cas.length)t.push(`contra ${p.a} en casa: ${f(cas)} de ${cas.length}`);return t.join(' · ')};
 const util=M.filter(m=>m[0]!=='Doble oportunidad'),segura=util.filter(m=>m[3]<=.8).sort((x,y)=>y[3]-x[3])[0],mo=motiva(p),SE=senales(p,PA,PB,mo),EL=eloFut(p),_e=(()=>{if(!EL)return 0;const d=eloDif(EL,r);if(Math.abs(d)>=.12){const u=d>0;SE.push({a:u?1:-1,b:u?-1:1,t:`El Elo ve mejor a ${u?p.a:p.b}: le da ${pc(EL.p[u?0:2])} de ganar, contra ${pc(r[u?1:2])} de los números.`})}return 1})(),nota=m=>SE.reduce((t,z)=>t+empuja(m[1],z),0),val=m=>m[3]+.03*Math.max(-3,Math.min(3,nota(m))),reco=util.filter(m=>m[3]>=.5&&m[3]<=.8&&nota(m)>=0).sort((x,y)=>val(y)-val(x))[0],caja=h('div',{class:'vbox',role:'status'});
 const pinta=()=>{const E=util.filter(m=>cu[m[1]]>1).map(m=>({m,c:cu[m[1]],v:m[3]*cu[m[1]]-1})),bu=E.filter(x=>x.v>.02&&x.v<=.1).sort((x,y)=>val(y.m)-val(x.m)),ok=bu.find(x=>nota(x.m)>=0),no=ok?null:bu[0],raro=E.filter(x=>x.v>.1).sort((x,y)=>y.v-x.v)[0];
  caja.replaceChildren(h('div',{},h('span',{class:'soft'},'Más probable por estadística'),h('b',{class:'acc'},`${segura[2]} (${pc(segura[3])})`),h('span',{class:'soft'},`Solo conviene si Xperto paga más de ${dec(1/segura[3],2)}.`)),
   h('div',{},h('span',{class:'soft'},'La que conviene en Xperto'),ok?h('b',{class:'acc'},`${ok.m[2]} a ${dec(ok.c,2)}`):h('b',{},no?'Ninguna clara':E.length?(raro?'Ninguna clara':'Ninguna: mejor no apostar'):'Faltan las cuotas'),h('span',{class:'soft'},ok?`${pc(ok.m[3])} de probabilidad, ventaja de ${dec(ok.v*100)}%. El análisis no la contradice.`:no?`${no.m[2]} paga bien, pero el análisis juega en contra. Mira las razones abajo.`:E.length?(raro?`${raro.m[2]} parece pagar ${dec(raro.v*100)}% de más. Con tanta diferencia, lo normal es que al cálculo le falte algo.`:'Con las cuotas que escribiste, todas pagan menos de lo que deberían.'):'Escribe abajo las cuotas que ves en Xperto.')))};
 const fila=m=>{const out=h('span',{class:'xout'}),ver=()=>{const c=cu[m[1]];if(c>1){const[k,t]=precio(m[3],c);out.className='xout '+k;out.textContent=t}else{out.className='xout';out.textContent=''}};
  const inp=h('input',{type:'text',inputmode:'decimal',autocomplete:'off',placeholder:'Cuota',value:cu[m[1]]?String(cu[m[1]]).replace('.',','):'','aria-label':'Cuota de Xperto para '+m[2],oninput:e=>{const c=parseFloat(e.target.value.replace(',','.'));if(c>1)cu[m[1]]=c;else delete cu[m[1]];ver();pinta();marg()},onchange:()=>save('config','xperto',{...(S.config.xperto||{}),[id]:{...cu}})});ver();
  const e=ev(m);return h('div',{class:'xrow'},h('div',{class:'xn'},h('b',{},m[2]),e?h('span',{class:'soft'},e):null),h('b',{class:'tc '+(m[3]>=.7?'ok':m[3]>=.45?'mid':'bad')},pc(m[3])),h('span',{class:'xj'},h('span',{class:'soft'},'Justa '),dec(1/m[3],2)),inp,out)};
 const mgs=[],marg=()=>mgs.forEach(f=>f());
 const grupo=g=>{const l=M.filter(m=>m[0]===g),n=h('p',{class:'soft xm'});if(!g.startsWith('Goles')&&g!=='Doble oportunidad')mgs.push(()=>{const c=l.map(m=>cu[m[1]]);n.textContent=c.every(x=>x>1)?`En este mercado Xperto se queda con ${dec((1-1/c.reduce((t,x)=>t+1/x,0))*100)}% de lo apostado.`:''});return h('div',{class:'xg'},h('h4',{},g),l.map(fila),n)};
 const G1=[...new Set(util.map(m=>m[0]))];pinta();
 const y=l=>l.length<2?l.join(''):l.slice(0,-1).join(', ')+' y '+l[l.length-1],t=[],fav=r[1]>=r[2]?[p.a,1]:[p.b,2];
 t.push(`Mirando solo los partidos de la temporada, ${fav[0]} tiene ${pc(r0[fav[1]])} de ganar.`);if(mk)t.push(`Las casas de apuestas, en promedio, le dan ${pc(mk.p[fav[1]-1])}.`);
 t.push(`Juntando las dos cosas, ${fav[0]} queda en ${pc(r[fav[1]])}. Se esperan ${dec(r.la,1)} goles de ${p.a} y ${dec(r.lb,1)} de ${p.b}.`);
 const notas=[mk?'El cálculo pesa 60% las cuotas del mercado y 40% el modelo. Ese reparto lo elegí yo, no está probado.':'No hay cuotas del mercado para este partido, así que el cálculo usa solo el modelo. Es menos confiable.'];notas.push('Bajas, motivación, forma, cansancio y Elo no cambian ningún porcentaje. Solo pesan en qué recomienda el análisis. Los jugadores en duda no pesan.');for(const[n,Q]of[[p.a,PA],[p.b,PB]])if(!Q.rev)notas.push(`Las bajas de ${n} no están revisadas. Si falta el goleador, esto puede cambiar.`);
 setTimeout(marg);
 return h('section',{class:'vered'},h('h3',{},'🎯 Veredicto para Xperto'),caja,h('div',{class:'just'},h('h3',{},'Lo que dicen los números'),h('p',{},t.join(' '))),
  h('div',{class:'just'},h('h3',{},'Lo que dice el análisis'),(()=>{const fa=m=>SE.filter(z=>empuja(m[1],z)>0),co=m=>SE.filter(z=>empuja(m[1],z)<0),lis=(T,l,c)=>l.length?[h('b',{class:c},T),h('ul',{},l.map(z=>h('li',{},z.t)))]:[];
   if(!SE.length)return h('p',{},`No encontré nada fuera de los números que cambie la mirada: ni bajas importantes, ni diferencias de motivación o de forma. Me quedo con “${segura[2]}”.`);
   const pi=reco||segura,n=nota(pi),cf=n>=2?'alta':n>=0?'media':'baja';return h('div',{},h('p',{},'Me inclino por ',h('b',{class:'acc'},`${pi[2]} (${pc(pi[3])})`),`, con confianza ${cf}.`),lis('A favor',fa(pi),'ok'),lis('En contra',co(pi),'bad'),
    pi!==segura?h('p',{},`“${segura[2]}” es más probable por números, pero el análisis `+(nota(segura)<0?'le juega en contra: '+co(segura).map(z=>z.t).join(' '):'apoya más esta.')):null,
    (()=>{const w=SE.filter(z=>!fa(pi).includes(z)&&!co(pi).includes(z));return w.length?[h('b',{},'También ten presente'),h('ul',{},w.map(z=>h('li',{},z.t)))]:[]})())})()),
  h('h3',{},'Mercados'),h('p',{class:'soft'},'“Justa” es la cuota mínima para no perder a la larga. Escribe la de Xperto y te digo si conviene. Queda guardada en este navegador.'),h('div',{class:'xgs'},G1.map(grupo)),h('details',{},h('summary',{},'Doble oportunidad'),grupo('Doble oportunidad')),h('ul',{class:'soft'},notas.map(x=>h('li',{},x))))}
function tCalc(p){if(p.juego==='futbol')return null;let pr=null;
 if(p.juego==='futbol'&&p._k){const R=modelo(p._k,p.a,p.b,(txt(p.fecha)||'9999').slice(0,10));if(R)pr=[[p.a,R.p[0]],['Empate',R.p[1]],[p.b,R.p[2]]]}
 else if(num(p.pA)>0)pr=[[p.a,num(p.pA)/100],[p.b,num(p.pB)/100]];
 if(!pr)return null;
 return h('section',{class:'calc'},h('h3',{},'¿Y la cuota que ves ahora?'),h('p',{class:'soft'},'Escribe la cuota de tu casa de apuestas y te digo al tiro si está buena.'),
  pr.map(([n,q])=>{const out=h('span',{class:'soft'},'Justa: '+dec(1/q,2));const inp=h('input',{type:'text',inputmode:'decimal',placeholder:'Ej.: 2,10','aria-label':'Cuota para '+n,oninput:e=>{const c=parseFloat(e.target.value.replace(',','.'));if(!(c>1)){out.className='soft';out.textContent='Justa: '+dec(1/q,2);return}const v=q*c-1;
    out.className=v>.1?'bad':v>.02?'ok':v<-.02?'bad':'';out.textContent=v>.1?`⚠ +${dec(v*100)}%: demasiado bueno, revisa bajas`:v>.02?`👍 Buen precio, +${dec(v*100)}%`:v<-.02?`👎 Mal precio, ${dec(v*100)}%`:'🤷 Precio justo'}});
   return h('div',{class:'crow'},h('b',{},n),h('span',{class:'soft'},'Modelo '+pc(q)),inp,out)}))}
function tValor(p){if(p.juego==='futbol')return null;const V=valor(p);if(!V.length)return null;
 const fr=x=>x.v>0.03?['👍','Buen precio','ok','Te pagan más de lo que debería. A la larga, conviene.']:x.v<-0.03?['👎','Mal precio','bad','Te pagan menos de lo que debería. Aunque aciertes seguido, a la larga pierdes.']:['🤷','Precio justo','','No ganas ni pierdes mucho a la larga.'];
 return h('section',{},h('h3',{},'¿Está bueno el precio?'),h('p',{class:'soft'},'No dice quién gana. Dice si la casa te paga bien por apostar a eso.'),
  V.map(x=>{const f=fr(x);return h('div',{class:'vrow'},h('span',{class:'vic'},f[0]),h('div',{},h('b',{},`${x.n} · cuota ${dec(x.c,2)}`),h('div',{class:f[2]},f[1]),h('div',{class:'soft'},f[3]+` Si apuestas 1.000 pesos muchas veces, ${x.v>=0?'ganarías':'perderías'} unos ${clp(Math.abs(x.v*1000)).replace('$','')} pesos por apuesta en promedio.`)))}),
  p.pf?h('p',{class:'soft'},'Según: '+p.pf):null)}
const POS=['Arquero','Defensa','Mediocampista','Delantero'],EST=['Lesionado','Suspendido','Duda'],ROL=['Figura','Titular','Rotación','Pocos minutos'];
const deEq=(o,n)=>{for(const[k,v]of Object.entries(o||{}))if(can(k)===can(n))return v;return null};
const bajCfg=p=>{const c=(S.config.bajas||{})[p._id]||{};return{A:c.A||[],B:c.B||[],no:c.no||[]}};
const bajSave=async(p,c)=>{await save('config','bajas',{...(S.config.bajas||{}),[p._id]:c});render()};
/* todas las bajas de un equipo: automáticas, agregadas a mano y las escritas en el partido. null = nadie las ha revisado */
function bajasDe(p,s){const n=p[s.toLowerCase()],c=bajCfg(p),o=[],f=(txt(p.fecha)||'').slice(0,10),lim=dia(new Date(Date.now()+10*864e5));let rev=false;
 const ap=x=>nk(x.n).split(/[\s.]+/).pop(),mete=x=>{if(!o.some(y=>nk(y.n)===nk(x.n)||(y.src!==x.src&&ap(x).length>2&&ap(y)===ap(x))))o.push(x)};
 for(const x of c[s])mete({...x,src:'mano'});if(c[s].length)rev=true;
 const au=p.juego==='futbol'&&f>=dia()&&f<=lim?deEq(S.bajas?.equipos,n):null;if(au){rev=true;for(const x of au)mete({...x,sr:!x.rec&&x.pos!=='Arquero'&&(x.rol==='Figura'||x.rol==='Titular'),src:'auto'})}
 const t=txt(p['bajas'+s]).trim();if(t){rev=true;if(!/^(ninguna|sin bajas)/i.test(t))for(const y of t.split(/[\n,;]/).map(z=>z.trim()).filter(Boolean)){const l=y.toLowerCase();mete({n:y.replace(/\(.*?\)|[-–:].*$/,'').replace(/\b(suspendido|lesionado|en duda|duda)\b/gi,'').trim()||y,est:/suspend|sancion|roja/.test(l)?'Suspendido':/duda|doubt|\?/.test(l)?'Duda':'Lesionado',pos:/arquero|portero/.test(l)?'Arquero':/defensa|central|lateral/.test(l)?'Defensa':/volante|medio/.test(l)?'Mediocampista':/delantero|goleador/.test(l)?'Delantero':'',rol:/goleador|figura|estrella|capit/.test(l)?'Figura':/suplente|banca/.test(l)?'Pocos minutos':/titular/.test(l)?'Titular':'',sr:/sin (recambio|reemplazo)/.test(l),src:'texto'})}}
 for(const x of o){x.fuera=c.no.includes(s+x.n);x.atras=x.pos==='Arquero'||x.pos==='Defensa';let k=({Figura:x.atras?.07:.09,Titular:x.pos==='Arquero'?.06:.05,'Rotación':.02,'Pocos minutos':.01})[x.rol]||.03;if(x.sr)k*=1.5;x.k=x.est==='Duda'||x.fuera?0:k}
 return rev?o.sort((x,y)=>x.fuera-y.fuera||y.k-x.k||ROL.indexOf(x.rol)-ROL.indexOf(y.rol)):null}
function tBajas(p){const L={A:bajasDe(p,'A'),B:bajasDe(p,'B')},fut=p.juego==='futbol',n=[...(L.A||[]),...(L.B||[])].filter(x=>!x.fuera).length,ay=dia(new Date(Date.now()-2*864e5));
 const cls={Lesionado:['✚','bad'],Suspendido:['▮','bad'],Duda:['?','mid'],'No puede jugar':['✕','bad']};
 const fila=(x,s)=>{const[ic,c]=cls[x.est]||cls.Lesionado,dt=[x.g?x.g+(x.g===1?' gol':' goles'):'',x.a?x.a+(x.a===1?' asistencia':' asistencias'):'',x.min!=null?`jugó ${x.min}% de los minutos`:''].filter(Boolean).join(', ');
  const cfg=bajCfg(p),quita=()=>x.src==='mano'?bajSave(p,{...cfg,[s]:cfg[s].filter(z=>z.n!==x.n)}):bajSave(p,{...cfg,no:x.fuera?cfg.no.filter(z=>z!==s+x.n):[...cfg.no,s+x.n]});
  return h('div',{class:'bj'+(x.fuera?' off':'')},h('span',{class:'bi '+c,'aria-hidden':'true'},ic),h('div',{class:'bjt'},h('div',{},h('b',{},x.n),x.rol==='Figura'?h('span',{class:'tag fig'},x.gol?'★ Goleador':'★ Figura'):null,x.f&&x.f>=ay?h('span',{class:'tag'},'Nuevo'):null,x.src==='mano'?h('span',{class:'tag'},'Agregado por ti'):null),
   h('div',{class:c},x.fuera?'No lo cuento':x.est+(x.est==='Duda'&&x.prob!=null?`, ${x.prob}% de jugar`:'')),h('div',{class:'soft'},[x.pos,x.rol!=='Figura'?x.rol:''].filter(Boolean).join(' · ')),dt?h('div',{class:'soft'},dt):null,x.info?h('div',{class:'soft'},x.info):null,
   x.rec?h('div',{class:'soft'},'Posible recambio: '+x.rec):x.sr?h('div',{class:'mid'},'Sin recambio claro'):null),
   h('button',{type:'button',class:'bx','aria-label':(x.fuera?'Volver a contar a ':'Quitar a ')+x.n,title:x.fuera?'Volver a contarlo':'Quitar',onclick:quita},x.fuera?'↩':'×'))};
 const form=s=>{const eq=p[s.toLowerCase()],pl=deEq(S.bajas?.plantel,eq)||[],lid='pl-'+s;const op=(l,v)=>l.map(x=>h('option',{value:x[0]},x[1]));
  const nom=h('input',{type:'text',list:pl.length?lid:null,placeholder:'Nombre',autocomplete:'off',required:true,id:'bn-'+s,oninput:()=>{const m=pl.find(z=>nk(z[0])===nk(nom.value.trim()));if(m){pos.value=m[1];rol.value=m[2];av.textContent='Lo encontré en el plantel. Completé la posición y la importancia.'}else av.textContent=''}});
  const pos=h('select',{id:'bp-'+s},op([['','No sé'],...POS.map(x=>[x,x])])),est=h('select',{id:'be-'+s},op(EST.map(x=>[x,x]))),rol=h('select',{id:'br-'+s},op([['','No sé'],...ROL.map(x=>[x,x])])),av=h('p',{class:'soft',role:'status'});
  const f=h('form',{class:'bform',hidden:'',onsubmit:e=>{e.preventDefault();const v=nom.value.trim();if(!v)return;const c=bajCfg(p);bajSave(p,{...c,no:c.no.filter(z=>z!==s+v),[s]:[...c[s].filter(z=>nk(z.n)!==nk(v)),{n:v,pos:pos.value,est:est.value,rol:rol.value}]})}},
   h('label',{},'Jugador',nom),pl.length?h('datalist',{id:lid},pl.map(z=>h('option',{value:z[0]}))):null,h('label',{},'Posición',pos),h('label',{},'Estado',est),h('label',{},'Importancia',rol),av,h('button',{class:'main'},'Agregar'));
  return[h('button',{type:'button',class:'bmas',onclick:e=>{f.hidden=!f.hidden;e.currentTarget.setAttribute('aria-expanded',String(!f.hidden));if(!f.hidden)nom.focus()},'aria-expanded':'false'},'+ Agregar jugador'),f]};
 const col=s=>{const l=L[s],eq=p[s.toLowerCase()],vu=fut&&deEq(S.bajas?.vueltas,eq)||[];const vis=(l||[]).filter(x=>x.k>=.02||x.src!=='auto'||x.fuera||(x.est==='Duda'&&x.rol!=='Pocos minutos')),res=(l||[]).filter(x=>!vis.includes(x));
  return h('div',{class:'bcol'},h('div',{class:'eq'},esc(eq),h('b',{},eq)),l===null?h('p',{class:'soft'},fut?'Esta liga no publica bajas en una fuente gratis. Mira los titulares de abajo y agrégalas con el botón.':'Sin revisar'):!l.length?h('p',{class:'soft'},'Sin bajas informadas'):vis.map(x=>fila(x,s)),
   res.length?h('details',{},h('summary',{},`${res.length} más con pocos minutos`),res.map(x=>fila(x,s))):null,vu.length?h('p',{class:'ok'},'Volvieron: '+vu.map(x=>x[0]).join(', ')):null,fut&&p._id?form(s):null)};
 const act=S.bajas?.act&&(deEq(S.bajas.equipos,p.a)||deEq(S.bajas.equipos,p.b))?new Date(S.bajas.act).toLocaleString('es-CL',{day:'numeric',month:'long',hour:'2-digit',minute:'2-digit',hour12:false}):'';
 return h('section',{class:'bajas'},h('div',{class:'bh'},h('span',{class:'bi bad','aria-hidden':'true'},'✚'),h('h3',{},'Bajas y dudas'),h('span',{class:'cnt'},n)),h('div',{class:'two'},col('A'),col('B')),act?h('p',{class:'soft'},'Revisado automáticamente el '+act+'.'):null)}
function tComun(p){const c=comunes(p);if(!c.length)return null;c.sort((x,y)=>y.A[0].f.localeCompare(x.A[0].f));
 const cel=(l,k)=>h('div',{class:'cel'},l.map(i=>h('div',{},res(i),' ',plantel(p,k,i.f))));
 return h('section',{},h('h3',{},'Rivales en común'),leyenda(),tabla(['Rival',p.a,p.b],c.map(x=>[h('span',{},esc(x.n),x.n),cel(x.A,'A'),cel(x.B,'B')])))}
function tHist(p){const l=h2h(p.h2h);return h('section',{},h('h3',{},'Historial entre ellos'),l.length?tabla(['Resultado',p.a,p.b],l.map(x=>[`${p.a} ${x.a}-${x.b} ${p.b}`,x.f?plantel(p,'A',x.f):'',x.f?plantel(p,'B',x.f):x.t||''])):h('p',{},'Sin datos'))}
function tUlt(p){const S=['A','B'].map(k=>{const u=ult(p['ult'+k]);return u.length?tabla(['Fecha','Rival','Resultado','Puesto del rival'],u.map(x=>[x.f.split('-').reverse().join('-'),h('span',{},esc(x.r),x.r),res(x),x.pos?x.pos+'°':''])):h('p',{},'Sin datos')});
 const box=h('div',{},S[0]),bt=['A','B'].map((k,i)=>h('button',{type:'button',class:'pes'+(i?'':' on'),onclick:()=>{box.replaceChildren(S[i]);bt.forEach((b,j)=>b.classList.toggle('on',i===j))}},p[k.toLowerCase()]));
 return h('section',{},h('h3',{},'Últimos partidos'),h('div',{class:'pests'},bt),box)}
function vPartido(id){const base=todos()[id],p=base&&{...enrich(base),_id:id};if(!base||!J[p.juego])return[h('p',{},modo==='cargando'?'Cargando…':'Este partido ya no existe.'),link('Volver a partidos','#partidos')];
 const{E,C}=analisis(p),r=(t,x,y)=>h('div',{class:'cmp'},h('div',{},x),h('div',{},t),h('div',{},y)),d=v=>txt(v).trim()||'Sin datos';
 const TB=[['res','Resumen'],['g','Goles'],['t','Tiros'],['an','Análisis']].filter(x=>p.juego==='futbol'||x[0]==='res'||x[0]==='an');const cab=[link('Volver a partidos','#partidos','volver'),h('div',{class:'board'},h('div',{class:'vs'},h('h2',{},esc(p.a),p.a),h('span',{class:'soft'},'vs'),h('h2',{},esc(p.b),p.b)),h('p',{class:'soft'},[p.torneo,p.formato,fecha(p.fecha)].filter(Boolean).join(', ')),r('Últimos cinco',chips(fdat(p)('A')),chips(fdat(p)('B'))),r('Puesto',p.posA||'Sin datos',p.posB||'Sin datos'),p.cA?r('Cuotas',p.cA,p.cB):null,p.cE?h('p',{class:'soft'},'Cuota del empate: '+p.cE):null),h('div',{class:'tabs'},TB.map(([k,t])=>h('button',{type:'button',id:'t-'+k,'aria-pressed':String(tab===k),onclick:()=>{tab=k;render()}},t)))];
 if(tab!=='an')return[...cab,tab==='res'&&p.juego==='futbol'?[tBajas(p),tCancha(p),tNoti(p),tPrensa(p)]:null,vModelo(p),tab==='res'?[p.juego==='futbol'?null:[tNoti(p),tPrensa(p)],tCalc(p),tValor(p),tComun(p),tHist(p),tUlt(p)]:null];
 return[cab[0],cab[2],h('div',{class:'board'},h('div',{class:'vs'},h('h2',{},esc(p.a),p.a),h('span',{class:'soft'},'vs'),h('h2',{},esc(p.b),p.b)),h('p',{class:'soft'},[J[p.juego],p.torneo,p.formato,fecha(p.fecha)].filter(Boolean).join(', ')),p.ctx?h('p',{},p.ctx):null,p.divA||p.divB||p.posA||p.posB?r('Categoría y puesto',[p.divA,p.posA].filter(Boolean).join(', ')||'Sin datos',[p.divB,p.posB].filter(Boolean).join(', ')||'Sin datos'):null,
 r('Forma reciente',chips(fdat(p)('A')),chips(fdat(p)('B'))),tBajas(p),r('Jugadores clave',d(p.jugA),d(p.jugB)),r(p.juego==='futbol'?'Datos':'Mapas y estilo',d(p.notaA),d(p.notaB)),r('Cuota',d(p.cA),d(p.cB)),p.cE?h('p',{class:'soft'},'Cuota del empate: '+p.cE):null),
 h('div',{class:'voices'},h('div',{class:'voice'},h('h3',{},'El Estadístico'),h('ul',{},E.map(x=>h('li',{},x)))),h('div',{class:'voice c'},h('h3',{},'El Crítico'),h('ul',{},C.map(x=>h('li',{},x))))),
 proms(p,r),tNoti(p),tCalc(p),tValor(p),tComun(p),tUlt(p),
 tHist(p),
 h('section',{},h('h3',{},'Revisión antes del partido'),G[p.juego].map(([k,t])=>h('label',{class:'check'},h('input',{type:'checkbox',id:'c-'+k,checked:!!(p.check||{})[k],onchange:async e=>{e.target.disabled=true;await save('partidos',id,{...base,check:{...(p.check||{}),[k]:e.target.checked}});render()}}),t))),
 h('section',{},h('h3',{},'Fuentes'),txt(p.fuentes).split('\n').filter(x=>x.trim()).map(x=>h('p',{},/^https:\/\/\S+$/.test(x.trim())?h('a',{href:x.trim(),target:'_blank',rel:'noopener noreferrer'},x.trim()):x)),p.act?h('p',{class:'soft'},'Datos actualizados: '+fecha(p.act)):null),
 h('div',{class:'row'},link('Editar partido','#editar-'+id,'btn main'),S.partidos[id]?confirmar('Eliminar partido',async()=>{if(await del('partidos',id))location.hash='partidos'}):null)]}
function vForm(id){const p=id?todos()[id]:{juego:'futbol'};if(!p)return[h('p',{},'Este partido no está disponible.'),link('Volver a partidos','#partidos')];
 const F=(n,t,s,o={})=>h('label',{},t,s?h('small',{},s):null,h(o.area?'textarea':'input',{name:n,value:txt(p[n]),type:o.area?null:o.type||'text',required:o.req,inputmode:o.im}));
 const sel=h('select',{name:'juego'},Object.entries(J).map(([v,t])=>{const o=h('option',{value:v},t);o.selected=v===p.juego;return o}));
 const eq=(k,t)=>h('div',{},h('h3',{},t),F(k.toLowerCase(),'Nombre','',{req:1}),F('forma'+k,'Últimos resultados','Ej.: GGPEG'),F('bajas'+k,'Bajas y dudas','Si no hay, escribe “Ninguna”.',{area:1}),F('jug'+k,'Jugadores clave','',{area:1}),F('nota'+k,'Notas o mapas','',{area:1}),F('div'+k,'Categoría','Ej.: Primera B'),F('pos'+k,'Puesto en la tabla'),F('ult'+k,'Detalle de partidos','fecha | rival | L o V | goles | puesto del rival',{area:1}),F('st'+k,'Promedios','Uno por línea. Ej.: Córners a favor: 4,9',{area:1}),F('plantel'+k,'Plantel actual','Nombres separados por comas.',{area:1}),F('alin'+k,'Titulares de partidos anteriores','Uno por línea: 2026-05-17 | nombres separados por comas',{area:1}));
 return[h('h2',{},id?'Editar partido':'Agregar partido'),h('form',{onsubmit:async e=>{e.preventDefault();const b=e.submitter;if(b)b.disabled=true;const d={...p,...Object.fromEntries(new FormData(e.target)),act:new Date().toISOString()};d.a=d.a.trim();d.b=d.b.trim();const n=id||uid();if(await save('partidos',n,d))location.hash='partido-'+n;else if(b)b.disabled=false}},
 h('section',{class:'grid'},h('label',{},'Juego',sel),F('torneo','Torneo'),F('fecha','Fecha y hora','',{type:'datetime-local'}),F('formato','Formato','Ej.: BO3, ida, final')),
 h('section',{class:'two'},eq('A','Primer equipo'),eq('B','Segundo equipo')),
 h('section',{class:'grid'},F('cA','Cuota primer equipo','',{im:'decimal'}),F('cE','Cuota empate','Solo fútbol',{im:'decimal'}),F('cB','Cuota segundo equipo','',{im:'decimal'})),
 h('section',{class:'grid'},F('pA','Probabilidad primer equipo (%)','',{im:'decimal'}),F('pE','Probabilidad empate (%)','',{im:'decimal'}),F('pB','Probabilidad segundo equipo (%)','',{im:'decimal'}),F('pf','Origen de cuotas y probabilidades')),F('ctx','Contexto del partido','Qué se juega cada uno, descanso y calendario.',{area:1}),
 F('h2h','Historial entre ellos','Uno por línea, con el marcador del primer equipo antes. Ej.: 2026-05-10 2-1',{area:1}),F('fuentes','Fuentes','Un enlace por línea.',{area:1}),
 h('div',{class:'row'},h('button',{class:'main'},'Guardar partido'),link('Cancelar',id?'#partido-'+id:'#partidos','btn')))]}
const tope=()=>{const c=S.config.tope;return !c?null:c.prox&&mes()>=c.prox.desde?c.prox.monto:c.monto};
const gan=b=>b.estado==='ganada'?b.monto*(b.cuota-1):b.estado==='perdida'?-b.monto:0;
const gastado=()=>Object.values(S.apuestas).filter(b=>txt(b.fecha).startsWith(mes())).reduce((t,b)=>t+(+b.monto||0),0);
function dynReg(){const l=Object.entries(S.apuestas).sort((x,y)=>txt(y[1].fecha).localeCompare(txt(x[1].fecha))),fin=l.map(x=>x[1]).filter(b=>['ganada','perdida'].includes(b.estado)),ap=fin.reduce((t,b)=>t+b.monto,0),sal=fin.reduce((t,b)=>t+gan(b),0),T=tope(),g=gastado(),c=S.config.tope;
 const n=(t,v,k)=>h('div',{},h('span',{class:'big '+(k||'')},v),t),sg=x=>x>0?'ok':x<0?'bad':'';
 return[h('div',{class:'nums'},n('Saldo real',clp(sal),sg(sal)),n('Apostado y resuelto',clp(ap)),n('Rendimiento',ap?(sal/ap*100).toFixed(1).replace('.',',')+'%':'Sin datos',sg(sal)),n('Ganadas',fin.length?fin.filter(b=>b.estado==='ganada').length+' de '+fin.length:'Sin datos')),
 T==null?h('p',{},'Define tu tope mensual para empezar a registrar.'):h('div',{},h('p',{},`Este mes llevas ${clp(g)} de un tope de ${clp(T)}.`),h('progress',{value:Math.min(g,T||1),max:T||1,'aria-label':'Uso del tope mensual'}),c.prox&&mes()<c.prox.desde?h('p',{class:'soft'},`Desde el próximo mes será ${clp(c.prox.monto)}.`):null),
 Object.entries(J).map(([k,t])=>{const f=fin.filter(b=>b.juego===k);if(!f.length)return null;const x=f.reduce((s,b)=>s+gan(b),0);return h('p',{},t+': ',h('b',{class:sg(x)},clp(x)),` en ${f.length} ${f.length==1?'apuesta':'apuestas'}`)}),
 l.length?h('div',{class:'scroll'},h('table',{},h('thead',{},h('tr',{},['Fecha','Apuesta','Monto','Cuota','Resultado',''].map(x=>h('th',{},x)))),h('tbody',{},l.map(([id,b])=>h('tr',{},h('td',{},b.fecha),h('td',{class:'w'},b.evento,h('br'),h('span',{class:'soft'},b.sel)),h('td',{},clp(b.monto)),h('td',{},String(b.cuota).replace('.',',')),h('td',{},b.estado==='pendiente'?[['ganada','Ganada'],['perdida','Perdida'],['nula','Nula']].map(([v,t])=>h('button',{type:'button',onclick:async()=>{if(await save('apuestas',id,{...b,estado:v}))upd()}},t)):h('span',{class:sg(gan(b))},b.estado==='nula'?'Nula':clp(gan(b)))),h('td',{},confirmar('Eliminar',async()=>{if(await del('apuestas',id))upd()}))))))):h('p',{class:'soft'},'Aún no has registrado apuestas.')]}
function vRegistro(){const msg=h('p',{class:'bad',role:'alert'}),mt=h('p',{role:'status'}),I=(n,t,o={})=>h('label',{},t,h('input',{name:n,required:true,...o}));
 return[h('h2',{},'Registro de apuestas'),h('div',{id:'dyn'},dynReg()),
 h('section',{},h('h3',{},'Registrar apuesta'),h('form',{onsubmit:async e=>{e.preventDefault();const f=e.target,d=Object.fromEntries(new FormData(f)),b=e.submitter;d.monto=Math.round(num(d.monto.replace(/\./g,''))||0);d.cuota=num(d.cuota);d.estado='pendiente';msg.textContent='';const T=tope();
  if(T==null)return msg.textContent='Primero define tu tope mensual, más abajo.';if(d.monto<=0)return msg.textContent='El monto debe ser mayor que cero.';if(!(d.cuota>1))return msg.textContent='La cuota debe ser mayor que 1. Ejemplo: 1,85';
  if(d.fecha.startsWith(mes())&&gastado()+d.monto>T)return msg.textContent=`Con esta apuesta superas tu tope. Te quedan ${clp(Math.max(0,T-gastado()))} este mes.`;
  if(b)b.disabled=true;if(await save('apuestas',uid(),d)){f.reset();f.fecha.value=dia();upd()}if(b)b.disabled=false}},h('div',{class:'grid'},I('fecha','Fecha',{type:'date',value:dia(),max:dia()}),h('label',{},'Juego',h('select',{name:'juego'},Object.entries(J).map(([v,t])=>h('option',{value:v},t)))),I('evento','Partido'),I('sel','Qué apostaste'),I('monto','Monto en pesos',{inputmode:'numeric'}),I('cuota','Cuota',{inputmode:'decimal'})),msg,h('div',{class:'row'},h('button',{class:'main'},'Registrar apuesta')))),
 h('section',{},h('h3',{},'Tope mensual'),h('p',{},'Bajarlo se aplica al instante. Subirlo se aplica desde el próximo mes.'),h('form',{onsubmit:async e=>{e.preventDefault();const f=e.target,v=Math.round(num(f.t.value.replace(/\./g,''))??-1);if(v<0)return mt.textContent='Escribe un monto en pesos.';const T=tope();const d=T!=null&&v>T?{monto:T,prox:{monto:v,desde:sigMes()}}:{monto:v};if(await save('config','tope',d)){mt.textContent=d.prox?'Guardado para el próximo mes.':'Tope guardado.';f.reset();upd()}}},h('div',{class:'grid'},I('t','Nuevo tope en pesos',{inputmode:'numeric'}),h('button',{},'Guardar tope')),mt)),
 h('p',{class:'soft'},'Si apostar deja de ser entretención o intentas recuperar lo perdido, detente y habla con alguien de confianza o con un profesional.')]}
function upd(){const d=$('#dyn');if(d)d.replaceChildren(...dynReg().flat().filter(Boolean))}
function vGuia(){return[h('h2',{},'Qué mirar antes de un partido'),h('p',{},'Usa esta guía para ordenar la información. No convierte ninguna apuesta en segura.'),Object.entries(G).map(([k,l])=>h('section',{},h('h3',{},J[k]),l.map(([,t,x])=>h('p',{},h('b',{},t+'. '),x)))),
 h('section',{},h('h3',{},'Cómo leer una cuota'),h('p',{},'Divide 1 por la cuota. Una cuota de 2,00 equivale a 50%, y una de 1,50 a cerca de 67%. La suma de todas las opciones pasa de 100%: ese exceso es el margen de la casa.'),h('p',{},'Una cuota baja significa que es más probable, no que sea segura. A 1,50 tienes que acertar dos de cada tres veces solo para quedar en cero.'))]}
function mercados(R,p,x){const m=p?mercDe(p):x?mercJug(x):null;return xmerc(xpro(R,m),p?.a||'local',p?.b||'visita').filter(z=>z[0]!=='Doble oportunidad').map(z=>[z[2],z[3],z[4],z[0]])}
const NIV=[['Bajo',.75,.9],['Medio',.58,.75],['Alto',.4,.58]];let niv=0,met='g',alto=true;
const elige=(l,n)=>l.filter(x=>x[1]>=NIV[n][1]&&x[1]<NIV[n][2]).sort((x,y)=>y[1]-x[1])[0];
function delDia(){const T=Object.entries(todos()).filter(([,p])=>p.juego==='futbol'&&p.fecha&&(!soloPrin||!SEC.some(k=>DIV[k]===p.torneo))),D=[...new Set(T.map(([,p])=>p.fecha.slice(0,10)))].sort();if(!D.includes(dsel))dsel=D.find(d=>d>=dia())||D[D.length-1]||'';const o=[];for(const[id,p]of T.filter(([,p])=>p.fecha.startsWith(dsel||'-'))){const k=buscaLiga(p.a,p.b),R=k&&modelo(k,p.a,p.b,p.fecha.slice(0,10));if(R)o.push({id,p:{...p,_id:id,_k:k},k,R})}
 return{D,o,nav:h('label',{},'Fecha',h('select',{id:'dia2',onchange:e=>{dsel=e.target.value;render()}},D.map(d=>{const e=h('option',{value:d},new Date(d+'T12:00').toLocaleDateString('es-CL',{weekday:'long',day:'numeric',month:'long'}));e.selected=d===dsel;return e})))}}
const btn=(id,t,on,fn)=>h('button',{type:'button',id,'aria-pressed':String(on),onclick:()=>{fn();render()}},t);
function historial(){if(mem.h)return mem.h;const o=NIV.map(()=>({n:0,a:0,s:0})),X=o.x={};let nm=0;for(const[k,l]of Object.entries(ligas()))for(const x of l.p.slice(-60)){if(l.p.filter(z=>z.f<x.f).length<60)continue;const R=modelo(k,x.h,x.a,x.f);if(!R)continue;const mj=mercJug(x),M=mercados(R,null,x),q=l.p.filter(z=>z.f<x.f),gs={};if(mj)nm++;for(const z of M){const g=z[3].replace(/: .*/,'')+(z[3].startsWith('Goles')?z[0].replace(/.*(\d,5)$/,', línea $1'):'');(gs[g]=gs[g]||[]).push(z)}for(const g in gs){const t=X[g]||(X[g]={n:0,a:0,b:0}),best=(f)=>gs[g].slice().sort((u,w)=>f(w)-f(u))[0];t.n++;if(best(z=>z[1])[2](x.H.g,x.A.g))t.a++;if(best(z=>q.filter(k=>z[2](k.H.g,k.A.g)).length)[2](x.H.g,x.A.g))t.b++}o.nm=nm;NIV.forEach((_,i)=>{const e=elige(M,i);if(e){o[i].n++;o[i].s+=e[1];if(e[2](x.H.g,x.A.g))o[i].a++}})}return mem.h=o}
function vPron(){const d=delDia(),HH=historial(),H=HH[niv],L=d.o.map(x=>({...x,e:elige(mercados(x.R,x.p),niv)})).filter(x=>x.e).sort((x,y)=>y.e[1]-x.e[1]);
 return[h('h2',{},'Pronósticos'),h('p',{},'La opción más probable de cada partido según el nivel de riesgo. Ninguna es segura.'),d.nav,h('div',{class:'tabs'},NIV.map(([t],i)=>btn('n-'+i,'Riesgo '+t.toLowerCase(),niv===i,()=>niv=i))),
 H.n?h('p',{class:'board'},h('b',{},`Prueba con partidos ya jugados: acertó ${H.a} de ${H.n} (${pc(H.a/H.n)}). `),`El cálculo esperaba ${pc(H.s/H.n)}.`):null,
 L.length?L.map(x=>{const f=x.R&&ligas()[x.k].p.find(z=>z.f===x.p.fecha.slice(0,10)&&can(z.h)===can(x.p.a)&&can(z.a)===can(x.p.b));return h('a',{class:'pick',href:'#partido-'+x.id},h('div',{},h('div',{class:'eq'},esc(x.p.a),`${x.p.a} vs ${x.p.b}`,esc(x.p.b)),h('p',{},h('b',{},x.e[0])),h('p',{class:'soft'},`${x.p.torneo}, ${x.p.fecha.slice(11,16)}. Solo compensa si pagan más de ${dec(1/x.e[1],2)}.`),f?h('p',{class:x.e[2](f.H.g,f.A.g)?'ok':'bad'},`${x.e[2](f.H.g,f.A.g)?'Acertó':'Falló'}: ${f.H.g}-${f.A.g}`):null),h('span',{class:'big'},pc(x.e[1])))}):h('p',{},'No hay pronósticos para esta fecha y nivel. Prueba con otra fecha.'),
 Object.keys(HH.x).length?h('section',{class:'calc'},h('h3',{},'Qué tan bien acierta en cada mercado'),h('p',{class:'soft'},`Prueba con partidos ya jugados${HH.nm?`, ${HH.nm} de ellos con cuotas del mercado`:', solo con el modelo'}. “Sin pensar” es apostar siempre a lo más común de la liga. Si no lo supera por harto, ese mercado no tiene gracia.`),h('div',{class:'tend'},tabla(['Mercado','Previa','Sin pensar','Diferencia'],Object.entries(HH.x).map(([g,t])=>[g,`${t.a} de ${t.n} (${pc(t.a/t.n)})`,pc(t.b/t.n),h('span',{class:t.a>t.b?'ok':t.a<t.b?'bad':''},(t.a>t.b?'+':'')+Math.round((t.a-t.b)/t.n*100)+' puntos')])))):null]}
function vTop(){const d=delDia(),L=d.o.filter(x=>x.R[met]).map(x=>({...x,v:x.R[met].a+x.R[met].b})).sort((x,y)=>alto?y.v-x.v:x.v-y.v).slice(0,10);return[h('h2',{},'Destacados'),h('p',{},'Los partidos con más o menos goles y tiros esperados.'),d.nav,h('div',{class:'tabs'},['g','t','o'].map(m=>btn('m-'+m,MN[m],met===m,()=>met=m))),h('div',{class:'tabs'},btn('mas','Más altos',alto,()=>alto=true),btn('menos','Más bajos',!alto,()=>alto=false)),
 L.length?L.map(x=>h('a',{class:'pick',href:'#partido-'+x.id},h('div',{},h('div',{class:'eq'},esc(x.p.a),`${x.p.a} vs ${x.p.b}`,esc(x.p.b)),h('p',{class:'soft'},`${x.p.torneo}, ${x.p.fecha.slice(11,16)}. Promedio de la liga: ${dec(x.R[met].l)}`)),h('span',{class:'big'},dec(x.v)))):h('p',{},'No hay datos de esta medida para la fecha elegida.')]}
function vEquipos(){const Ls=ligas();if(!Ls[eqLiga])eqLiga='E0';let T=tablaL(eqLiga);const m=M.filter(k=>T.some(r=>r.c[k])),val=(r,o)=>o==='pts'?r.pts:prom(r,o[0],o[1]==='z')??-1;if(orden!=='pts')T=T.slice().sort((x,y)=>val(y,orden)-val(x,orden));
 const H=(o,t)=>h('th',{'aria-sort':orden===o?'descending':null},h('button',{type:'button',id:'o-'+o,onclick:()=>{orden=o;render()}},t));
 return[h('h2',{},'Ligas principales'),h('div',{},PRIN.map(([pa,n,k,u])=>{const j=Object.keys(Ls).find(x=>x===k||x.startsWith(k+'-'));return h('div',{class:'lig'},h('span',{},h('b',{},pa),', '+n),j?h('button',{type:'button',id:'l-'+k,onclick:()=>{eqLiga=j;render();$('#eql').scrollIntoView()}},'Ver tabla'):u?h('a',{href:'https://football-data.co.uk/'+u+'.php',target:'_blank',rel:'noopener noreferrer'},'Sin datos por ahora'):h('span',{class:'soft'},'Sin archivo gratis. Pídela en el chat.'))})),h('h2',{style:'margin-top:2rem'},'Tabla y promedios'),h('label',{},'Liga',h('select',{id:'eql',onchange:e=>{eqLiga=e.target.value;render()}},Object.entries(Ls).map(([k,l])=>{const o=h('option',{value:k},l.n);o.selected=k===eqLiga;return o}))),h('p',{class:'soft'},'Promedios por partido. Toca un título para ordenar.'),
 h('div',{class:'scroll'},h('table',{},h('thead',{},h('tr',{},h('th',{},'Equipo'),h('th',{},'PJ'),H('pts','Puntos'),m.flatMap(k=>[H(k,MN[k]),H(k+'z','En contra')]))),h('tbody',{},T.map(r=>h('tr',{},h('td',{},r.pos+'. ',esc(r.t),r.t),h('td',{},r.n),h('td',{},r.pts),m.flatMap(k=>[h('td',{},dec(prom(r,k)??0)),h('td',{},dec(prom(r,k,1)??0))]))))))]}
function csv(t){const out=[];let c=[],v='',q=false;t=t.replace(/^\uFEFF/,'');for(let i=0;i<t.length;i++){const x=t[i];if(q){if(x==='"'){if(t[i+1]==='"'){v+='"';i++}else q=false}else v+=x}else if(x==='"')q=true;else if(x===','){c.push(v);v=''}else if(x==='\n'){c.push(v.replace(/\r$/,''));out.push(c);c=[];v=''}else v+=x}if(v||c.length){c.push(v);out.push(c)}const H=out.shift()||[];return out.filter(r=>r.length>3).map(r=>Object.fromEntries(H.map((k,i)=>[k.trim(),(r[i]||'').trim()])))}
const fISO=s=>{const m=txt(s).match(/^(\d{1,2})\/(\d{1,2})\/(\d{2,4})$/);return m?`${m[3].length===2?'20'+m[3]:m[3]}-${pad(m[2])}-${pad(m[1])}`:''};
function londres(f,hr){if(!/^\d{1,2}:\d{2}$/.test(hr))return f+'T12:00';const u=new Date(`${f}T${hr.padStart(5,'0')}:00Z`),l=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',hour:'2-digit',minute:'2-digit',hourCycle:'h23',day:'2-digit'}).formatToParts(u),g=t=>+l.find(x=>x.type===t).value;let o=(g('hour')*60+g('minute'))-(u.getUTCHours()*60+u.getUTCMinutes());if(o<-720)o+=1440;const d=new Date(u-o*6e4);return dia(d)+'T'+pad(d.getHours())+':'+pad(d.getMinutes())}
async function cargar(files,out){const msg=[];for(const file of files)try{const R=csv(await file.text()),act=new Date().toISOString(),lim=dia(new Date(Date.now()-400*864e5)),cl=s=>txt(s).replace(/[;\n|]/g,' '),g={},fx=[];
 for(const r of R){const h1=r.HomeTeam||r.Home,a1=r.AwayTeam||r.Away,f=fISO(r.Date),gh=r.FTHG??r.HG,ga=r.FTAG??r.AG;if(!h1||!a1||!f)continue;const k=r.Div||nk(r.Country+'-'+r.League).replace(/[^a-z0-9]+/g,'-'),n=r.Div?DIV[r.Div]||r.Div:(PAIS[r.Country]||r.Country)+', '+r.League;
  if(gh===''||gh==null){fx.push([n,londres(f,r.Time),h1,a1,r.MaxH||r.B365H,r.MaxD||r.B365D,r.MaxA||r.B365A,r.AvgH,r.AvgD,r.AvgA].map(cl).join(';'));continue}
  if(f<lim)continue;const s=(x,y)=>r[x]===''||r[x]==null?'':String((+r[x]||0)+(+r[y]||0));(g[k]||={n,f:[]}).f.push([f,cl(h1),cl(a1),gh,ga,r.HS,r.AS,r.HST,r.AST,r.HC,r.AC,s('HY','HR'),s('AY','AR')].map(x=>x??'').join(';'))}
  for(const[k,x]of Object.entries(g)){if(await save('datos',k,{nombre:x.n,filas:x.f.join('\n'),act}))msg.push(`${x.n}: ${x.f.length} partidos jugados.`);else msg.push(`${x.n}: no se pudo guardar.`)}
  if(fx.length){if(await save('datos','fixtures',{filas:fx.join('\n'),act}))msg.push(`Próximos partidos: ${fx.length}.`);else msg.push('Próximos partidos: no se pudieron guardar.')}
  if(!fx.length&&!Object.keys(g).length)msg.push(`${file.name}: no reconozco este archivo. Usa los CSV de Football-Data.co.uk.`)}catch(e){msg.push(`${file.name}: no se pudo leer.`)}
 mem={};out.replaceChildren(...msg.map(m=>h('p',{},m)))}
function prueba(k){const P=ligas()[k].p,q=P.slice(-60);let n=0,a=0;for(const x of q){const R=modelo(k,x.h,x.a,x.f);if(!R||P.filter(z=>z.f<x.f).length<60)continue;const i=R.p.indexOf(Math.max(...R.p)),r=x.H.g>x.A.g?0:x.H.g===x.A.g?1:2;n++;if(i===r)a++}return{n,a}}
function vDatos(){const out=h('div',{role:'status',id:'carga'}),A=(t,u)=>h('a',{href:u,target:'_blank',rel:'noopener noreferrer'},t),B='https://football-data.co.uk/';
 const pr=h('div',{});return[h('h2',{},'Datos'),h('p',{},'Se descargan solos dos veces al día desde ',A('Football-Data.co.uk',B),'.'),h('p',{},S.info?'Última actualización: '+fecha(S.info.act)+'.':'Todavía no hay una descarga automática.'),S.info?.avisos?.length?h('p',{class:'bad'},'No se pudo actualizar: '+[...new Set(S.info.avisos)].join(', ')+'. Se conserva lo anterior si existe.'):null,h('p',{class:'soft'},'Tus favoritos y los partidos que edites se guardan solo en este navegador.'),
 h('section',{},h('h3',{},'Ligas cargadas'),Object.entries(ligas()).map(([k,l])=>h('p',{},h('b',{},l.n+': '),`${l.p.length} partidos, hasta el ${l.p[l.p.length-1]?.f||''}.`))),
 h('section',{},h('h3',{},'¿Qué tan bien acierta el cálculo?'),h('p',{},'Repite los últimos 60 partidos usando solo lo que se sabía antes de cada uno.'),h('button',{type:'button',onclick:()=>pr.replaceChildren(...Object.keys(ligas()).map(k=>{const x=prueba(k);return h('p',{},`${ligas()[k].n}: `,x.n?`el resultado más probable salió en ${x.a} de ${x.n} partidos (${pc(x.a/x.n)}).`:'faltan partidos para probarlo.')}))},'Probar el cálculo'),pr)]}
function vValorT(){const hoy=dia(),o=[];
 for(const[id,p0]of Object.entries(todos())){if(!p0.fecha||p0.fecha.slice(0,10)<hoy)continue;const p=enrich(p0);let pr=null;
  if(p.juego==='futbol'&&p._k){const c=xCuotas(id);if(!Object.keys(c).length)continue;const R=modelo(p._k,p.a,p.b,p.fecha.slice(0,10));if(R)pr=xmerc(xpro(R,mercDe(p)),p.a,p.b).filter(m=>c[m[1]]).map(m=>[m[2],m[3],c[m[1]]])}
  else if(num(p.pA)>0)pr=[[p.a,num(p.pA)/100,p.cA],[p.b,num(p.pB)/100,p.cB]];
  if(!pr)continue;for(const[n,q,c]of pr){const cc=num(c);if(cc>1)o.push({id,p,n,q,c:cc,e:q*cc-1})}}
 const L=o.filter(x=>x.e>0).sort((x,y)=>y.e-x.e).slice(0,40);
 return[h('h2',{},'Buen precio'),h('p',{},'En fútbol, compara las cuotas de Xperto que escribiste en cada partido. Ordenadas de mayor a menor ventaja.'),
  h('p',{class:'soft'},'Entre 2 y 5% ya es harto. Sobre 10%, desconfía: casi siempre al modelo le falta algo, como bajas o rotaciones.'),
  L.length?tabla(['Partido','Apuesta','Cuota','Modelo','Ventaja'],L.map(x=>[h('a',{href:'#partido-'+x.id},`${x.p.a} vs ${x.p.b}`),x.n,dec(x.c,2),pc(x.q),h('span',{class:x.e>.1?'bad':x.e>=.02?'ok':''},(x.e>.1?'⚠ ':'')+'+'+dec(x.e*100)+'%')])):h('p',{class:'board'},'No hay apuestas con buen precio. En fútbol, primero escribe las cuotas de Xperto dentro de cada partido. Si ya lo hiciste, es lo normal: las casas rara vez se equivocan.')]}
function render(){nE=0;const x=location.hash.slice(1)||'partidos',m=x.match(/^(partido|editar)-([\w-]+)$/),f=document.activeElement?.id;
 const det=m&&m[1]==='partido';const v=det||x==='partidos'?[h('div',{class:'split'+(det?' det':'')},vLista(det?m[2]:null),h('div',{},det?vPartido(m[2]).flat(4).filter(Boolean):h('p',{class:'board'},'Elige un partido para ver su análisis.')))]:m?vForm(m[2]):x==='guia'?vGuia():x==='pronosticos'?vPron():x==='valor'?vValorT():[h('p',{},'Esta sección no existe.')];
 app.replaceChildren(...v.flat(3).filter(Boolean));const cur=['registro','guia','pronosticos','valor'].includes(x)?x:'partidos';
 $('#nav').replaceChildren(...[['partidos','Partidos'],['pronosticos','Pronósticos'],['valor','Buen precio'],['guia','Guía']].map(([k,t])=>h('a',{href:'#'+k,'aria-current':k===cur?'page':null},t)));if(f)document.getElementById(f)?.focus()}
function llega(){const x=location.hash.slice(1);if(x==='registro')upd();else if(x==='nuevo'||x==='guia'||x==='datos')return;else if(x.startsWith('editar-')){if(!app.querySelector('form'))render()}else render()}
addEventListener('hashchange',()=>{render();if(innerWidth<900||!location.hash.startsWith('#partido-'))scrollTo(0,0)});render();
(async()=>{try{const v=JSON.parse(localStorage.getItem(LS)||'{}');S.partidos=v.partidos||{};S.config=v.config||{}}catch(e){}
 try{const x=await fetch('datos.json',{cache:'no-cache'});if(!x.ok)throw 0;const d=await x.json();S.datos={...d.ligas,fixtures:d.fixtures};S.lol=d.lol;S.valorant=d.val;S.tenis=d.ten;S.tenh=d.tenh;S.bajas=d.bajas;S.noti=d.noticias;S.cancha=d.cancha;S.eloF=d.elo;S.copas=d.copas;S.info=d;if(Date.now()-new Date(d.act)>3*864e5)aviso('Los datos llevan más de tres días sin actualizarse. Revisa la pestaña Actions de tu repositorio en GitHub.')}catch(e){aviso('Todavía no hay datos descargados. Ejecuta “Actualizar Previa” en la pestaña Actions de tu repositorio en GitHub.')}
 mem={};modo='listo';llega()})();
</script></body></html>
