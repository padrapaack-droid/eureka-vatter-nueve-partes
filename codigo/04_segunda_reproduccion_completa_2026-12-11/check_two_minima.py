#!/usr/bin/env python3
"""Independent spot check of optional two-equal-minima formula, away from border corrections."""
import itertools, subprocess, json
from pathlib import Path
exe=Path(__file__).with_name('profile_cli')
def poly(w):return [int(x) for x in subprocess.check_output([str(exe),*map(str,w)],text=True).strip().split(',')]
# Pair representatives under reversal.
par=[(0,1),(0,2),(0,3),(0,4),(1,2),(1,3)]
def param(u,pair):
 i,j=pair
 if (i,j)==(0,1):return 16*u*u+4,112*u*u-24*u+8
 if (i,j) in ((0,2),(0,3)):return 16*u*u+8*u,112*u*u+16*u-10
 if (i,j)==(0,4):return 16*u*u+16*u+4,112*u*u+72*u+8
 if (i,j)==(1,2):return 16*u*u-8*u+4,112*u*u-76*u+16
 if (i,j)==(1,3):return 16*u*u,112*u*u-40*u
 raise ValueError(pair)
n=0;bad=[];min_delta=999
for u in (2,3,6,12,15):
 S=2*u+4
 for pair in par:
  M,H=param(u,pair)
  for extra in (0,1,3):
   C=S+8+extra; B=C+2; A=B+3
   # k = S+B+C-A = S+C-3 >= 2S+6 when C>=S+9
   if S+B+C-A<2*S+6:continue
   for hi in sorted(set(itertools.permutations((A,B,C)))):
    w5=[];it=iter(hi)
    for i in range(5):w5.append(u if i in pair else next(it))
    w=[]
    for q in w5:w.extend((q,1))
    w.pop()
    coeff=poly(w);N=sum(w);j0=(N+1)//2+1
    for k in range(4):
     j=j0+k; delta=2*j-N; actual=coeff[j]-coeff[j-1];expect=H-M*delta
     n+=1
     if actual!=expect:bad.append([u,pair,extra,hi,w5,k,delta,actual,expect])
print(json.dumps({'exact_equalities':n,'mismatches':len(bad),'sample_fails':bad[:2],'u_values':[2,3,6,12,15],'boundary_correction_tested':False},ensure_ascii=False,indent=2))
assert not bad
