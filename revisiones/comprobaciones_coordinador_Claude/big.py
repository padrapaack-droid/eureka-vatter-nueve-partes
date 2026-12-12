import random,sys
sys.argv=['x','0','0']
exec(open('aff.py').read().split("H=int")[0])
random.seed(1211); ok=bad=0
for _ in range(60):
    u=random.randint(2,7); S=u+4
    while True:
        q=sorted(random.randint(u+1,u+15) for _ in range(4)); D,C,B,A=q
        if B+C+D-A>=S+6: break
    p=random.randint(0,4); perm=q[:]; random.shuffle(perm); al=perm[:p]+[u]+perm[p:]
    N=sum(al)+4; Js=list(range(-(-N//2)+1,(N+9)//2+1))
    F0=ranks((al[0],1,al[1],1,al[2],1,al[3],1,al[4]))
    t=random.choice([10,25,40])
    at=[x+t if i!=p else x for i,x in enumerate(al)]
    Ft=ranks((at[0],1,at[1],1,at[2],1,at[3],1,at[4]))
    for j in Js:
        d=2*j-N; sig=(112*u+36-(16*u+8)*d) if p in (0,4) else (112*u-20-16*u*d)
        if delta(Ft,j+2*t)-delta(F0,j)==t*sig: ok+=1
        else: bad+=1
print('aleatorio u=2..7, t en {10,25,40}: igualdades',ok,'fallos',bad)
