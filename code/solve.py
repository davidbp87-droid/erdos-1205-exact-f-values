#!/usr/bin/env python3
"""Exact F(x) for x=1..71 for Erdos problem 1205.
Lower bound: MILP (SciPy/HiGHS) witness residues.
Upper bound: LP-dual weighting certificate (except x=26, where LP value is
exactly 4 and the upper bound F(26)<=3 rests on the MILP optimum)."""
import json, time
import numpy as np
from scipy.optimize import milp, linprog, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def witness(x):
    index={}
    for n in range(1,x+1):
        for r in range(n): index[(n,r)]=len(index)
    N=len(index)+1; ti=N-1
    A=lil_matrix((2*x,N)); lb=[]; ub=[]
    for n in range(1,x+1):
        for r in range(n): A[n-1,index[(n,r)]]=1
    lb+=[1]*x; ub+=[1]*x
    for m in range(1,x+1):
        for n in range(1,x+1): A[x+m-1,index[(n,m%n)]]=1
        A[x+m-1,ti]=-1
    lb+=[0]*x; ub+=[np.inf]*x
    c=np.zeros(N); c[ti]=-1
    res=milp(c,integrality=np.ones(N),
             bounds=Bounds(np.zeros(N),np.concatenate([np.ones(N-1),[x]])),
             constraints=LinearConstraint(A.tocsr(),lb,ub),
             options={'time_limit':120,'mip_rel_gap':0})
    assert res.status==0, (x,res.status,res.message)
    F=int(round(-res.fun)); residues=[]
    for n in range(1,x+1):
        r=max(range(n), key=lambda r: res.x[index[(n,r)]])
        assert res.x[index[(n,r)]]>0.5
        residues.append(r)
    cov=[sum(1 for n in range(1,x+1) if m%n==residues[n-1]) for m in range(1,x+1)]
    assert min(cov)>=F
    return F,residues,cov

def weights(x):
    # variables w_1..w_x, u_1..u_x ; min sum u s.t. u_n>=sum_{m=r mod n} w_m, sum w=1
    N=2*x
    rows=[]
    for n in range(1,x+1):
        for r in range(n):
            row=np.zeros(N); row[x+n-1]=-1
            for m in range(1,x+1):
                if m%n==r: row[m-1]=1
            rows.append(row)
    Aub=np.array(rows); bub=np.zeros(len(rows))
    Aeq=np.zeros((1,N)); Aeq[0,:x]=1
    c=np.concatenate([np.zeros(x),np.ones(x)])
    res=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=np.ones(1),
                bounds=[(0,None)]*N,method='highs')
    assert res.success, res.message
    w=[int(round(v*10**6)) for v in res.x[:x]]
    return float(res.fun), w  # w in units of 1e-6

def main():
    out=[]
    for x in range(1,72):
        t0=time.time(); F,residues,cov=witness(x); lp,w=weights(x)
        out.append(dict(x=x,F=F,residues=residues,coverage=cov,
                        lp_value=lp,weights_micro=w,
                        milp_seconds=round(time.time()-t0,3)))
        print(x,F,'lp',round(lp,6),flush=True)
    with open('data/table.json','w') as f: json.dump(out,f,indent=1)
    with open('data/table.csv','w') as f:
        f.write('x,F,lp_value\n')
        for d in out: f.write(f"{d['x']},{d['F']},{d['lp_value']:.6f}\n")
if __name__=='__main__': main()
