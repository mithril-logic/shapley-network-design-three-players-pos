import sys,os,json
sys.path.insert(0,os.path.dirname(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(__file__),'../../..'))
from checker import analyse
d=json.load(open('best_exact.json'))
for i,e in enumerate(d['edges']):
    x={"edges":d['edges'][:i]+d['edges'][i+1:],"players":d['players']}
    r=analyse(x); print(e,r['pos'],float(r['pos']),r['n_eq'])
    if i==8: json.dump(x,open('pruned.json','w'),indent=1)
