"""Haalt de gebouwen rond molen De Twee Vrienden (3DBAG, lod 2.2) naar lokaal/buurt_3dbag.json."""
import json,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
R=os.path.dirname(os.path.abspath(__file__))
def haal(b):
    u='https://api.3dbag.nl/collections/pand/items?bbox=%d,%d,%d,%d&limit=100'%b; uit={}
    while u:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'building-model-script/1.0'}),timeout=60))
        if 'metadata' not in d: print('geen metadata',b,list(d),len(d.get('features',[]))); break
        t=d['metadata']['transform']
        for f in d['features']:
            v=[[c*s+o for c,s,o in zip(p,t['scale'],t['translate'])] for p in f['vertices']]
            for i,o in f['CityObjects'].items():
                for g in o.get('geometry',[]):
                    if str(g['lod'])=='2.2': uit[i]=dict(id=i,v=v,b=g['boundaries'],sem=g['semantics'])
        u=next((l['href'] for l in d['links'] if l['rel']=='next'),None)
    return uit
vak=[(x,y,x+110,y+110) for x in range(79731,80031,100) for y in range(388167,388467,100)]; A={}
with ThreadPoolExecutor(4) as p:
    for u in p.map(haal,vak): A.update(u)
json.dump(list(A.values()),open(R+'/lokaal/buurt_3dbag.json','w')); print(len(A),'gebouwdelen')
