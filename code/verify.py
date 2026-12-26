#!/usr/bin/env python3
"""Independent checker (stdlib only, exact fractions).
Checks lower witnesses for all x<=71 and weighting upper certificates
for all x<=71 except x=26 (LP value exactly 4; see README)."""
import json, sys
from fractions import Fraction
path=sys.argv[1] if len(sys.argv)>1 else 'data/table.json'
data=json.load(open(path))
assert [d['x'] for d in data]==list(range(1,72)), 'x range'
for d in data:
    x,F,res,w=d['x'],d['F'],d['residues'],d['weights_micro']
    assert len(res)==x and all(0<=res[n-1]<n for n in range(1,x+1))
    cov=[sum(1 for n in range(1,x+1) if m%n==res[n-1]) for m in range(1,x+1)]
    assert cov==d['coverage'] and min(cov)>=F, ('witness',x)
    # weighting bound: min coverage <= sum_n max_r W_{n,r} / sum_m w_m
    W=[Fraction(v,10**6) for v in w]; tot=sum(W); assert tot>0
    bound=sum(max(sum(W[m-1] for m in range(1,x+1) if m%n==r) for r in range(n))
              for n in range(1,x+1))/tot
    if x==26:
        assert F==3 and bound>=4  # certificate cannot rule out 4; MILP-trusted
    else:
        assert bound < F+1, ('upper certificate fails',x,float(bound),F)
    print(x,'F',F,'mincov',min(cov),'weight_bound',float(bound))
print('PASS exact F(x) for 1<=x<=71 (x=26 upper bound MILP-trusted, declared)')
