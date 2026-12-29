import sys, os, json, time, random, itertools
import numpy as np
sys.path.insert(0,os.path.dirname(__file__))
from lp import *

def norm(E,pl):
    return tuple(sorted(tuple(sorted(e)) for e in E)), tuple(sorted(tuple(sorted(p)) for p in pl))

def valid(E,pl):
    deg={}
    for u,v in E:
        if u==v: return False
        deg[u]=deg.get(u,0)+1; deg[v]=deg.get(v,0)+1
    if len(set(tuple(sorted(e)) for e in E))<len(E): return False
    if any(d<2 for d in deg.values()): return False
    if any(a==b or a not in deg or b not in deg for a,b in pl): return False
    return True

def tree_profs(g):
    # acyclic profiles: number of edges = V-comp; approximate via union-find
    out=[]; cache={}
    for p in range(g.np):
        key=g.C[p].tobytes()
        if key not in cache:
            par={}
            def f(x):
                while par.setdefault(x,x)!=x: x=par[x]
                return x
            ok=True
            for e in np.nonzero(g.C[p])[0]:
                a,b=f(g.E[e][0]),f(g.E[e][1])
                if a==b: ok=False;break
                par[a]=b
            cache[key]=ok
        if cache[key]: out.append(p)
    return out

def improve(g,N,O,c,rng,tries=6):
    v,x,ch=pos_lp(g,N,O,c)
    for t in range(tries):
        base=x if x is not None else c
        ch2=dict(ch) if x is not None else {}
        if ch2:
            for p in rng.sample(list(ch2),max(1,len(ch2)//6)):
                d=best_dev(g,p,base,rng,1.0); ch2[p]=d
            v2,x2,ch3=pos_lp(g,N,O,base,ch2)
        else:
            v2,x2,ch3=pos_lp(g,N,O,c,rng=rng,temp=0.3)
        if v2>v+1e-7: v,x,ch=v2,x2,ch3
    return v,x

def from_costs(g,c,rng,tries=3):
    r,cost,phi,eq=g.evaluate(c)
    O=int(np.argmin(cost)); N=int(np.argmin(phi))
    c=c/cost[O]
    best=(0,None,N,O)
    cands=[N]+[int(p) for p in np.where(eq)[0] if p!=N][:1]
    for n in cands:
        if n==O: continue
        v,x=improve(g,n,O,c,rng,tries)
        if v>best[0]: best=(v,x,n,O)
    return best

def scratch(g,rng,k=4,tries=2):
    T=tree_profs(g)
    Os=[p for p in T if (g.L[p]==3).any()]
    if not Os: return (0,None,0,0),0
    pairs=[]
    for _ in range(60):
        O=rng.choice(Os); N=rng.choice(T)
        if N==O: continue
        # prefer little overlap and low sharing in N
        ov=(g.C[N]*g.C[O]).sum(); sh=(g.L[N]-g.C[N]).sum()
        pairs.append((ov+sh+rng.random(),N,O))
    pairs.sort()
    res=[]; bp=0
    for _,N,O in pairs[:k]:
        v,x=popos(g,N,O)
        bp=max(bp,v)
        if v>1.575: res.append((v,N,O,x))
    best=(0,None,0,0)
    for v,N,O,x in res:
        # nudge toward destabilising
        cc=x.copy()
        vv,xx=improve(g,N,O,cc,rng,tries)
        if vv>best[0]: best=(vv,xx,N,O)
    return best,bp

def mutate(E,c,pl,rng):
    E=list(E); c=list(c); pl=[list(p) for p in pl]
    V=sorted({u for e in E for u in e}); es={tuple(sorted(e)) for e in E}
    kind=rng.choice(['add','add','sub','split','split','move','del','steiner','rewire'])
    nv=max(V)+1
    if kind=='add':
        miss=[e for e in itertools.combinations(V,2) if e not in es]
        if not miss: return None
        E.append(rng.choice(miss)); c.append(rng.uniform(0.2,1.2))
    elif kind=='del':
        i=rng.randrange(len(E)); E.pop(i); c.pop(i)
    elif kind=='sub':
        i=rng.randrange(len(E)); u,v=E[i]; w=c[i]; f=rng.uniform(0.2,0.8)
        E[i]=(u,nv); c[i]=w*f; E.append((nv,v)); c.append(w*(1-f))
        o=[x for x in V if x not in (u,v)]
        if rng.random()<0.7: E.append((nv,rng.choice(o))); c.append(rng.uniform(0.2,1.0))
        else:
            j=rng.randrange(3); pl[j][rng.randrange(2)]=nv
    elif kind=='split':
        terms=[(j,s) for j in range(3) for s in range(2)]
        j,s=rng.choice(terms); u=pl[j][s]
        nb=[(i,(a if b==u else b)) for i,(a,b) in enumerate(E) if u in (a,b)]
        pl[j][s]=nv
        E.append((u,nv)); c.append(rng.uniform(0.01,0.3))
        for i,w in nb:
            r=rng.random()
            if r<0.4: E[i]=(nv,w)
            elif r<0.7: E.append((nv,w)); c.append(c[i]*rng.uniform(0.9,1.5))
    elif kind=='move':
        j=rng.randrange(3); pl[j][rng.randrange(2)]=rng.choice(V)
    elif kind=='steiner':
        for w in rng.sample(V,3): E.append((nv,w)); c.append(rng.uniform(0.2,0.8))
    elif kind=='rewire':
        i=rng.randrange(len(E)); u,v=E[i]
        o=[x for x in V if x not in (u,v)]
        E[i]=(u,rng.choice(o)) if rng.random()<.5 else (rng.choice(o),v)
    pl=[tuple(p) for p in pl]
    if not valid(E,pl) or len({u for e in E for u in e})>7: return None
    return E,np.array(c),pl,kind

def rec(g,v,x,N,O):
    return dict(val=v,E=[list(map(int,e)) for e in g.E],c=[float(a) for a in x],pl=[list(map(int,p)) for p in g.pl],N=int(N),O=int(O))

def main():
    mode,sd,T,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
    rng=random.Random(sd); t0=time.time()
    g,c,N,O=seed(); v,x,_=pos_lp(g,N,O,c)
    pool=[(v,g.E,x,g.pl)]
    if mode=='fig2a':
        E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; cc=np.array([209,396,374,374,282,209.])/700; pl=[(2,0),(2,1),(3,0)]
        pool=[(1.0,E,cc,pl)]
    seen=set(); stats={}; best=None; n=0; last=0
    while time.time()-t0<T:
        pv,E,c,pl=rng.choice(pool[:8]) if rng.random()<0.8 else rng.choice(pool)
        m=mutate(E,c,pl,rng)
        if m is None: continue
        E2,c2,pl2,kind=m
        key=norm(E2,pl2)
        if key in seen and rng.random()<0.8: continue
        seen.add(key)
        g2=G(E2,pl2,maxprof=1500)
        if not g2.ok: continue
        n+=1
        val,x2,N2,O2=from_costs(g2,c2,rng,2)
        if val<1.5 and (mode=='fig2a' or rng.random()<0.25):
            (v3,x3,N3,O3),bp=scratch(g2,rng,3,1)
            if v3>val: val,x2,N2,O2=v3,x3,N3,O3
        st=stats.setdefault(kind,[0,0.0]); st[0]+=1; st[1]=max(st[1],float(val))
        if x2 is not None:
            if best is None or val>best['val']+1e-9:
                best=rec(g2,float(val),x2,N2,O2); best['kind']=kind
                print(f'{time.time()-t0:.0f}s n={n} best={val:.7f} {kind} {best}',flush=True)
            if val>1.45 or (mode=='fig2a' and val>1.3):
                if not any(abs(val-q[0])<1e-6 for q in pool):
                    pool.append((val,g2.E,x2,g2.pl)); pool.sort(key=lambda z:-z[0]); pool=pool[:30]
        if time.time()-last>30:
            last=time.time(); json.dump(dict(n=n,stats=stats,best=best),open(out,'w'))
    json.dump(dict(n=n,stats=stats,best=best,done=True),open(out,'w'))
    print('DONE',n,stats,flush=True)
main()
