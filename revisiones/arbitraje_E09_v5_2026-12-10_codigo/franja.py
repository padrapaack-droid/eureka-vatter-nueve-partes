"""E09: perfiles por primera letra factible y control exacto del déficit bajo."""
from math import comb
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
import csv
from collections import Counter

def save(name, rows):
    with open(name+'.csv','w',newline='',encoding='utf-8') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def at(p,j):
    return p[j] if 0<=j<len(p) else 0

@lru_cache(maxsize=8192)
def rank(w):
    if not w:
        return (1,)
    p=[1]+[0]*sum(w)
    last=0
    for i,b in enumerate(w):
        if b<=last:
            continue
        tail=rank(w[i+1:])
        run=0
        for j in range(last+1,b+len(tail)):
            run+=at(tail,j-last-1)-at(tail,j-b-1)
            p[j]+=run
        last=b
    return tuple(p)

def mul(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            out[i+j]+=a*b
    return out

def word(heights,left,right):
    w=[1]*left
    for j,h in enumerate(heights):
        if j:
            w.append(1)
        w.append(h)
    return tuple(w+[1]*right)

def G(n,l,j):
    return sum(comb(l,b)*comb(n+j-b-1,n-1) for b in range(min(l,j)+1))

def U(t):
    return comb(t+2,2) if t>=0 else 0

def bounds(n,l,u,h):
    e=2*G(n,l,h)-3*G(n,l,h-1)+G(n,l,h-2)
    if n==3 and h>=l:
        assert F(e,2**l)==h+2-F(l,2)
    if n==4 and h>=3:
        assert e>=8*h*h+8*h-8
    L=0
    if h==u:
        L=n*(1+l)
    if h==u+1:
        L=n*(n+l+comb(l,2)+(n-1)*l)
    return e,L,int(h==u+1)

def audit():
    stats=Counter()
    data=[]
    minima=[]
    injections=[]
    for u in range(13,21):
        for r in (4,5):
            n=r-1
            for l in range(n,n+3):
                pairs=[]
                for left,right in product(range(2),repeat=2):
                    if left+right+n!=l:
                        continue
                    for idx in range(1,r-1):
                        for high in product(range(u,u+3),repeat=n):
                            if min(high)!=u:
                                continue
                            X=word(high[:idx],left,1)
                            Y=word(high[idx:],1,right)
                            A,B=sum(X),sum(Y)
                            W=A+B
                            x,y=rank(X),rank(Y)
                            P=mul(x,y)
                            p=P[::-1]
                            Q=[]
                            for h in range(u+2):
                                corr=at(y,B-(h-A))-at(y,B-(h-A-1))+at(x,A-(h-B))-at(x,A-(h-B-1))
                                assert 0<=corr<=int(h==u+1)
                                Q.append(2*p[h]-at(p,h-1)-corr)
                            pairs.append((W,P,p,Q,idx,high,left,right))
                stats['clases_brazos']+=len(pairs)
                for h in range(u+2):
                    e,L,c=bounds(n,l,u,h)
                    expected=F(e)-2*L-c
                    assert expected>0
                    loss=max(G(n,l,h)-p[h] for W,P,p,Q,*_ in pairs)
                    assert all(0<=G(n,l,h)-p[h]<=L for W,P,p,Q,*_ in pairs)
                    real=min(Q[h]-at(Q,h-1) for W,P,p,Q,*_ in pairs)
                    assert real>=expected
                    rows=[]
                    for k in range(2*h,2*u+4):
                        before=0
                        best=None
                        for W,P,p,Q,idx,high,left,right in pairs:
                            M=W-k
                            assert M>=max(high)
                            if h==0:
                                stats['huespedes_marcados']+=1
                            stats['aristas']+=1
                            D=P[k-h]-Q[h]
                            if k-h>(W+1)//2:
                                before+=1
                                assert D>=0
                                if h:
                                    assert r==4 and 2*h<=u+1
                                    s=min(2*h,u-2)
                                    assert s+6<=min(k-h,M+h)
                                    assert P[k-h]>=P[s+6]>=G(3,l,s)>=2*G(3,l,h)>=Q[h]
                                best=D if best is None else min(best,D)
                            if 2*h+2<=k and D<0:
                                assert P[k-h-1]-Q[h+1]<0
                            if k in (2*h,2*u+3) and all(a==u for a in high):
                                host=word(high[:idx]+(M,)+high[idx:],left,right)
                                profile=rank(host)[::-1]
                                assert D==profile[M+h]-profile[M+h-1]
                                stats['contrastes_perfil_completo']+=1
                        row=dict(u=u,r=r,ell=l,h=h,k=k,E=e,cota_perdida=L,correccion=c,
                            perdida_max_real=loss,holgura_perdida=L-loss,margen_DeltaQ=expected,
                            DeltaQ_min_real=real,clases=len(pairs),previas=before,D_min_previa=best)
                        rows.append(row)
                        data.append(row)
                    margin=min(z['margen_DeltaQ'] for z in rows)
                    minima.append(dict(u=u,r=r,ell=l,h=h,k_min=rows[0]['k'],k_max=rows[-1]['k'],
                        empates=len(rows),margen=margin,DeltaQ_min_real=real,perdida_max_real=loss,
                        holgura_perdida=L-loss))
                if r==4:
                    for h in range(1,(u+1)//2+1):
                        s=min(2*h,u-2)
                        terms=[U(s-b)-2*U(h-b) for b in range(min(l,h)+1)]
                        assert min(terms)>=0
                        injections.append(dict(u=u,ell=l,h=h,s=s,a=2*h-s,J=s+6,
                            margen_G=G(3,l,s)-2*G(3,l,h),min_termino=min(terms),
                            nulos=','.join(str(b) for b,x in enumerate(terms) if x==0)))
    save('todos_k',data)
    save('minimos',minima)
    save('inyeccion',injections)
    global_rows=[]
    for u in range(13,21):
        for h in range(u+2):
            subset=[row for row in minima if row['u']==u and row['h']==h]
            opt=min(z['margen'] for z in subset)
            global_rows.append(dict(u=u,h=h,k_min=2*h,k_max=2*u+3,empates_k=2*u+4-2*h,
                 margen=opt,ramas=','.join(str(z['r'])+'/'+str(z['ell']) for z in subset if z['margen']==opt)))
    save('por_u_h',global_rows)
    print(stats,len(data),len(minima),len(global_rows))
    print('Mínimo h>=1',min((z['margen'],z['u'],z['h']) for z in minima if z['h']))
    print('Grados críticos',min((z['margen'],z['u'],z['h'],z['r'],z['ell']) for z in minima if z['h']>=z['u']))
    print('Mayor pérdida real',max(z['perdida_max_real'] for z in minima))
    print('Mínimo inyección',min(z['margen_G'] for z in injections),'términos nulos',sum(bool(z['nulos']) for z in injections))
    print('Mínimo previo',min(z['D_min_previa'] for z in data if z['previas']))
    for z in data:
        if z['u']==13 and z['r']==4 and z['k']==29 and z['h'] in (5,6,7):
            print(z)
if __name__=='__main__':
    audit()
