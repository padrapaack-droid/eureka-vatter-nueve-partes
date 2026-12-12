#!/usr/bin/env python3
"""Independent exact enumeration of greedy-box state overcounts and rational margins.
No code copied from E01's verifier; state language: high 0/1/2, existing ones 0/1; forbid 0->1.
"""
from fractions import Fraction as F
from itertools import product
import json

def count_states(r,ext):
    kinds=([1] if ext>=1 else []) + sum(([2,1] for _ in range(r-1)),[]) + [2]+([1] if ext==2 else [])
    n_ones=kinds.count(1)
    allcounts={j:0 for j in range(r+1)}
    ones_at={j:[0,0] for j in range(r)}
    for states in product(*[range(3) if k==2 else range(2) for k in kinds]):
        if any(s==0 and t==1 for s,t in zip(states,states[1:])): continue
        n=sum(k==2 and st==2 for k,st in zip(kinds,states))
        allcounts[n]+=1
        if r==5 and n==4:
            h=-1
            for k,st in zip(kinds,states):
                if k==2:
                    h+=1
                    ones_at[h][int(st!=2)]+=1
    total23=(allcounts[2]+allcounts[3])/2**n_ones
    row={'r':r,'exterior_ones':ext,'ell':n_ones,
         'h2':allcounts[2],'h3':allcounts[3], 'h4':allcounts[4],
         'normalized_2or3':total23}
    if r==5:
        row['normalized_4']=allcounts[4]/2**n_ones
        row['by_min']=[{'selected':F(x[0],2**n_ones).__str__(), 'omitted':F(x[1],2**n_ones).__str__()} for x in ones_at.values()]
        assert max(x[0] for x in ones_at.values())<=5*2**n_ones
        assert max(x[1] for x in ones_at.values())<=F(3,2)*2**n_ones
    return row

rows=[count_states(r,ex) for r in (4,5) for ex in (0,1,2)]
assert [F(str(z['normalized_2or3'])) for z in rows]==[F(27,2),F(45,4),F(37,4),F(105,4),F(165,8),F(16)]
assert [F(str(z['normalized_4'])) for z in rows[3:]]==[F(6),F(11,2),F(5)]

u=13;v=u-1
residual=F(23*u+106,4)
margin4=2*v-F(47,2)
ideal_yless=v*v+v-F(3,4)
margin_yless=ideal_yless-F(107,2)-residual
ideal_far=v*v+v-F(1,2)
margin_far=ideal_far-F(179,4)-residual
small=[]
for a,bound in [(F(3,2),6),(F(1),10),(F(1,2),14),(F(0),19)]:
    ideal=(v-a)**2
    margin=ideal-bound-residual
    small.append({'a':str(a),'ideal':str(ideal),'error_bound':bound,'margin':str(margin)})
assert margin4==F(1,2)
assert margin_yless==F(1,2)
assert margin_far==F(19,2)
assert [F(v['margin']) for v in small]==[F(3),F(39,4),F(17),F(95,4)]
# exact average displacement with ell up to 6, t=j-N/2 in [2,(r+ell)/2]
for ell in (4,5,6):
    for twice_t in range(4,5+ell+1):
        t=F(twice_t,2)
        avg=sum(F(__import__('math').comb(ell,b),2**ell)*(t-6+F(ell,2)-b)**2 for b in range(ell+1))
        formula=(t-6)**2+F(ell,4)
        assert avg==formula
        assert avg<=F(35,2)
output={'box_rows':rows,'u13':{'residual':str(residual),'four_highs_margin':str(margin4),
'five_highs_y_less_s_margin':str(margin_yless),'five_highs_far_margin':str(margin_far),'five_highs_near_cases':small},
'quadrature_bound':'each coefficient <= 1/4 for arbitrary knot offsets, so four-coefficient difference <= 1'}
with open('/mnt/data/e01_dec05/box_analytic_exact.json','w') as f:json.dump(output,f,ensure_ascii=False,indent=2)
print(json.dumps({'normalized_2or3':[r['normalized_2or3'] for r in rows],
'normalized_4':[r['normalized_4'] for r in rows[3:]],'margins':[str(margin4),str(margin_yless),str(margin_far)],'near':[x['margin'] for x in small]},ensure_ascii=False))
