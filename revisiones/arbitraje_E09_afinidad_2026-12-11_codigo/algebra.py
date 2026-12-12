"""Demostración algebraica finita para u simbólico. No usa la tabla para generar las sumas."""
import itertools as it
import sympy as sy
u,d=sy.symbols("u delta",integer=True)
def value(x):
    return (0,1,u)[x]
def total(pos,omit):
    # tipo 0 vacío, 1 uno, 2 u, 3 grande. Para u>=2 el orden es exacto.
    w=[3 if i not in pos else 2 for i in range(1,6)]
    w=[x for pair in zip(w,[1]*5) for x in pair][:-1]
    if omit:
        w=w[:len(w)-1-w[::-1].index(3)]
    n=W=0
    for mask in it.product((0,1),repeat=len(w)-w.count(3)):
        itmask=iter(mask)
        m=0
        count=1
        weight=0
        for cap in w:
            if cap==3:
                weight+=1+value(m)
                m=0
            elif not next(itmask):
                m=max(cap,m)
            elif cap<=m:
                count=0
                break
            else:
                # intervalo pequeño [1+value(m),value(cap)]. El doble
                # de su media es la suma de extremos, sin usar flotantes.
                count*=value(cap)-value(m)
                weight+=1+value(m)+value(cap)
                m=0
        n+=count
        W+=count*weight
    return sy.expand(n),sy.expand(W)
for size in [1,2]:
    for pos in it.combinations(range(1,6),size):
        n,W=total(pos,False)
        q=total(pos,True)[0]
        H=sy.expand(W+(1-size*u-4)*n-q)
        print(pos,'M/C4 =',n,' W =',W,' Q/C3 =',q,' H =',H)
        if size==1:
            ext=pos[0] in [1,5]
            assert (n,H)==((16*u+8,112*u+36) if ext else (16*u,112*u-20))
        else:
            a,b=min(pos,(6-pos[1],6-pos[0]))
            table={12:(4,8-24*u),13:(8*u,16*u-10),14:(8*u,16*u-10),15:(16*u+4,72*u+8),23:(4-8*u,16-76*u),24:(0,-40*u)}
            l,r=table[10*a+b]
            assert (n,H)==(16*u**2+l,112*u**2+r)
# 13 órdenes débiles, codificados con rangos consecutivos desde 0
orders=0
for x,y,z in it.product(range(3),repeat=3):
    if set([x,y,z])!=set(range(max(x,y,z)+1)): continue
    E=(z>=max(x,y))-(y>x and y>=z)-(z>y and z>=x)
    assert E==(x==y==z)-(y>max(x,z))
    print(x,y,z,'eps',E)
    orders+=1
assert orders==13
# Relaciones lineales de los términos de mayor dimensión
j,e,t,P,L,s,S=sy.symbols("j e t P L s S")
U=sy.symbols("U:4")
Lr=sy.symbols("L:4")
e=s+sum(Lr)
tri=lambda a:(a+1)*(a+2)/2
expr=sy.expand(tri(j-e+2*t)-sum(tri(j-e-U[i]-1+Lr[i]+t) for i in range(4)))
assert expr.coeff(t,2)==0
assert sy.expand(expr.coeff(t)-sum(Lr)-2*s-1+S+(2*j-sum(U)-S))==0
e=s+sum(Lr[:3])
f=sy.expand(j-e+3*t+1-sum(j-e-U[i]-1+Lr[i]+t+1 for i in range(3)))
assert sy.expand(f-sum(Lr[:3])-2*s-1+S+(2*j-sum(U[:3])-S))==0
# recuento condicionado del anexo
print("orbitas condicionales",4*sum(6+32*(n-1)+30*(n-1)*(n-2)//2 for n in range(10,31,2)))
print('OK')
