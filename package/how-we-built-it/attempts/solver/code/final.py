import sys,os,json,glob
sys.path.insert(0,os.path.dirname(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(__file__),'../../..'))
import numpy as np
from fractions import Fraction as F
from lp import *
from checker import analyse
cands=[]
for f in ['cand1.json','canon2.json']+glob.glob('../campaign/*.json'):
    d=json.load(open(f)); d=d.get('best',d)
    if d: cands.append((d['val'],f,d))
cands.sort(key=lambda z:-z[0])
for v,f,_ in cands: print(f,v)
_,f,d=cands[0]; json.dump(d,open('best.json','w'))
g=G([tuple(e) for e in d['E']],[tuple(p) for p in d['pl']],maxprof=20000)
c=np.array(d['c']); N,O=d['N'],d['O']
v,x,ch=pos_lp(g,N,O,c,delta=0,lo=0); print('closed LP',v,F(v).limit_denominator(100000))
for delta,S in ((2e-5,10**6),(5e-5,10**6),(1e-4,10**6),(3e-4,10**5)):
    v,x,_=pos_lp(g,N,O,c,ch,delta=delta)
    if x is None: continue
    inst={"edges":[[u,w,str(max(1,round(a*S)))] for (u,w),a in zip(g.E,x)],"players":[list(p) for p in g.pl]}
    r=analyse(inst); print(delta,S,r['pos'],float(r['pos']),r['n_eq'])
    if float(r['pos'])>v-1e-4:
        json.dump(inst,open('best_exact.json','w'),indent=1); print(inst); break
