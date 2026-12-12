import csv,collections
def read(path):
    with open(path+'.csv') as f:
        return [{k:int(x) for k,x in r.items()} for r in csv.DictReader(f)]
R=read('rayos')
P=read('pares')
for block in (R,P):
    assert all(r['ultimo_t']==50 for r in block)
    assert len({tuple(r[i] for i in 'abcde') for r in block})==len(block)
    print('total',len(block),'perfiles',51*len(block))
for u in [None,2,3,4,5,6]:
    T=[r for r in R if u is None or u==r['u']]
    print('u,total,borde,empate,ambos,impar,cuatro iguales',u,len(T),sum(r['G_menos_S']==6 for r in T),sum(r['empate'] for r in T),sum(r['empate'] and r['G_menos_S']==6 for r in T),sum(r['paridad'] for r in T),sum(len(set(r[i] for i in 'abcde'))==2 for r in T))
for r in R:
    for j in range(4):
        ext=r['pos'] in (1,5)
        u=r['u']
        assert r['s'+str(j)]==112*u+(36 if ext else -20)-(16*u+8*ext)*(2+2*j+r['paridad'])
keys=set()
for r in R:
    m=min(r[i] for i in 'abcde' if r[i]>r['u'])
    keys.add((r['u'],tuple(r[i]-m if r[i]>r['u'] else -1 for i in 'abcde')))
assert len(keys)==len(R)
print("igualdades sigma",200*len(R),"pares",204*len(P))
print("capas",collections.Counter((r['k_menos_2S'],r['eps']) for r in P))
print("min caida",min(r['D'+str(i)]-r['D'+str(i+1)] for i in range(3) for r in P))
print("min M",min(r['M'] for r in P))
print("borde",sum(r['k_menos_2S']<=5 for r in P))
print("base 2+3",[(r['u'],r['pos'],r['paridad'],[r['s'+str(j)] for j in range(4)]) for r in [next(x for x in R if x['u']==u and x['pos']==p and x['paridad']==q) for u in [2,3] for p in [1,2] for q in [0,1]]])
