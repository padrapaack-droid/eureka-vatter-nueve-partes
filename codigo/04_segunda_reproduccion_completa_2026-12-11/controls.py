#!/usr/bin/env python3
"""Independent literal word enumerator and sigma controls (not used by certificate)."""
import subprocess, random, json
from pathlib import Path
rng=random.Random(20261211)
cli=str(Path(__file__).with_name('profile_cli'))
def oracle(w):
 words={()}
 for h in w:
  old=list(words)
  for v in range(1,h+1):
   words.update(word+(v,) for word in old)
 counts=[0]*(sum(w)+1)
 for word in words: counts[sum(word)]+=1
 return counts

def calc(w):
 return [int(z) for z in subprocess.check_output([cli,*map(str,w)],text=True).strip().split(',')]
# In 60 small random hosts, literal distinct-subcomposition counts compare exactly.
for j in range(160):
 w=[rng.randint(1,4) if j%7 else rng.randint(1,6) for _ in range(9)]
 z=oracle(w);y=calc(w)
 assert z==y,(w,z,y)
# One exact historical witness, with profile from Claude.
h=[2,1,2,1,3,1,2,1,2]
assert calc(h)==[1,1,2,4,7,13,23,41,64,94,121,117,79,35,9,1]
# Full direct t=1,2,5 checks for separate legal rays across the range u=2..12.
checked=0;boundary=0;ties=0
for u in range(2,13):
 for m in range(30):
  x=[u]+[rng.randint(u+1,u+14) for _ in range(4)]
  x.sort()
  A,B,C,D=sorted(x[1:],reverse=True)
  S=u+4
  if B+C+D-A<S+6:
   # Put the four large values in a legal ray while retaining the min.
   x=sorted([u]+[rng.randint(u+1,u+5) for _ in range(4)])
   A,B,C,D=sorted(x[1:],reverse=True)
   while B+C+D-A<S+6:
    x[1:]=[z+1 for z in x[1:]]
    A,B,C,D=sorted(x[1:],reverse=True)
  rng.shuffle(x)
  w=[]
  for v in x:w.extend([v,1])
  w.pop()
  z0=calc(w)
  N=sum(w);j0=(N+1)//2+1
  d0=[z0[j0+k]-z0[j0+k-1] for k in range(4)]
  p=x.index(u)
  base=112*u+(36 if p in (0,4) else -20)
  slope=16*u+(8 if p in (0,4) else 0)
  sig=[base-slope*(2*(j0+k)-N) for k in range(4)]
  for t in (1,2,5):
   xt=[v+(t if v>u else 0) for v in x]
   wt=[]
   for v in xt:wt.extend([v,1])
   wt.pop()
   zi=calc(wt)
   jt=j0+2*t
   dif=[zi[jt+k]-zi[jt+k-1] for k in range(4)]
   assert dif==[a+t*b for a,b in zip(d0,sig)],(w,t,d0,sig,dif)
   checked+=4
  boundary+= B+C+D-A==S+6
  ties+=len(set(x[1:]))<4
# Negative guard: dropping G>=S+6 must detect loss of affinity.
negative_w=[2,1,3,1,3,1,3,1,3]
negative=[]
for t in (0,1,2):
 wt=[v+(t if j%2==0 and v>2 else 0) for j,v in enumerate(negative_w)]
 F=calc(wt); N=sum(wt); j0=(N+1)//2+1
 negative.append([F[j0+j]-F[j0+j-1] for j in range(4)])
negative_second=[negative[2][j]-2*negative[1][j]+negative[0][j] for j in range(4)]
assert any(v!=0 for v in negative_second)
out={'literal_profiles':160,'historical_witness':1,'sigma_direct_equalities':checked,'legal_rays':330,'at_G_equals_S_plus_6':boundary,'tied_highs':ties,'mismatch':0,'seed':20261211,'negative_guard_witness':negative_w,'negative_second_difference':negative_second}
print(json.dumps(out,ensure_ascii=False,indent=2))
