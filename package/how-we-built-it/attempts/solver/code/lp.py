import numpy as np, itertools, random, sys, time, json
from scipy.optimize import linprog

def enum_paths(E,s,t,cap=40):
    adj={}
    for i,(u,v) in enumerate(E):
        adj.setdefault(u,[]).append((v,i)); adj.setdefault(v,[]).append((u,i))
    out=[]
    def dfs(u,seen,es):
        if len(out)>cap: return
        if u==t: out.append(list(es)); return
        for v,e in adj.get(u,[]):
            if not (seen>>v)&1:
                es.append(e); dfs(v,seen|(1<<v),es); es.pop()
    dfs(s,1<<s,[]); return out

class G:
    def __init__(s,E,pl,maxprof=3000):
        s.E=list(E); s.pl=list(pl); m=s.m=len(E)
        s.P=[enum_paths(E,a,b) for a,b in pl]
        n=[len(p) for p in s.P]; s.n=n
        s.ok = min(n)>0 and max(n)<=40 and n[0]*n[1]*n[2]<=maxprof
        if not s.ok: return
        s.B=[]
        for i in range(3):
            b=np.zeros((n[i],m))
            for j,p in enumerate(s.P[i]): b[j,p]=1
            s.B.append(b)
        idx=np.array(list(itertools.product(*[range(x) for x in n])))
        s.idx=idx; s.np=len(idx)
        s.stride=[n[1]*n[2],n[2],1]
        U=np.stack([s.B[i][idx[:,i]] for i in range(3)],1)  # np x 3 x m
        s.U=U; L=U.sum(1); s.L=L
        s.C=(L>0).astype(float)
        s.Phi=np.array([0,1,1.5,11/6])[L.astype(int)]
        # share coefficients for each player on each edge if that player used it
        s.S=1.0/(L[:,None,:]-U+1.0)   # np x 3 x m
        s.mine=s.S*U
    def dev(s,p,i,q):
        # cost(q)-cost(cur) coefficients
        return s.S[p,i]*s.B[i][q]-s.mine[p,i]
    def devall(s,p,i):
        return s.S[p,i][None,:]*s.B[i]-s.mine[p,i][None,:]
    def evaluate(s,c):
        cost=s.C@c; phi=s.Phi@c
        eq=np.ones(s.np,bool)
        for i in range(3):
            # for each pair of others compute costs
            oth=s.L-s.U[:,i,:]
            pc=(1.0/(oth+1.0)*c)@s.B[i].T
            cur=pc[np.arange(s.np),s.idx[:,i]]
            eq&= pc.min(1)>=cur-1e-9
        opt=cost.min(); ne=cost[eq].min()
        return ne/opt, cost, phi, eq

def lp(c,A,b,Aeq,beq,bounds):
    r=linprog(c,A_ub=np.array(A) if len(A) else None,b_ub=np.array(b) if len(A) else None,A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=bounds,method='highs')
    return r

def popos(g,N,O,lo=0.0):
    # maximize cost(N) s.t. Phi(N)<=Phi(all), cost(all)>=1, cost(O)=1
    A=np.vstack([g.Phi[N]-g.Phi, -g.C])
    b=np.concatenate([np.zeros(g.np), -np.ones(g.np)])
    r=linprog(-g.C[N],A_ub=A,b_ub=b,A_eq=g.C[O][None,:],b_eq=[1],bounds=(lo,5),method='highs')
    return (-r.fun,r.x) if r.status==0 else (0,None)

def best_dev(g,p,c,rng=None,temp=0.0):
    best=None; opts=[]
    for i in range(3):
        D=g.devall(p,i); v=D@c
        for q in np.argsort(v)[:2]:
            if q!=g.idx[p,i]: opts.append((v[q],i,int(q)))
    if not opts: return None
    opts.sort()
    if rng is not None and temp>0 and rng.random()<temp:
        return rng.choice(opts[:3])[1:]
    return opts[0][1:]

def pos_lp(g,N,O,c,choice=None,delta=1e-6,lo=1e-4,iters=12,rng=None,temp=0.0,pot=True):
    choice=dict(choice or {})
    base=[]
    for i in range(3):
        D=g.devall(N,i)
        for q in range(g.n[i]):
            if q!=g.idx[N,i]: base.append(-D[q])
    base=np.array(base).reshape(-1,g.m)
    fixed=[-g.C]
    fb=[-np.ones(g.np)]
    if pot:
        fixed.append(g.Phi[N]-g.Phi); fb.append(np.zeros(g.np))
    fixed.append(base); fb.append(np.zeros(len(base)))
    fixed=np.vstack(fixed); fb=np.concatenate(fb)
    val=g.C[N]@c
    for it in range(iters):
        cost=g.C@c
        new=[p for p in np.where(cost<val-1e-9)[0] if p!=N and p not in choice]
        for p in new:
            d=best_dev(g,p,c,rng,temp)
            if d is None: return 0,None,choice
            choice[p]=d
        if it>0 and not new: return val,c,choice
        D=np.array([g.dev(p,i,q) for p,(i,q) in choice.items()]).reshape(-1,g.m)
        A=np.vstack([fixed,D]); b=np.concatenate([fb,-delta*np.ones(len(D))])
        r=linprog(-g.C[N],A_ub=A,b_ub=b,A_eq=g.C[O][None,:],b_eq=[1],bounds=(lo,5),method='highs')
        if r.status!=0: return 0,None,choice
        c=r.x; val=-r.fun
    return 0,None,choice

TOP=[(0,1),(0,2),(0,4),(1,3),(1,4),(2,3),(3,4)]
PL=[(2,0),(3,1),(4,0)]
W0=np.array([260,450,545,456,342,92,228.]); DD=np.array([48,-768,-2098,-852,744,556,-1348.])
def seed():
    g=G(TOP,PL); c=W0+1e-4*DD; c=c/922
    r,cost,phi,eq=g.evaluate(c)
    return g,c,int(np.where(eq)[0][np.argmin(cost[eq])]),int(np.argmin(cost))

if __name__=='__main__':
    g,c,N,O=seed()
    print('seed',g.evaluate(c)[0], g.n)
    t=time.time(); v,x,ch=pos_lp(g,N,O,c,delta=0,lo=0); print('closed LP',v,'target',1451/922,time.time()-t)
    v2,x2,_=pos_lp(g,N,O,c); print('strict LP',v2,g.evaluate(x2)[0])
    print('popos',popos(g,N,O)[0])
