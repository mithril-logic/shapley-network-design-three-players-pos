#!/usr/bin/env python3
"""Exact price of stability for undirected Shapley network design. Instance JSON:
{"edges": [[u,v,"cost"],...], "players": [[s,t],...]}"""
import json, sys, itertools
from fractions import Fraction as F

def paths(adj, s, t):
    out=[]
    def dfs(u, seen, es):
        if u==t: out.append(tuple(es)); return
        for v,e in adj.get(u,[]):
            if v not in seen:
                seen.add(v); es.append(e); dfs(v,seen,es); es.pop(); seen.discard(v)
    dfs(s,{s},[]); return out

def analyse(inst):
    E=[(u,v,F(str(c))) for u,v,c in inst['edges']]
    assert all(c>0 for _,_,c in E)
    adj={}
    for i,(u,v,c) in enumerate(E):
        adj.setdefault(u,[]).append((v,i)); adj.setdefault(v,[]).append((u,i))
    P=[paths(adj,s,t) for s,t in inst['players']]
    k=len(P); C=[c for *_,c in E]
    H=[F(0)]
    for j in range(1,k+1): H.append(H[-1]+F(1,j))
    best=None; eqs=[]; pots=[]
    for prof in itertools.product(*[range(len(p)) for p in P]):
        cnt=[0]*len(E)
        for i in range(k):
            for e in P[i][prof[i]]: cnt[e]+=1
        cost=sum((C[e] for e in range(len(E)) if cnt[e]),F(0))
        pot=sum((C[e]*H[cnt[e]] for e in range(len(E)) if cnt[e]),F(0))
        if best is None or cost<best: best=cost
        pots.append((pot,cost))
        ok=True
        for i in range(k):
            cur=P[i][prof[i]]
            for e in cur: cnt[e]-=1
            pc=lambda p: sum((C[e]/(cnt[e]+1) for e in p),F(0))
            mine=pc(cur)
            dev=any(pc(q)<mine for q in P[i])
            for e in cur: cnt[e]+=1
            if dev: ok=False; break
        if ok: eqs.append((cost,prof))
    eqs.sort(); mp=min(p for p,_ in pots)
    return dict(opt=best, ne=eqs[0][0], n_eq=len(eqs), pos=eqs[0][0]/best,
                popos=min(c for p,c in pots if p==mp)/best, eq_paths=[P[i][eqs[0][1][i]] for i in range(k)])

# vertices: 0=T(t1=t3) 1=t2 2=s1 3=s2 4=s3
TOP=[(0,1),(0,2),(0,4),(1,3),(1,4),(2,3),(3,4)]
PL=[(2,0),(3,1),(4,0)]
def mk(top,cs,pl): return {"edges":[[u,v,str(c)] for (u,v),c in zip(top,cs)],"players":[list(p) for p in pl]}
DISSER=mk(TOP,[318,549,664,556,418,113,277],PL)
LAIF=mk(TOP,[2600048,4499232,5447902,4559148,3420744,920556,2278652],PL)
# Fig 2(a): 0=t1t3 1=t2 2=s1s2 3=s3
def fig2a(eps):
    return mk([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],[209+eps,396,374,374,282+eps,209+eps],[(2,0),(2,1),(3,0)])

if __name__=='__main__':
    if len(sys.argv)>1:
        r=analyse(json.load(open(sys.argv[1])))
        print({a:str(b) for a,b in r.items()}, float(r['pos']), 'beats 1451/922:', r['pos']>F(1451,922))
        sys.exit()
    r=analyse(DISSER); print('Disser', r['opt'], r['ne'], r['n_eq'], r['pos'])
    assert r['opt']==1126 and r['ne']==1769 and r['n_eq']==1
    r=analyse(LAIF); print('LAIF', r['pos'], r['n_eq']); assert r['pos']==F(7253141,4610000)
    eps=F(1,10**6); r=analyse(fig2a(eps)); print('Fig2a pos',r['pos'],'popos',float(r['popos']))
    assert r['pos']==1 and r['popos']==1144/(700+3*eps)
    # two-player 4/3 family (common sink): shared edge 1-2 cost 2, private edges 2-eps
    e=F(1,10**6)
    two=mk([(0,1),(1,2),(0,2),(1,2)],[1,2,2-e,2-e],[(0,2),(1,2)])
    r=analyse(two); print('two-player', float(r['pos'])); assert abs(r['pos']-F(4,3))<F(1,10**4)
    neg=mk([(0,1),(0,2),(2,1)],[1,5,5],[(0,1),(0,1),(0,1)])
    r=analyse(neg); print('negative', r['pos']); assert r['pos']==1
    print('CHECKER OK')
