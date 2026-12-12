# Barrido exhaustivo: W=(a,1,b,1,c,1,d,1,e) con 2 <= a..e <= H. Comprueba unimodalidad del perfil de rangos.
import itertools,sys
sys.argv=[sys.argv[0]]+(sys.argv[1:] or ['9'])
H=int(sys.argv[1])
src=open(__file__.replace('unimodal_barrido.py','aff.py')).read().split("for w in [")[0]
exec(src)
def unimodal(f):
    i=0;n=len(f)-1
    while i<n and f[i+1]>=f[i]: i+=1
    while i<n and f[i+1]<=f[i]: i+=1
    return i==n
n=bad=0
for h in itertools.product(range(2,H+1),repeat=5):
    if h[::-1]<h: continue   # inversión: el perfil es el mismo
    F=ranks((h[0],1,h[1],1,h[2],1,h[3],1,h[4])); n+=1
    if not unimodal(F):
        bad+=1; print('NO UNIMODAL',h,F)
print('composiciones (módulo inversión) con partes altas 2..%d:'%H,n,'no unimodales:',bad)
