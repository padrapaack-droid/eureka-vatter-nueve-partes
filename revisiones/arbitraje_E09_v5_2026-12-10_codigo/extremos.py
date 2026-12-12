"""Sección 4 de la prueba consolidada de siete partes."""
from franja import at, mul, rank, product, Counter, save
def unimodal(p):
    j=p.index(max(p))
    return all(x<=y for x,y in zip(p,p[1:j+1])) and all(x>=y for x,y in zip(p[j:],p[j+1:]))

def check():
    stats=Counter()
    rows={(0,2,2):(4,4),(0,3,3):(5,7),(1,2,2):(9,5),
          (1,2,3):(6,9),(1,3,3):(11,11),(1,4,4):(12,15)}
    actual={k:[] for k in rows}
    exceptions=[]
    for e,a,d in product(range(2),range(2,26),range(2,26)):
        X=(1,a,1)
        Y=(1,d)+(1,)*e
        u=min(a,d)
        s=rank(Y)[::-1]
        p=mul(rank(X)[::-1],s)
        L=[b-at(p,j-1) for j,b in enumerate(p)]
        assert min(L[:4])>=0 and max(L[a+d:])<=0
        assert all(L[i]<=L[i-1] for i in range(5,a+d))
        for i,x in enumerate(L):
            U=at(s,i)+2*at(s,i-1)+at(s,i-2)
            V=2*at(s,i-a)+at(s,i-a-1)+at(s,i-a-3)
            assert x==U-V
            stats['pendientes']+=1
        special=(e,a,d)==(1,2,2)
        if not special:
            for h in range(1,(u+3+e)//2+1):
                assert 2*L[h]>=L[h-1]
                if h>=u:
                    key=(e,u,h)
                    assert L[h]>=rows[key][0] and L[h-1]<=rows[key][1]
                    actual[key].append((L[h],L[h-1]))
        for M in range(2,sum(X)+sum(Y)+3):
            w=X+(M,)+Y
            forward=rank(w)
            assert unimodal(forward)
            stats['auxiliares']+=1
            if M>=max(a,d):
                k=sum(X)+sum(Y)-M
                profile=forward[::-1]
                ds=[]
                for h in range(k//2+1):
                    assert h<min(sum(X),sum(Y))
                    D=profile[M+h]-profile[M+h-1]
                    assert D==p[M+h]-2*p[h]+at(p,h-1)
                    ds.append(D)
                    stats['aristas']+=1
                if special and k>=0:
                    exceptions.append((k,ds))
    observed=[]
    for key,pairs in actual.items():
        observed.append(dict(e=key[0],u=key[1],h=key[2],minimo=min(x for x,y in pairs),
            maximo_anterior=max(y for x,y in pairs),casos=len(pairs)))
    save('seis_filas',observed)
    print(observed)
    print('Excepción',sorted(exceptions))
    assert sorted(exceptions)==list(enumerate([[-1],[0],[3,-9],[8,-6],[10,-1,-15],[12,1,-10],[11,3,-8,-5]]))
    for a,b,c in product(range(2,11),repeat=3):
        X=(1,a,1,b,1,c)
        for B in range(max(a,b,c),16):
            for w in [X,X+(1,),X[1:]+(1,),X[1:]]:
                core=rank(w)
                assert unimodal(core)
                assert rank(w+(B,))==(1,)+tuple(mul(core,[1]*B))
                assert rank(w+(B,1))==(1,1)+tuple(mul(core,[2]*(B-1)+[1]))
                assert unimodal(rank(w+(B,))) and unimodal(rank(w+(B,1)))
                stats['adjunciones']+=2
    print(stats)
if __name__=='__main__':
    check()
