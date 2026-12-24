"""python3 check.py: compare paper titles with arXiv and test every link"""
import json,re,urllib.request
import xml.etree.ElementTree as T
from concurrent.futures import ThreadPoolExecutor
from data import MODULES,ARCHIVES,BLOGS
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'dataset-check/1.0'}),timeout=25)
def link(u):
  a=re.sub(r'zenodo.org/records/(\d+)',r'zenodo.org/api/records/\1',u).replace('zenodo.org/communities/mars-bench/records','zenodo.org/api/communities/mars-bench')
  try: return u,get(a).status
  except Exception as e: return u,str(e)
def titles():
  P={p[0]:p for m in MODULES for p in m['papers']};N={'a':'http://www.w3.org/2005/Atom','x':'http://arxiv.org/schemas/atom'};n=lambda s:re.sub(r'\W+','',s).lower()
  r=T.fromstring(get('https://export.arxiv.org/api/query?max_results=99&id_list='+','.join(P)).read());ok=0
  for e in r.findall('a:entry',N):
    i=re.sub(r'v\d+$','',e.find('a:id',N).text.split('/')[-1]);c=e.find('x:comment',N);c=c.text if c is not None else ''
    p=P[i];good=n(e.find('a:title',N).text)==n(p[1]);conf=p[2].split()[0]
    v=(not p[3]) or conf.lower() in c.lower() or (conf=='NeurIPS' and 'neural information' in c.lower());ok+=good and v
    if not(good and v): print('CHECK',i,e.find('a:title',N).text,'|',c)
  print('papers',ok,'/',len(P))
if __name__=='__main__':
  us=[d[1] for m in MODULES for d in m['data']]+[a[1] for a in ARCHIVES]+[b[2] for b in BLOGS]
  with ThreadPoolExecutor(9) as p:
    t=p.submit(titles);R=list(p.map(link,us));t.result()
  print('links',sum(s==200 for _,s in R),'/',len(R),[r for r in R if r[1]!=200])
