import itertools,sys
sys.argv=['x','0','0']
exec(open('aff.py').read().split("H=int")[0])
def MH(u,pair):
    a,b=pair
    tab={(0,1):(16*u*u+4,112*u*u-24*u+8),(0,2):(16*u*u+8*u,112*u*u+16*u-10),(0,3):(16*u*u+8*u,112*u*u+16*u-10),
         (0,4):(16*u*u+16*u+4,112*u*u+72*u+8),(1,2):(16*u*u-8*u+4,112*u*u-76*u+16),(1,3):(16*u*u,112*u*u-40*u)}
    if (a,b) in tab: return tab[(a,b)]
    return tab[(4-b,4-a)]  # inversión
ok=bad=0
for u in range(2,5):
    S=2*u+4
    for C in range(u+1,u+14):
        for B in range(C,C+10):
            for A in range(B,B+10):
                k=B+C+S-A
                if k<2*S+4: continue
                for pair in itertools.combinations(range(5),2):
                    rest=[i for i in range(5) if i not in pair]
                    for perm in set(itertools.permutations((A,B,C))):
                        al=[0]*5
                        for i in pair: al[i]=u
                        for i,x in zip(rest,perm): al[i]=x
                        N=sum(al)+4
                        Js=list(range(-(-N//2)+1,(N+9)//2+1))
                        F=ranks((al[0],1,al[1],1,al[2],1,al[3],1,al[4]))
                        M,H=MH(u,pair)
                        x,y,z=perm
                        eps=0
                        if k in (2*S+4,2*S+5):
                            if x==y==z: eps=1
                            elif y>x and y>z: eps=-1
                        for i,j in enumerate(Js):
                            pred=H-M*(2*j-N)+(eps if i==3 else 0)
                            if delta(F,j)==pred: ok+=1
                            else:
                                bad+=1
                                if bad<6: print('FALLO',al,k,j,delta(F,j),pred)
print('dos minimos: igualdades',ok,'fallos',bad)
