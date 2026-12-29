import sys,os,json
sys.path.insert(0,os.path.dirname(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(__file__),'../../..'))
import numpy as np
from fractions import Fraction as F
from lp import *
from checker import analyse
d=json.load(open(sys.argv[1])); out=sys.argv[2]
g=G([tuple(e) for e in d['E']],[tuple(p) for p in d['pl']],maxprof=20000)
c=np.array(d['c']); N,O=d['N'],d['O']
print('N',[(g.E[e],int(g.L[N,e])) for e in range(g.m) if g.L[N,e]])
print('O',[(g.E[e],int(g.L[O,e])) for e in range(g.m) if g.L[O,e]])
print('closed',pos_lp(g,N,O,c,delta=0,lo=0)[0],'popos',popos(g,N,O)[0])
for delta in (1e-3,3e-4,1e-4,3e-5):
    v,x,ch=pos_lp(g,N,O,c,delta=delta)
    if x is None: continue
    S=int(10/delta)
    ints=[max(1,round(a*S)) for a in x]
    inst={"edges":[[u,w,str(k)] for (u,w),k in zip(g.E,ints)],"players":[list(p) for p in g.pl]}
    r=analyse(inst)
    print(delta,v,r['pos'],float(r['pos']),'n_eq',r['n_eq'],r['pos']>F(1451,922))
    if r['pos']>F(1451,922):
        json.dump(inst,open(out,'w')); print(inst); break
