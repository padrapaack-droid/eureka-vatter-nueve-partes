"""Ataque directo a §2.2 para rayos en la frontera G=S+6.
Cada nodo representa todos los valores permitidos de un monomio trasladado.
"""
from itertools import product
from collections import Counter
import csv
def test(h):
    u,D,C,B,A=sorted(h)
    S=u+4
    N=sum(h)+4
    j=(N+1)//2+1
    assert B+C+D-A==S+6 and j==A+S+4 and j+3==B+C+D+1
    w=[x for pair in zip(h,[1]*5) for x in pair][:-1]
    for mask in range(512):
        mx,lo,hi,b=0,0,0,0
        grow=[]
        for i,x in enumerate(w):
            if not (mask>>i)&1:
                mx=max(mx,x)
                continue
            if mx>=x:break
            if x>u and mx<=u:grow.append((mx+1,x+1))
            else:
                b+=int(mx>u)
                lo+=mx+1
                hi+=x
            mx=0
        else:
            p=len(grow)
            for ends in product([0,1],repeat=p):
                c=b+sum(ends)
                shift=sum(lr[idx] for lr,idx in zip(grow,ends))
                a,z=lo+shift,hi+shift
                if c<=1:
                    assert z<=A+S+p<=j
                    if p<2:assert z+1<j
                    margin['bajo']=min(margin['bajo'],j-z)
                    counts['c<=1']+=1
                elif c>=3:
                    assert a>=B+C+D+3>j+3
                    margin['alto']=min(margin['alto'],a-j-3)
                    counts['c>=3']+=1
                else:
                    counts['c=2']+=1
                    counts['cruce c=2']+=int(a<=j+3 and z>=j)
                    counts['c=2 con p<2']+=int(p<2)
                    if a<=j+3 and z>=j and p<2:counts['cruce c=2 con p<2']+=1
                    # Extremos relativos constantes en t, incluidos deltas.
                    for t in (1,50):
                        assert (j+2*t-(a+c*t),j+3+2*t-(z+c*t))==(j-a,j+3-z)
                counts['total']+=1
chosen={}
with open('rayos.csv') as f:
    for row in csv.DictReader(f):
        if row['G_menos_S']!='6':continue
        h=tuple(int(row[i]) for i in 'abcde')
        # Un ejemplo por u y orden débil espacial entre las cuatro grandes
        key=(min(h),tuple(sorted(set(h)).index(x) for x in h))
        if key not in chosen or sum(h)>sum(chosen[key]):chosen[key]=h
counts=Counter()
margin={'bajo':1000,'alto':1000}
for h in chosen.values():test(h)
print(len(chosen),'anclas de frontera')
print(counts)
print(margin)
print('OK')
