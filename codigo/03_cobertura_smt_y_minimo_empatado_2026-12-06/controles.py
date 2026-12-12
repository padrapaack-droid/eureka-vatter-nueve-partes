#!/usr/bin/env python3
"""Independent Burnside enumeration and literal profile controls."""
from collections import Counter
from itertools import permutations
from math import factorial,prod
from pathlib import Path
import csv,json,random,subprocess
BASE=Path(__file__).resolve().parent

def multiplicity_orbits(x):
 m=Counter(x).values();p=factorial(5)//prod(factorial(i) for i in m)
 q=factorial(2)//prod(factorial(i//2) for i in m) if sum(i%2 for i in m)==1 else 0
 assert (p+q)%2==0
 return p,q,(p+q)//2

def multiset_by_height(u):
 # Independent formulation: enumerate by largest A with proven cap 6u+21;
 # compute k,d after, instead of enumerating k or d first.
 s=2*u+4
 for C in range(u,6*u+22):
  for B in range(C,6*u+22):
   for A in range(B,6*u+22):
    k=s+B+C-A;d=A-B
    if k<0:continue
    if C<=u+2:
     # B <= max(C+1,ceil((s+C+7-d)/2)) iff either disjunct.
     if B<=C+1 or A+B<=s+C+8:yield 0,(u,u,C,B,A)
    elif k<=2*s+7 and B<=k+1:yield 1,(u,u,C,B,A)

def literal(h):
 w=[v for i,x in enumerate(h) for v in ([x,1] if i<4 else [x])]
 words={()}
 for x in w:words |= {p+(j,) for p in words for j in range(1,x+1)}
 c=Counter(map(sum,words));return [c[i] for i in range(sum(w)+1)]

def c_profile(h):return list(map(int,subprocess.check_output([str(BASE/'tied'),'profile',*map(str,h)],text=True).strip().split(',')))

def inverted(profile):
 ds=[b-a for a,b in zip(profile,profile[1:])];return any(x<0 and y>0 for i,x in enumerate(ds) for y in ds[i+1:])

c_rows={int(r['u']):r for r in csv.DictReader(open(BASE/'tabla.csv'))}
recount=[];expected=set();group=Counter();floor_diff=[]
for u,row in c_rows.items():
 c=Counter();s=2*u+4
 for branch,x in multiset_by_height(u):
  p,q,r=multiplicity_orbits(x);c[branch,'M']+=1;c[branch,'P']+=p;c[branch,'Q']+=q;c[branch,'R']+=r
  if u==2:
   ps=set(permutations(x));canonical={h for h in ps if h<=h[::-1]}
   assert len(ps)==p and sum(h==h[::-1] for h in ps)==q and len(canonical)==r
   assert not (expected&canonical);expected|=canonical
   C,B,A=x[2:];d=A-B;group[branch,x.count(2)]+=r
   if branch==0 and B>max(C+1,(s+C+7-d)//2):floor_diff.extend(sorted(canonical))
 assert int(row['small_multis'])==c[0,'M'] and int(row['large_multis'])==c[1,'M']
 assert int(row['small_orbits'])==c[0,'R'] and int(row['large_orbits'])==c[1,'R']
 assert int(row['ordered'])==c[0,'P']+c[1,'P'] and int(row['palindromes'])==c[0,'Q']+c[1,'Q']
 recount.append({'u':u,'small':c[0,'R'],'large':c[1,'R'],'total':c[0,'R']+c[1,'R']})
actual=[]
for r in csv.DictReader(open(BASE/'orbitas_u2.csv')):actual.append(tuple(int(r[f'h{i}']) for i in range(1,6)))
assert len(actual)==len(set(actual))==22519 and set(actual)==expected
assert len(floor_diff)==342
with open(BASE/'diferencia_suelo_no_claude.csv','w') as f:
 w=csv.writer(f);w.writerow([f'h{i}' for i in range(1,6)]);w.writerows(sorted(floor_diff))
random.seed(20261206)
controls=[(2,2,2,2,2),(2,2,2,3,3),(3,2,4,2,3),(5,5,5,5,5),(2,2,2,4,14),(2,2,9,10,3)]
for i in range(34):
 u=random.randrange(2,6);h=[u,u]+[random.randint(u,u+3) for _ in range(3)];random.shuffle(h);controls.append(tuple(h))
for h in controls:
 p=literal(h);q=c_profile(h);assert p==q,(h,p,q)
 assert q==c_profile(h[::-1]);assert not inverted(q)
assert inverted([1,3,2,4,1,0])
report={'burnside_independent':recount,'sum':sum(x['total'] for x in recount),'u2_unique_orbits':len(actual),'u2_by_branch_min_multiplicity':{f'{k[0]}_{k[1]}':v for k,v in sorted(group.items())},'floor_variant_removed':len(floor_diff),'floor_variant_count':len(actual)-len(floor_diff),'literal_controls':len(controls),'reversal_controls':len(controls),'profile_negative_control':'pass'}
(BASE/'controles.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
