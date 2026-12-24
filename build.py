"""python3 build.py：由 data.py 和 template.html 生成 index.html、resources.json、README.md"""
import html,json,random,re
from data import MODULES,ARCHIVES
e=html.escape
bi=lambda a,b:f'<span class="en">{a}</span><span class="zh" lang="zh">{b}</span>'
I=dict(mm='<circle cx="34" cy="36" r="22" fill="#ee7a4c"/><path d="M48 24h28v28H48z" fill="#9fd6f5"/><path d="M14 70l12-14 12 10 14-20 12 16 12-6" fill="none" stroke="#fff" stroke-width="5"/>',
agent='<circle cx="44" cy="44" r="13" fill="#fff"/><path d="M44 44 16 20M44 44 74 24M44 44 66 74M44 44 18 66" stroke="#9fd6f5" stroke-width="4"/><g fill="#ee7a4c"><circle cx="16" cy="20" r="9"/><circle cx="74" cy="24" r="9"/><circle cx="66" cy="74" r="9"/><circle cx="18" cy="66" r="9"/></g>',
vision='<circle cx="44" cy="44" r="32" fill="#c9bccb"/><path d="M44 12a32 32 0 0 1 0 64 44 44 0 0 0 0-64z" fill="#83708a"/><circle cx="33" cy="34" r="8" fill="#83708a"/><circle cx="40" cy="57" r="5" fill="#83708a"/><path d="M18 30V18h12M58 18h12v12M70 58v12H58M30 70H18V58" fill="none" stroke="#9fd6f5" stroke-width="5"/>',
gen='<path d="M8 66 32 30l14 18 12-16 22 34z" fill="#ee7a4c"/><path d="M32 30l14 18-6 18H26z" fill="#a63a22"/><path d="M8 66h72M14 76h60" stroke="#9fd6f5" stroke-width="4"/><path d="M66 8q2 11 13 13-11 2-13 13-2-11-13-13 11-2 13-13z" fill="#fff"/>',
rover='<path d="M18 38h50v16H18z" fill="#fff"/><path d="M30 38V20" stroke="#fff" stroke-width="5"/><path d="M20 12h22v12H20z" fill="#9fd6f5"/><g fill="#ee7a4c"><circle cx="20" cy="66" r="10"/><circle cx="44" cy="66" r="10"/><circle cx="68" cy="66" r="10"/></g>')
P=[(m,p) for m in MODULES for p in m['papers']];P.sort(key=lambda x:-x[1][3])
R=random.Random(7)
def star():
  x=y=0
  while x<880 and 60<y<400 or not x: x,y=R.random()*1440,R.random()**1.6*470
  return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.choice([.8,1,1.2,1.6,2.2])}" opacity="{1-y/620:.2f}"/>'
S={'STARS':''.join(star() for _ in range(170))+'<path d="M1130 70q3 20 23 23-20 3-23 23-3-20-23-23 20-3 23-23z"/>',
'NP':len(P),'NTOP':sum(p[3] for _,p in P),
'MODS':''.join(f'<div class="mod"><svg viewBox="0 0 88 88" aria-hidden="true">{I[m["id"]]}</svg><div><h3>{m["name"]}</h3><small>{bi(m["en"],m["zh"])}</small></div><p>{bi(m["ien"],m["izh"])}</p><button class="go" type="button" data-m="{m["id"]}">{bi(f"{len(m["papers"])} papers, {len(m["data"])} datasets",f"{len(m["papers"])} 篇论文，{len(m["data"])} 个数据集")}</button></div>' for m in MODULES),
'CHIPS':''.join(f'<button class="chip" type="button" data-m="{m["id"]}" aria-pressed="false">{bi(m["name"][8:],m["zh"])}</button>' for m in MODULES),
'PAPERS':''.join(f'<div class="row" data-m="{m["id"]}" data-top="{p[3]}"><span class="v{" top" if p[3] else ""}">{p[2]}</span><div><a href="https://arxiv.org/abs/{p[0]}">{e(p[1])}</a><p>{bi(e(p[4]),e(p[5]))}</p></div><span class="m">{m["name"]}</span></div>' for m,p in P),
'DATA':''.join(f'<div class="row" data-m="{m["id"]}"><span>{e(d[2])}</span><div><a href="{e(d[1])}">{e(d[0])}</a><p>{bi(e(d[3]),e(d[4]))}</p></div><span class="m">{m["name"]}</span></div>' for m in MODULES for d in m['data']),
'BENCH':''.join(f'<div class="{"f" if f else ""}">{"<span class=tag>"+bi("First","优先")+"</span>" if f else ""}<h3>{m["ben"]}</h3><p>{bi(m["bden"],m["bdzh"])}</p></div>' for m,f in sorted(((m,m['ben'] in('PlanetVQA','CrossPlanet')) for m in MODULES),key=lambda x:-x[1])),
'ARCH':''.join(f'<a href="{u}">{e(n)}</a>' for n,u in ARCHIVES)}
t=open('template.html').read();t=re.sub(r'\{\{(.*?)\|(.*?)\}\}',lambda m:bi(m[1],m[2]),t,flags=re.S)
t=re.sub(r'@@(\w+)@@',lambda m:str(S[m[1]]),t);open('index.html','w').write(t)
json.dump(dict(project='KosmindX',updated='2026-12-24',modules=[dict(id=m['id'],name=m['name'],en=m['en'],zh=m['zh'],planned_benchmark=m['ben'],papers=[dict(arxiv=p[0],title=p[1],venue=p[2],main_conference=bool(p[3]),note_en=p[4],note_zh=p[5]) for p in m['papers']],datasets=[dict(name=d[0],url=d[1],license=d[2],note_en=d[3],note_zh=d[4]) for d in m['data']]) for m in MODULES],archives=[dict(name=a,url=u) for a,u in ARCHIVES]),open('resources.json','w'),ensure_ascii=False,indent=1)
L=['<p align="center"><img src="assets/logo.svg" width="180" alt="KosmindX"></p>','','# KosmindX','','Open AI research for exploring space. 用 AI 探索宇宙。','','**Website: https://kosmindx.github.io**','']
for m in MODULES:
  L+=[f"## {m['name']}: {m['en']} | {m['zh']}",'','| Venue | Paper |','|---|---|']+[f"| {p[2]} | [{p[1]}](https://arxiv.org/abs/{p[0]}) |" for p in m['papers']]+['','| Dataset | Licence | Notes |','|---|---|---|']+[f"| [{d[0]}]({d[1]}) | {d[2]} | {d[3]} |" for d in m['data']]+['']
L+=['## Update the site','','Edit `data.py`, then run `python3 check.py` and `python3 build.py`.','','KosmindX is an independent student project, not affiliated with NASA or any space agency.']
open('README.md','w').write('\n'.join(L)+'\n');print(S['NP'],S['NTOP'],len(t))
