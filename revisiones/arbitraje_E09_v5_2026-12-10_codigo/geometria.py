"""E09. Comprobaciones enteras y racionales de las cajas y del muestreo."""
from franja import F, comb, product, save, word, Counter, at, mul, lru_cache
from itertools import combinations_with_replacement

def masks(r,left,right):
    template=word((2,)*r,left,right)
    for mask in product(*(range(cap+1) for cap in template)):
        if all(x!=0 or y!=1 for x,y in zip(mask,mask[1:])):
            yield mask

def box(w,mask):
    gap=0
    shift=0
    windows=[]
    for b,flag in zip(w,mask):
        if flag==0:
            gap=max(gap,b)
            continue
        low=max(flag,gap+1)
        high=b if flag==2 else 1
        if high<low:
            return None
        if flag==2:
            windows.append(high-low+1)
        shift+=low
        gap=0
    return shift,tuple(sorted(windows,reverse=True))

@lru_cache(None)
def shape(widths):
    if not widths:
        return (1,)
    return tuple(mul(shape(widths[1:]),[1]*widths[0]))

def boxes():
    table=[]
    stats=Counter()
    for r,left,right in product((4,5),range(2),range(2)):
        ell=r-1+left+right
        states=list(masks(r,left,right))
        small=sum(m.count(2) in (2,3) for m in states)
        four=[m for m in states if m.count(2)==4 and r==5]
        assert F(small,2**ell)=={4:[F(27,2),F(45,4),F(37,4)],5:[F(105,4),F(165,8),16]}[r][left+right]
        if r==5:
            assert F(len(four),2**ell)==[6,F(11,2),5][left+right]
        for z in range(r):
            pos=left+2*z
            yes=sum(m[pos]==2 for m in four)
            no=len(four)-yes
            assert yes<=5*2**ell and 2*no<=3*2**ell
            table.append(dict(r=r,izq=left,der=right,ell=ell,indice_min=z+1,
              dos_tres=small,cuatro_resto=len(four),con_min=yes,sin_min=no))
            for u in (13,14,20):
                for extra in ((0,)*r,tuple(range(r)),tuple(2*i+1 for i in range(r))):
                    high=tuple(u+(0 if i==z else extra[i]) for i in range(r))
                    w=word(high,left,right)
                    N=sum(w)
                    if N-2*max(w)<2*u+4:
                        continue
                    stats['huéspedes_marcados']+=1
                    for mask in states:
                        item=box(w,mask)
                        if item is None:
                            continue
                        shift,lens=item
                        count=len(lens)
                        if count==r:
                            continue
                        twice=2*shift+sum(t-1 for t in lens)
                        assert twice<=N+len(w)
                        if count==4 and mask[pos]!=2:
                            assert twice>=N-ell-u+8
                        p=shape(lens)
                        for j in range((N+1)//2+2,(N+len(w))//2+1):
                            x=j-shift
                            diff=at(p,x)-2*at(p,x-1)+at(p,x-2)
                            stats['curvaturas_'+str(count)]+=1
                            if count<=1:
                                assert diff==0
                                continue
                            a,b,*tail=lens
                            rest=shape(tuple(tail))
                            assert len(rest)-1<a+b
                            assert diff==at(rest,x)+at(rest,x-a-b)-at(rest,x-a)-at(rest,x-b)
                            if count<=3:
                                assert diff<=1
                            elif mask[pos]==2:
                                assert diff<=u-1
                            else:
                                eps2=abs(2*j-twice-2)
                                assert 2*diff<=eps2<=u+7
                                stats['sin_minima']+=1
    save('cajas',table)
    print('Cajas',stats)
    for u in (13,20):
        assert F(105,4)+5*(u-1)+F(3*(u+7),4)==F(23*u+106,4)
    print('Centros: w=(1,), caja q, centro real 1, impreso',F(1+1-1,2))

def cells():
    stats=Counter()
    half=F(1,2)
    for signed in (-2,-1,1,2):
        for n in range(-100,101):
            theta=F(n,200)
            integral=signed*(half-theta)**2/2
            point=signed*max(0,-theta)
            assert point-integral==-F(signed,8)*(1-2*abs(theta))**2
            stats['nudos']+=1
    # Suma discreta de tres ventanas frente al volumen por inclusión-exclusión.
    for lengths in combinations_with_replacement(range(1,17),3):
        p=shape(lengths)
        for j,c in enumerate(p):
            x=2*j+3
            scaled=sum((-1)**sum(bits)*max(0,x-2*sum(b*w for b,w in zip(bits,lengths)))**2
                for bits in product((0,1),repeat=3))
            assert abs(8*c-scaled)<=2
            stats['coeficientes']+=1
    table=[]
    for l in (4,5,6):
        for parity in (0,1):
            for twice in range(4+parity,6+l,2):
                t=F(twice,2)
                deltas=[t-6+F(l,2)-b for b in range(l+1)]
                mean=sum(comb(l,b)*z*z for b,z in enumerate(deltas))/2**l
                assert mean==(t-6)**2+F(l,4) and mean<=F(35,2)
                assert max(map(abs,deltas))<=7
                table.append(dict(ell=l,paridad=parity,t=t,media=mean,max_abs=max(map(abs,deltas))))
    save('desplazamientos',table)
    print('Discretización',stats,len(table),max(z['media'] for z in table),max(z['max_abs'] for z in table))
if __name__=='__main__':
    boxes()
    cells()
