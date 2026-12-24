"""python3 build.py: generate index.html, resources.json and README.md from data.py and template.html"""
import html,json,re
from data import MODULES,ARCHIVES,BLOGS,IDEAS
e=html.escape
bi=lambda a,b:f'<span class="en">{a}</span><span class="zh" lang="zh">{b}</span>'
ln=lambda s:re.sub(r'\[(.*?)\]\((.*?)\)',r'<a href="\2">\1</a>',e(s))
I=dict(mm='<path d="M36 8 60 22v28L36 64 12 50V22z"/><path d="M12 22l24 14 24-14M36 36v28"/><path class="s" d="M18 47l6-7 5 5 7-9 7 8 5-4 6 5"/>',
agent='<circle class="s" cx="36" cy="36" r="9"/><circle cx="36" cy="36" r="26" stroke-dasharray="30 10.8"/><circle cx="36" cy="8" r="4"/><circle cx="12" cy="50" r="4"/><circle cx="60" cy="50" r="4"/><path d="M36 12v15M16 48l12-7M56 48l-12-7"/>',
vision='<circle cx="36" cy="36" r="19"/><path d="M17 36h38M36 17c-13 11-13 27 0 38M36 17c13 11 13 27 0 38"/><path class="s" d="M8 20V8h12M52 8h12v12M64 52v12H52M20 64H8V52"/>',
gen='<path d="M6 58 26 26l10 14 8-10 22 28z"/><path d="M26 26l2 32M36 40l-8 18M36 40l10 18M44 30l2 28"/><path class="s" d="M54 6q1 9 10 10-9 1-10 10-1-9-10-10 9-1 10-10z"/>',
rover='<path d="M14 32h42l-4 12H18z"/><path d="M26 32V16h-8v-6h16v6h-8M48 32v-8M42 22q6 6 12 0"/><path d="M18 52l10-8 8 8 14-8 4 8"/><g class="s"><circle cx="16" cy="58" r="6"/><circle cx="36" cy="58" r="6"/><circle cx="56" cy="58" r="6"/></g>',
compute='<rect x="22" y="22" width="28" height="28" rx="3"/><path d="M29 22v-8M36 22v-8M43 22v-8M29 58v-8M36 58v-8M43 58v-8M22 29h-8M22 43h-8M58 29h-8M58 43h-8"/><rect class="s" x="30" y="30" width="12" height="12"/><path class="s" d="M4 46C-2 62 24 66 46 52S76 14 62 10"/>')
P=[(m,p) for m in MODULES for p in m['papers']];P.sort(key=lambda x:-x[1][3])
S={'NP':len(P),'NTOP':sum(p[3] for _,p in P),
'MODS':''.join(f'<div class="mod"><svg viewBox="0 0 72 72" aria-hidden="true">{I[m["id"]]}</svg><div><h3>{m["name"]}</h3><small>{bi(m["en"],m["zh"])}</small></div><p>{bi(m["ien"],m["izh"])}</p><button class="go" type="button" data-m="{m["id"]}">{bi(f"{len(m["papers"])} papers, {len(m["data"])} {m.get("unit",("datasets",""))[0]}",f"{len(m["papers"])} 篇论文，{len(m["data"])} 个{m.get("unit",("","数据集"))[1]}")}</button></div>' for m in MODULES),
'CHIPS':''.join(f'<button class="chip" type="button" data-m="{m["id"]}" aria-pressed="false">{bi(m["name"][8:],m["zh"])}</button>' for m in MODULES),
'PAPERS':''.join(f'<div class="row" data-m="{m["id"]}" data-top="{p[3]}"><span class="v{" top" if p[3] else ""}">{p[2]}</span><div><a href="https://arxiv.org/abs/{p[0]}">{e(p[1])}</a><p>{bi(e(p[4]),e(p[5]))}</p></div><span class="m">{m["name"]}</span></div>' for m,p in P),
'DATA':''.join(f'<div class="row" data-m="{m["id"]}"><span>{e(d[2])}</span><div><a href="{e(d[1])}">{e(d[0])}</a><p>{bi(e(d[3]),e(d[4]))}</p></div><span class="m">{m["name"]}</span></div>' for m in MODULES for d in m['data']),
'BLOGS':''.join(f'<div class="row" data-m="{b[0]}" data-top="0"><span>{e(b[3])}</span><div><a href="{e(b[2])}">{e(b[1])}</a><p>{bi(e(b[4]),e(b[5]))}</p></div><span class="m">{next(m["name"] for m in MODULES if m["id"]==b[0])}</span></div>' for b in BLOGS),
'IDEAS':''.join(f'<article class="idea"><div><small>{bi(f"Idea {n}",f"想法 {n}")}</small><h3>{bi(e(i["en"]),e(i["zh"]))}</h3><p>{bi(e(i["qen"]),e(i["qzh"]))}</p></div><dl>'+''.join(f'<div><dt>{bi(e(a),e(z))}</dt><dd>{bi(ln(x),ln(y))}</dd></div>' for a,z,x,y in i['parts'])+'</dl></article>' for n,i in enumerate(IDEAS,1)),
'ARCH':''.join(f'<a href="{u}">{e(n)}</a>' for n,u in ARCHIVES)}
t=open('template.html').read();t=re.sub(r'\{\{(.*?)\|(.*?)\}\}',lambda m:bi(m[1],m[2]),t,flags=re.S)
t=re.sub(r'@@(\w+)@@',lambda m:str(S[m[1]]),t);open('index.html','w').write(t)
json.dump(dict(project='KosmindX',updated='2026-12-24',modules=[dict(id=m['id'],name=m['name'],en=m['en'],zh=m['zh'],papers=[dict(arxiv=p[0],title=p[1],venue=p[2],main_conference=bool(p[3]),note_en=p[4],note_zh=p[5]) for p in m['papers']],datasets=[dict(name=d[0],url=d[1],license=d[2],note_en=d[3],note_zh=d[4]) for d in m['data']]) for m in MODULES],blogs=[dict(module=b[0],title=b[1],url=b[2],source=b[3],note_en=b[4],note_zh=b[5]) for b in BLOGS],ideas=[dict(title_en=i['en'],title_zh=i['zh'],question_en=i['qen'],question_zh=i['qzh'],parts=[dict(label_en=a,label_zh=z,text_en=x,text_zh=y) for a,z,x,y in i['parts']]) for i in IDEAS],archives=[dict(name=a,url=u) for a,u in ARCHIVES]),open('resources.json','w'),ensure_ascii=False,indent=1)
L=['<p align="center"><img src="assets/logo.svg" width="180" alt="KosmindX"></p>','','# KosmindX','','AI for exploring space.','','**Website: https://kosmindx.github.io**','']
L+=['## Ideas to try','']
for n,i in enumerate(IDEAS,1): L+=[f"### {n}. {i['en']}",'',i['qen'],'']+[f'- **{a}:** {x}' for a,_,x,_ in i['parts']]+['']
for m in MODULES:
  L+=[f"## {m['name']}: {m['en']}",'','| Venue | Paper |','|---|---|']+[f"| {p[2]} | [{p[1]}](https://arxiv.org/abs/{p[0]}) |" for p in m['papers']]+['',f"| {'Tool' if 'unit' in m else 'Dataset'} | Licence | Notes |",'|---|---|---|']+[f"| [{d[0]}]({d[1]}) | {d[2]} | {d[3]} |" for d in m['data']]+['']
L+=['## Blogs and news','']+[f'- [{b[1]}]({b[2]}) ({b[3]}). {b[4]}' for b in BLOGS]+['']
L+=['## Update the site','','Edit `data.py`, then run `python3 check.py` and `python3 build.py`.','','Contact: KosmindX@gmail.com','','KosmindX is an independent project, not affiliated with NASA or any space agency.']
open('README.md','w').write('\n'.join(L)+'\n');print(S['NP'],S['NTOP'],len(t))
