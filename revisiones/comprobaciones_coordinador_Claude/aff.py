import itertools,sys
def ranks(w):
    n=len(w); tot=[0]*(n+1)
    for j in range(n-1,-1,-1): tot[j]=tot[j+1]+w[j]
    T=[None]*(n+1); T[n]=[1]
    for j in range(n-1,-1,-1):
        r=[0]*(tot[j]+1); r[0]=1; seen=0
        for z in range(j,n):
            t=T[z+1]
            for v in range(seen+1,w[z]+1):
                for i,c in enumerate(t):
                    if c: r[i+v]+=c
            seen=max(seen,w[z])
        T[j]=r
    return T[0]
def brute(w):
    res=set()
    for r in range(len(w)+1):
        for idx in itertools.combinations(range(len(w)),r):
            for vals in itertools.product(*[range(1,w[i]+1) for i in idx]): res.add(vals)
    p=[0]*(sum(w)+1)
    for v in res: p[sum(v)]+=1
    return p
for w in [(2,1,3,1,2),(3,1,2,1,4,1,2),(2,1,2,1,3,1,2,1,2)]:
    assert ranks(w)==brute(w), w
print('DP == fuerza bruta en 3 controles; control (2,1,2,1,3,1,2,1,2):',ranks((2,1,2,1,3,1,2,1,2)))
def delta(F,j): return F[j]-(F[j-1] if j>=1 else 0)
H=int(sys.argv[1]); TMAX=int(sys.argv[2])
rays=0; eq=0; bad=0
for u in range(2,5):
    S=u+4
    quads=[q for q in itertools.combinations_with_replacement(range(u+1,H+1),4)]
    for q in quads:
        D,C,B,A=q  # ascending
        G=B+C+D-A
        if G<S+6: continue
        for p in range(5):
            for perm in set(itertools.permutations(q)):
                al=list(perm); al.insert(p,u)
                N=sum(al)+4
                assert N==A+B+C+D+S
                Js=[j for j in range(-(-N//2)+1,(N+9)//2+1)]
                assert len(Js)==4
                F0=ranks((al[0],1,al[1],1,al[2],1,al[3],1,al[4]))
                rays+=1
                for t in range(1,TMAX+1):
                    at=[x+t if i!=p else x for i,x in enumerate(al)]
                    Ft=ranks((at[0],1,at[1],1,at[2],1,at[3],1,at[4]))
                    for j in Js:
                        d=2*j-N
                        sig=(112*u+36-(16*u+8)*d) if p in (0,4) else (112*u-20-16*u*d)
                        if delta(Ft,j+2*t)-delta(F0,j)==t*sig: eq+=1
                        else:
                            bad+=1
                            if bad<5: print('FALLO',al,t,j,delta(Ft,j+2*t)-delta(F0,j),t*sig)
print('rayos',rays,'igualdades',eq,'fallos',bad)
# control negativo de E01: W=(2,1,3,1,3,1,3,1,3) fuera de hipótesis
al=[2,3,3,3,3]; N=sum(al)+4; Js=[j for j in range(-(-N//2)+1,(N+9)//2+1)]
for t in range(3):
    at=[al[0]]+[x+t for x in al[1:]]
    Ft=ranks((at[0],1,at[1],1,at[2],1,at[3],1,at[4]))
    print('ctl t',t,[delta(Ft,j+2*t) for j in Js])
