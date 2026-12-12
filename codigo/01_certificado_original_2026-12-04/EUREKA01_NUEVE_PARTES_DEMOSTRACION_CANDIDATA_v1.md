# Eureka 01 · Nueve partes alternantes: candidata completa de demostración
Versión 1.0, 4 de diciembre de 2026. **Pendiente de revisión independiente.**

**Enunciado.** Para cualesquiera cinco enteros \(a,b,c,d,e\ge2\), el ideal principal de `(a,1,b,1,c,1,d,1,e)` en el orden de subpalabras generalizadas es unimodal por rangos. Se cuentan palabras distintas, no incrustaciones; el rango es la suma de las partes. La unimodalidad es débil. Se admiten empates y máximos interiores o exteriores, sin cota de tamaño ni de déficit. No se reivindica prioridad ni se pretende resolver la conjetura general.

**Cierre propuesto.** Si la menor de las cinco altas es al menos 13, se aplica el [umbral analítico](#umbral-13). Si está entre 2 y 12, la [reducción afín](#reduccion-afin) y los [recortes](#recortes) dejan 78.833.501 representantes módulo inversión, incluidos 70.374.339 rayos comprobados para todo parámetro entero no negativo. El 149 acota los representantes, no las partes del enunciado. La verificación no utiliza Z3. El caso de siete partes incluido como antecedente es analítico y recibió dictamen favorable de Kimi para las secciones 2 y 4; no se presupone que eso valide la extensión de nueve partes.

**Orden para la auditoría.** (1) Localización de cuatro diferencias y reducción de rayos, en particular los empates y la cobertura del recorte a déficit fijo. (2) Umbral 13, en especial la cota discreta que cierra con margen 1/2. (3) Código y recuento por órbitas: aritmética exacta, signos estrictos y cobertura completa. Separar las objeciones a una premisa citada de las objeciones a la prueba nueva. La base ya revisada no se vuelve a enviar como pregunta de auditoría.

**Para reproducir:** extraer el ZIP, ejecutar `sha256sum -c SHA256SUMS`, seguido de `node verificar.js` (todos los mínimos) o `node verificar.js 2` (solo un mínimo). El verificador no requiere bibliotecas externas. `replay.json` contiene la salida completa ordenada por mínimo. El contraste opcional `python3 contraste_rayos.py` evalúa algunos puntos adicionales del rayo con enteros Python; no sustituye al lema de traslación. Las notas históricas se incluyen solo por las cotas y lemas que se reutilizan; sus antiguos estados de ejecución no describen el estado actual.

**Premisas públicas:** [Zhang–Zhang v2, §2](https://arxiv.org/html/2611.28619v2) (descomposición por máximo, desigualdad del punto medio y ventanas uniformes); [Vatter, v4](https://arxiv.org/abs/2602.16355v4) (contexto y referencias de la base de siete partes).

---

## Certificado definitivo del resto finito (candidato)

Candidata de prueba asistida por ordenador del 2026-12-04 para el anfitrión `(a,1,b,1,c,1,d,1,e)` con las cinco altas ≥2. Los respaldos matemáticos son el umbral analítico 13 y la reducción afín a representantes de alta máxima ≤149 para mínimos u de 2 a 12. Se ha completado el barrido de todos esos mínimos con la misma implementación, sin inversión de signo. La prueba y el código están pendientes de revisión independiente. El enunciado se refiere a esta forma alternante con cuatro unos separadores. [Umbral analítico 13](#umbral-13) · [Reducción afín](#reduccion-afin)

## Resultados

| Mínimo u | Déficit bajo | Rayos afines | Mínimo empatado | Representantes |
|---:|---:|---:|---:|---:|
| 2 | 168.057 | 497.120 | 22.519 | 687.696 |
| 3 | 222.573 | 875.225 | 35.528 | 1.133.326 |
| 4 | 285.430 | 1.424.124 | 52.785 | 1.762.339 |
| 5 | 357.454 | 2.186.023 | 74.888 | 2.618.365 |
| 6 | 439.661 | 3.207.424 | 102.439 | 3.749.524 |
| 7 | 533.393 | 4.539.177 | 136.036 | 5.208.606 |
| 8 | 640.170 | 6.236.420 | 176.281 | 7.052.871 |
| 9 | 761.850 | 8.358.647 | 223.772 | 9.344.269 |
| 10 | 900.100 | 10.969.989 | 279.111 | 12.149.200 |
| 11 | 1.056.360 | 14.139.518 | 342.896 | 15.538.774 |
| 12 | 1.232.130 | 17.940.672 | 415.729 | 19.588.531 |
| **Total** | **6.597.178** | **70.374.339** | **1.861.984** | **78.833.501** |

Se evaluaron 315.334.004 diferencias centrales de los representantes y 145.812 valores de contraste, para 315.479.816 evaluaciones registradas. Para 19.265 representantes se compararon las cuatro diferencias con la recurrencia densa independiente por la derecha. Entre ellos, 17.188 rayos se cotejaron además en el primer paso del parámetro. El verificador de intersección se contrastó también con un barrido directo de 56.875 casos sintéticos de pendientes no crecientes, incluidos casos con inversión.

El recuento por órbitas de inversión coincide en los once mínimos. Para cada rayo se verifican todos los valores enteros no negativos del parámetro con intersecciones exactas de intervalos de signo. Los recuentos de rayos son recuentos de representantes y no dependen de detener el parámetro en un valor máximo.

## Reproducción y orden de revisión

1. Revisar la localización de las cuatro diferencias y la traslación de cuatro altas de la reducción afín. Para el mínimo empatado y el borde de la traslación se usa el recorte de dos y tres partes, que incluye el recorte a déficit fijo. [Reducción con dos menores fijadas](#recortes)
2. Contrastar el umbral analítico 13. Sus dependencias incluyen la identidad de pico y la desigualdad del punto medio de Zhang–Zhang, la sección 4 previamente revisada y las cotas base de los paquetes 34/25 y 23. La cota más ajustada en el lado interior del soporte supera el resto por 1/2 para u=13. [Preprint](https://arxiv.org/pdf/2611.28619v2) · [Paquete 34/25](#base-analitica) · [Paquete 23](#franja-baja)
3. Ejecutar el bloque guardado como `verificar.js` con Node.js, sin dependencias externas. `node verificar.js` recorre los once mínimos. `node verificar.js 8 9` comprueba solo esos mínimos. Para reproducción independiente puede usarse la recurrencia densa del bloque y recalcular la pendiente evaluando cada rayo tanto en t=0 como en t=1. El primer paso solo se usa para establecer o contrastar la pendiente, como dicta el lema de traslación.
4. Verificar de forma independiente que cada multiconjunto produce exactamente (P+Q)/2 representantes, donde P=5!/∏m_i! es el número de permutaciones y Q es el de palíndromos. Q vale 2!/∏floor(m_i/2)! si hay exactamente una multiplicidad impar. En otro caso Q=0. Este recuento da la tabla anterior sin depender de las órbitas generadas en el verificador. [Código de recuento](#umbral-13)

El verificador evalúa el numerador disperso de los ideales de sufijos y la recurrencia de colocación voraz por la izquierda. Guarda las permutaciones módulo inversión por patrón de empates y traduce sus máscaras de coeficientes a índices del multiconjunto ordenado. Así calcula las sumas sobre subconjuntos una sola vez por multiconjunto. Las tablas de binomios enteros y los acumulados permanecen por debajo de 2^53. Los cocientes de las comparaciones de signo tienen numerador de valor absoluto muy inferior a 2^52. Si el cociente no es entero, su distancia a cualquier entero es al menos el recíproco del denominador, mayor que el máximo error de redondeo de la división en este rango. Los suelos y techos calculados son por tanto exactos. El índice de tabla es siempre menor que 410. [Más detalle de la evaluación dispersa](#implementacion)


---

<a id="umbral-13"></a>

## Eureka 01 · Umbral 13 y representantes hasta 149

Candidata del 2026-12-04 para revisión independiente. Para cuatro o cinco altas alternantes, con un 1 opcional en cada extremo, basta que el mínimo u sea al menos 13. Se admiten cualquier orden, máximo arbitrariamente grande y empates. Con el recorte de mínimo fijo, la familia original de nueve posiciones se reduce a u=2,…,12 y representantes con alta máxima 149. Los once mínimos tienen certificado ejecutado; véase el cuadro principal.

Se usan la localización, la base de tres altas sin Chen, la eliminación de máximos extremos y las fórmulas del término principal de los umbrales anteriores. Este documento demuestra las mejoras en la franja baja, el conteo del resto y el control discreto del término principal. [Paquete de umbral 34/25](#base-analitica) · [Paquete de umbral 23](#franja-baja) · [Reducción afín](#reduccion-afin)

## 1. Franja baja k≤2u+3

Se reutiliza la identidad de pico con máximo interior. Sea r=4 o 5, n=r−1, ℓ el número total de unos, G=(1+q)^ℓ/(1−q)^n y E=(2−q)(1−q)G. Las cuentas de déficit del paquete 23 dan pérdidas máximas n(1+ℓ) en u y n[n+ℓ+binom(ℓ,2)+(n−1)ℓ] en u+1. La corrección de brazo cuesta a lo sumo 1 en ese último grado. Para r=4 y j≥ℓ, E_j=2^ℓ(j+2−ℓ/2). Comparando cada ℓ con su pérdida, para ℓ=3,4,5 los umbrales de E_(u+1) son 91,127,169 y se superan ya en u=13. También se supera la pérdida en E_u. Para r=5, use E_j≥8j²+8j−8 y ℓ=4,5,6. Así Q crece para h≤floor(k/2).

Cuando k−h≤ceil(W/2), con W el peso de los brazos, P_(k−h) no crece por el perfil hereditario etiquetado. Antes de esa mitad, el argumento del paquete 23 para h=0 y para r=5 no cambia. Para r=4 y h≥1 con k−h>ceil(W/2) se tiene h≤floor((u+1)/2), pues W≥3u+3. Tome s=min(2h,u−2) y J=s+6. Entonces J≤min(k−h,M+h): J≤u+4 para el primer índice, y J≤2h+6≤u+h para el segundo. Contando pares con tres letras altas a partir de 2 se tiene P_J≥G_s. Se comprueba G_s≥2G_h término a término en el sumatorio por los unos originales. Escriba U_t=binom(t+2,2), t=h−b≥0 y a=2h−s. Si a=0, compare U_(2t+b) con 2U_t. Para t=0 el primer índice es h≥1. Si a>0, entonces a≤3 y h≥6. Cuando b≥a el índice 2t+b−a es al menos 2t y el caso t=0 tiene h−a≥3. Cuando b<a, las pérdidas 1,2,3 en el índice 2t están cubiertas por t≥3,5,7, respectivamente: pérdida 3 solo ocurre para a=3,b=0, lo que fuerza h=(u+1)/2≥7. Esto justifica P_J≥Q_h. La reflexión del perfil de los brazos y los signos exteriores dan la unimodalidad en la franja baja. [Pico y reflexión del punto medio](https://arxiv.org/pdf/2611.28619v2#page=4) · [Argumento previo](#franja-baja)

## 2. Cajas del resto con transición 0 a 1 prohibida

La segunda diferencia de una caja con dos o tres letras altas es ≤1. Con una o ninguna, su soporte queda antes de j−2 para la franja de déficit alto, como antes. Para contar las demás cajas, asigna a cada alta un estado 0 (omitida), 1 (seleccionada como 1) o 2 (seleccionada como alta), y a cada 1 original los estados 0,1. Una posición seleccionada como 1 no puede aparecer inmediatamente después de una omitida, porque la parte saltada anterior ya elevaría su mínimo voraz a 2. Ignorar las demás condiciones de factibilidad solo aumenta el recuento. El estado inicial es seleccionado. El recorrido exacto de los estados, dividido por 2^ℓ, da:

| Altas | Unos exteriores | Cajas con 2 o 3 altas | Cajas con 4 altas y una omitida |
|---|---:|---:|---:|
| 4 | 0 | 13,5 | fuera del resto |
| 4 | 1 | 11,25 | fuera del resto |
| 4 | 2 | 9,25 | fuera del resto |
| 5 | 0 | 26,25 | 6 |
| 5 | 1 | 20,625 | 5,5 |
| 5 | 2 | 16 | 5 |

Para cinco altas, al distinguir una posición mínima, las cajas con cuatro altas que usan la mínima son ≤5·2^ℓ. Las que no la usan son ≤1,5·2^ℓ. Para verificar ambos datos, cada alta no puesta en estado 2 puede estar omitida o seleccionada como 1. Si se omite, el 1 que sigue, si existe, debe omitirse. Si se selecciona como 1, el 1 que precede, si existe, debe seleccionarse. Cada posición da una unidad normalizada, con media unidad adicional en un extremo que carece del 1 exterior correspondiente. Las cajas que usan la mínima tienen segunda diferencia ≤u−1 por el trapezoide residual. Las que omiten la mínima tienen segunda diferencia ≤(u+7)/2 por el desplazamiento del centro, como en la prueba anterior. Por tanto Δ²R/2^ℓ≤13,5 para cuatro y ≤(23u+106)/4 para cinco. [Cotas por caja](#base-analitica)

## 3. Cinco altas con déficit alto

Escriba v=u−1, λ_i las ventanas ordenadas, x=(λ₁−λ₂)/2, y=(λ₁+λ₂)/2, s=(λ₃+λ₄+λ₅)/2 y V la convolución continua de las tres ventanas menores. Sea g′=2(s−x)≥2v−3. La expresión ideal de Δ²A/2^ℓ es 2(V(y)−V(x)). Para cada elección de b unos originales, el desplazamiento común de sus cuatro argumentos es δ=(j−N/2)−6+ℓ/2−b. En la ventana de segundas diferencias, |δ|≤7 y su cuadrado medio es ≤17,5.

**Error de discretización.** El coeficiente residual discreto es una suma de puntos medios de un trapezoide con longitudes enteras. Los nudos de ese trapezoide y las muestras son enteros. Cada celda que contiene un salto J de pendiente en su punto medio aporta error firmado −J/8. Las demás son exactas. La secuencia de saltos es +1,−1,−1,+1, combinando los nudos coincidentes. En un tramo contiguo la suma de saltos tiene valor absoluto ≤2. El error por coeficiente es así ≤1/4, y cuatro coeficientes añaden a lo sumo 1. Para el desplazamiento, V″=T′(z+λ₃/2)−T′(z−λ₃/2) casi en todas partes, con T el trapezoide de las dos ventanas menores. De −2≤V″≤1, usando simetría y z≥0 para la cota superior, sale un coste máximo de 3δ² para la diferencia de las dos parejas.

**Si y<s.** Sea d=s−y, con 1/2≤d≤v/2. Como s−x≥v+d, la fórmula de inclusión–exclusión en el intervalo de profundidad v+d da V(x)−V(y)≥v²/2+vd−3d²/2. En ese intervalo los términos dobles todavía no entran. Por concavidad en d y v≥12, el margen doble es ≥v²+v−3/4. Añadiendo el error 3·17,5+1=53,5 y el resto, se obtiene un límite estrictamente negativo desde v=12, donde el margen restante es 1/2.

**Si y≥s y s−x≥v+1/2.** La inclusión–exclusión a profundidad v+1/2 y la monotonía de V dan 2V(x)≥v²+v−1/2. La pareja de y tiene a lo sumo un término positivo y este vale a lo sumo δ²/2 por la cola de la convolución. En vez de 3δ², el coste en conjunto es ≤(5/2)δ², y después de discretizar es ≤44,75. Con el resto, el límite es negativo para v≥12.

**Si y≥s y s−x=v−a con a=3/2,1,1/2,0.** Aquí 2V(x)=(2v−2a)²/4, y y−s=λ₂−(s−x)≥a. Sea z=|δ|. La pareja de y cuesta a lo sumo (z−a)_+²/2. Al variar x hacia la punta, la segunda derivada de V es 1 durante todo el desplazamiento, ya que el punto sigue en la cola y v−a−z>0. Al variar x hacia el interior, es 1 durante al menos los primeros a grados y luego es ≥−2. Integrando,
`V(x+z)+V(x−z)−2V(x)≥z²−(3/2)(z−a)_+²`.
Por tanto el error total antes de discretizar es ≤2(z−a)_+²−z². Para 0≤z≤7, use (z−a)_+²≤(1−a/7)²z². Promediando y sumando 1 para discretizar, los errores se acotan por 6,10,14,19 respectivamente. Con Δ²R/2^ℓ≤(23u+106)/4, los cuatro límites son negativos ya para v=12 y decrecen con v. Estos casos y los dos anteriores agotan g′ entero ≥2v−3.

## 4. Cuatro altas y cierre

Para cuatro altas en déficit alto, el margen previo da Δ²A/2^ℓ≤−2v+10. Con el nuevo resto ≤13,5, se obtiene Δ²F<0 para v≥12. Esto concluye en ambos tamaños cuando hay un máximo global interior. Si solo hay máximos en un extremo, se retira una parte máxima junto con su 1 exterior si lo hay, preservando unimodalidad por las identidades revisadas. Para cuatro altas se baja a la base de tres y para cinco al caso de cuatro. Eliminación revisada (dictamen interno)

## 5. Control exacto y tamaño de la campaña

La recurrencia dispersa y la suma directa de cajas coincidieron en 5.444 diferencias de 1.360 huéspedes, con 1.926 curvaturas contrastadas. Los casos incluyen las cuatro opciones de unos exteriores, ambas posiciones del soporte continuo y tamaños con máximos mayores que 10²⁰. El código solo contrasta la demostración. Ningún barrido de u=4,…,12 se incluye como evidencia verificada.

La reducción afín deja máximo 9·12+41=149 para u≤12. Las clases por inversión se contaron de forma independiente con el promedio de permutaciones de cada multiconjunto y sus puntos fijos por inversión. Los totales reproducen 687.696 y 1.133.326 en los certificados ya ejecutados de u=2,3. Para u=4,…,12 quedan **77.012.479** representantes, de los cuales **69.001.994** son rayos afines. La tabla completa por mínimo se genera con el segundo bloque. Es un conteo de la campaña, no un resultado de signos.

```javascript
function rankNumerator(w) {
  function add(p,e,c) {
    const v=(p.get(e)??0n)+c;
    if(v===0n)p.delete(e);else p.set(e,v);
  }
  function shiftBinomial(target, source, shift, power, scale) {
    let c=scale;
    for(let i=0;i<=power;i++){
      for(const [e,v] of source)add(target,e+shift+BigInt(i),c*v);
      if(i<power)c=-c*BigInt(power-i)/BigInt(i+1);
    }
  }
  const tails=Array(w.length+1);
  tails[w.length]={m:0,n:new Map([[0n,1n]])};
  for(let i=w.length-1;i>=0;i--){
    const m=tails[i+1].m+Number(w[i]>1n),n=new Map();
    shiftBinomial(n,tails[w.length].n,0n,m,1n);
    let r=0n;
    for(let j=i;j<w.length;j++){
      const cap=w[j];
      if(cap<=r)continue;
      const child=tails[j+1],power=m-child.m;
      if(cap===r+1n)shiftBinomial(n,child.n,cap,power,1n);
      else {
        shiftBinomial(n,child.n,r+1n,power-1,1n);
        shiftBinomial(n,child.n,cap+1n,power-1,-1n);
      }
      r=cap;
    }
    tails[i]={m,n};
  }
  return tails[0];
}

function rankDifferenceRuns(w) {
  const N=w.reduce((a,b)=>a+b,0n),{m,n}=rankNumerator(w);
  if(!m)return {runs:N?[[0n,0n,1],[1n,N,0]]:[[0n,0n,1]],knots:0,evaluations:0};
  return differenceRuns(n,N,m-2);
}

function differenceRuns(n,N,degree) {
  const terms=[...n].sort(([a],[b])=>a<b?-1:a>b?1:0);
  const runs=[];
  let evaluations=0;
  let knots=0;
  function push(out,lo,hi,s) {
    if(lo>hi)return;
    const last=out.at(-1);
    if(last&&last[1]+1n===lo&&last[2]===s)last[1]=hi;
    else out.push([lo,hi,s]);
  }
  function choose(n,k){
    let c=1n;
    for(let i=1;i<=k;i++)c=c*(n-BigInt(i-1))/BigInt(i);
    return c;
  }
  function first(lo,hi,pred) {
    let a=lo,b=hi+1n;
    while(a<b){
      const mid=(a+b)/2n;
      if(pred(mid))b=mid;else a=mid+1n;
    }
    return a;
  }
  const sign=v=>v<0n?-1:v>0n?1:0;
  const active=[];
  function value(j,d) {
    evaluations++;
    let t=0n;
    for(const [e,c] of active)t+=c*choose(j-e+BigInt(d),d);
    return t;
  }
  function interval(lo,hi,d) {
    const out=[];
    const x=value(lo,d);
    push(out,lo,lo,sign(x));
    if(lo===hi)return out;
    if(!d){push(out,lo+1n,hi,sign(x));return out;}
    for(const [l,r,s] of interval(lo+1n,hi,d-1)){
      if(!s){push(out,l,r,sign(value(l,d)));continue;}
      const orientation=BigInt(s);
      const a=first(l,r,j=>orientation*value(j,d)>=0n);
      const b=first(a,r,j=>orientation*value(j,d)>0n);
      push(out,l,a-1n,-s);
      push(out,a,b-1n,0);
      push(out,b,r,s);
    }
    return out;
  }
  if(degree<0){
    // With m=1, (1-q)F equals the sparse numerator itself.
    let low=0n;
    for(const [e,c] of terms){
      if(e>N)break;
      push(runs,low,e-1n,0);push(runs,e,e,sign(c));low=e+1n;
      knots++;
    }
    push(runs,low,N,0);
    return {runs,knots,evaluations};
  }
  let start=0n;
  for(let i=0;i<terms.length&&start<=N;i++){
    const [e,c]=terms[i];
    if(start<e)push(runs,start,e-1n<N?e-1n:N,0);
    if(e>N){start=N+1n;break;}
    active.push([e,c]);knots++;
    const next=terms[i+1]?.[0]??(N+1n), end=next-1n<N?next-1n:N;
    for(const [lo,hi,s] of interval(e,end,degree))push(runs,lo,hi,s);
    start=end+1n;
  }
  if(start<=N)push(runs,start,N,0);
  return {runs,knots,evaluations};
}

console.log((() => {

const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
function choose(n,k){if(n<0n)return 0n;let c=1n;for(let i=1;i<=k;i++)c=c*(n-BigInt(i-1))/BigInt(i);return c}
function coef(n,j,d){let out=0n;for(const [e,c] of n) if(j>=e)out+=c*choose(j-e+BigInt(d),d);return out}
function boxes(w) {
  const B=[];
  function rec(i, shift, lens, high) {
    B.push({shift,lens,high});
    let lower=1n;
    for(let p=i;p<w.length;p++){
      if(lower<=w[p]){
        if(lower===1n)rec(p+1,shift+1n,lens,high);
        const lo=lower>2n?lower:2n;
        if(lo<=w[p])rec(p+1,shift+lo,[...lens,w[p]-lo+1n],high+1);
      }
      if(w[p]>=lower)lower=w[p]+1n;
    }
  }
  rec(0,0n,[],0);
  return B;
}
function boxDiff(b,j,k){
  const d=b.lens.length-k-1;
  let p=0n;
  function sub(i,e,s){
    if(i===b.lens.length){
      const t=j-b.shift-e;
      if(d>=0)p+=s*choose(t+BigInt(d),d)*(t>=0n?1n:0n);
      else if(d===-1)p+=s*(t===0n?1n:0n);
      else if(d===-2)p+=s*(t===0n?1n:t===1n?-1n:0n);
      else p+=s*(t===0n?1n:t===1n?-2n:t===2n?1n:0n);
      return;
    }
    sub(i+1,e,s);sub(i+1,e+b.lens[i],-s);
  }
  sub(0,0n,1n);return p;
}
let seed=23;
function rand(b){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%b}
const tally={hosts:0,signs:0,curvatures:0,boxes:0,large:0,interior:0,exterior:0,insideSupport:0,outsideSupport:0};
for(const m of [4,5])for(let i=0;i<680;i++){
  const u=BigInt(13+(i%4)), H=[u]; 
  for(let h=1;h<m-1;h++)H.push(u+BigInt(rand(130))*(i%4===0?10n**31n:1n));
  const sum=H.reduce((a,b)=>a+b,0n), top=H.reduce((a,b)=>a>b?a:b,0n);
  const a=BigInt(i%2),b=BigInt((i>>1)%2), l=BigInt(m-1)+a+b;
  const limit=2n*u+3n;
  const delta=BigInt(rand(5))-2n;
  H.push(i%5===0?10n**40n+sum:i%5===1?top:i%5===2?sum+l-limit+delta:i%5===3?top+BigInt(rand(9)):u);
  if(i>=320){
    for(let z=1;z<H.length;z++)H[z]=u+BigInt(i%4===0?0:rand(6));
    if(i%4===0)H[2]=u+1n;
  }
  if(i>=400){
    const v=u-1n;
    for(let z=0;z<m-1;z++)H[z]=u;
    let g;
    if(m===4)g=2n*v-BigInt(i%2);
    else g=i%8<=4?2n*v-3n+BigInt(i%8):2n*v+1n+BigInt(rand(Number(v-1n)));
    H[m-1]=BigInt(m-1)*v-g+1n;
    if(H[m-1]<u)H[m-1]=u;
  }
  for(let z=H.length-1;z>0;z--){const y=rand(z+1);[H[z],H[y]]=[H[y],H[z]]}
  const maxima=[...H].sort((a,b)=>a>b?-1:a<b?1:0), M=maxima[0];
  const w=[];
  if(a)w.push(1n);
  for(const high of H){if(w.length&&w.at(-1)!==1n)w.push(1n);w.push(high)}
  if(b)w.push(1n);
  const N=w.reduce((x,y)=>x+y,0n), h0=(N+1n)/2n, upper=(N+BigInt(w.length))/2n;
  const B=boxes(w), {n}=rankNumerator(w);
  const ext=!H.slice(1,-1).includes(M), early=N-2n*M<=limit;
  tally.hosts++;tally.boxes+=B.length;if(M>10n**20n)tally.large++;
  if(ext)tally.exterior++;else tally.interior++;
  if(m===5&&!ext&&!early){if(maxima[0]+maxima[1]-2n<maxima.slice(2).reduce((x,y)=>x+y-1n,0n))tally.insideSupport++;else tally.outsideSupport++}
  let neg=false;
  for(let j=h0+1n;j<=upper;j++){
    const d=coef(n,j,m-2);
    assert(d===B.reduce((acc,v)=>acc+boxDiff(v,j,1),0n), "different independent difference");
    assert(!(neg&&d>0n),"sign inversion");
    if(d<0n)neg=true;
    tally.signs++;
    if(ext||early||j===h0+1n)continue;
    let A=0n,R=0n;
    for(const box of B){const d2=boxDiff(box,j,2);if(box.high===m)A+=d2;else R+=d2}
    assert(A+R===coef(n,j,m-3),"different independent curvature");
    const v=u-1n,scale=2n**l;
    if(m===4){
      assert(A<=scale*(-2n*v+10n),"four main bound");
      assert(2n*R<=scale*27n,"four residual bound");
    }else{
      const L=maxima.map(x=>x-1n);
      const g=L.slice(1).reduce((x,y)=>x+y,0n)-L[0];
      const inside=L[0]+L[1]<L[2]+L[3]+L[4];
      assert(4n*R<=scale*(23n*u+106n),"five residual bound");
      let bound;
      if(inside)bound=-4n*v*v-4n*v+217n;
      else if(g<=2n*v)bound=-g*g+[19n,14n,10n,6n][Number(2n*v-g)]*4n;
      else bound=-4n*v*v-4n*v+181n;
      assert(4n*A<=scale*bound,"five main bound");
    }
    assert(A+R<0n,"failed strict concavity");
    tally.curvatures++;
  }
}
return tally;

})());

```

```javascript

function certificateCount(u){
  const factorial=[1,1,2,6,24,120], out={u,static:0,rays:0,tied:0};
  function multiset(a,b,c,d,e){
    const x=[a,b,c,d,e];let denom=1,palDenom=1,odd=0;
    for(let i=0;i<5;){let j=i+1;while(j<5&&x[j]===x[i])j++;const n=j-i;denom*=factorial[n];palDenom*=factorial[n>>1];odd+=n&1;i=j;}
    return (120/denom+(odd===1?2/palDenom:0))/2;
  }
  const S=u+4, K=2*S+2*u+9;
  for(let k=0;k<=K;k++){
    const T=Math.max(u+1,k+1),G=k-S;
    for(let D=u+1;D<=T;D++)for(let C=D;C<=T;C++)for(let B=C;B<=T;B++){
      const A=B+C+D-G;if(A<B)continue;
      out[k<2*S+6?"static":"rays"]+=multiset(u,D,C,B,A);
    }
  }
  const W=2*u+4;
  for(let C=u;C<=u+2;C++)for(let d=0;d<=W+C;d++){
    const cap=Math.max(C+1,Math.ceil((W+C+7-d)/2));
    for(let B=C;B<=cap;B++)out.tied+=multiset(u,u,C,B,B+d);
  }
  for(let k=0;k<=2*W+7;k++)for(let C=Math.max(u+3,k-W);C<=k+1;C++)for(let B=C;B<=k+1;B++)
    out.tied+=multiset(u,u,C,B,B+C+W-k);
  out.total=out.static+out.rays+out.tied;return out;
}
for(let u=2;u<=12;u++)console.log(certificateCount(u));
```


---

<a id="reduccion-afin"></a>

## Eureka 01 · Reducción finita con solo la alta mínima fijada

Candidata del 2026-12-04 para revisión independiente. Para el huésped alternante de nueve posiciones, sea u la menor de sus cinco altas, todas ≥2. Para todo u fijo basta comprobar representantes cuyas altas sean ≤9u+41. Algunos representantes requieren comprobar un rayo afín unidimensional mediante cuatro desigualdades de signo, sin límite de búsqueda en el parámetro. La ejecución actual se documenta en el certificado principal. En esta nota se conserva un programa anterior, no el verificador que fija la versión 1.0.

## 1. Cuatro altas transportan las diferencias centrales como funciones afines

Sea m la longitud de un huésped, N su peso y J=(ceil(N/2),floor((N+m)/2)] la ventana central para Δ_j=[q^j](1−q)F. Se usa la localización por punto medio y cajas voraces. Escoge las cuatro mayores A≥B≥C≥D, todas estrictamente mayores que las restantes, de peso S y máximo U. Sea G=B+C+D−A. Si G≥S+max(5,m−3), sumar t entero no negativo a las cuatro partes desplaza J en 2t. Cada diferencia de la ventana se convierte en una función afín d_j+t s_j. El coeficiente s_j depende de las posiciones de las cuatro altas, las partes restantes y j−N/2, pero no de los valores de las cuatro altas. [Localización de rangos](#recortes) · [Punto medio, lema 2.2](https://arxiv.org/pdf/2611.28619v2#page=4)

Para j∈J tenemos A+S+4≤j≤B+C+D+1: la primera cota sigue de ceil(N/2)+1=A+S+ceil((G−S)/2)+1 y la segunda de floor((N+m)/2)=B+C+D+floor((S+m−G)/2). Dentro de una caja voraz, se separan los intervalos de las partes grandes en p intervalos que crecen y d intervalos que se trasladan sin ensancharse. Hay un intervalo del segundo tipo si su mínimo viene fijado por un grande saltado. Las partes pequeñas solo producen un factor fijo P. Incluir los dos extremos en los numeradores de los p intervalos crecientes y expandir los factores fijos da monomios con exponente e+ct, donde c cuenta los tamaños grandes distintos que intervienen. Un tamaño grande de un extremo superior o de un mínimo trasladado aparece a lo sumo una vez, porque pertenece a una posición seleccionada o a un único bloque saltado. Si aparece una letra de un intervalo trasladado, para la cota superior se usa su alta seleccionada y para la inferior su alta saltada más uno. Para cada cota por separado, estas posiciones son distintas de las grandes que delimitan los otros factores.

- Si c≤1, e≤A+S+4: las pequeñas usadas o saltadas son disjuntas, y los cuatro mínimos o extremos superiores añaden como máximo cuatro unidades.
- Si c≥3, e≥B+C+D+3, porque cuentan tres posiciones grandes distintas cada una con su incremento de extremo.
- Si c=2, j+2t−(e+2t) es fijo. Por tanto el conjunto de términos activos queda fijo. Para p≤2, la potencia residual de (1−q) tras tomar Δ da términos constantes en t o deltas en un exponente. En el caso p=0 queda el numerador por (1−q), con posibles deltas en e y e+1. Allí hay como máximo dos tamaños grandes seleccionados y e≤A+S+2 cuando c≤1, por lo que también e+1 queda antes de la ventana. Si p=1 hay como máximo tres grandes seleccionados y e≤A+S+3 cuando c≤1, por lo que no hay una delta transitoria en un extremo. Para c≥3 la cota anterior ya los excluye. Con c=2 las condiciones de igualdad son fijas.

Con p=3 hay tres grandes seleccionados y ningún mínimo trasladado. El cuarto debe quedar después de toda posición elegida. En caso contrario, se usaría un mínimo grande trasladado o se obtendría una caja vacía. La enumeración de estas cajas es independiente de los valores de las cuatro altas. Para cada q^s de P, solo el término inicial y los tres de una cota superior contribuyen una pendiente. Sus coeficientes del denominador (1−q)^2 tienen pendientes 2,1,1,1 antes de aplicar los signos. La pendiente total por q^s es −1.

Con p=4 se seleccionan las cuatro grandes con mínimos fijos L_i. Para un término q^s de P, el inicial tiene exponente e₀=s+ΣL_i y los cuatro términos de un extremo superior tienen exponentes e_i=e₀+A_i+1−L_i, donde A_i es la alta seleccionada. Los términos de dos extremos superiores son constantes en t. Los de tres o cuatro están excluidos por la cota superior de J. Del denominador (1−q)^3, el inicial aporta binom(j−e₀+2+2t,2) y los cuatro términos simples restan binom(j−e_i+2+t,2). Sus coeficientes de t² se cancelan. El de t es

`A+B+C+D + ΣL_i + 2s + 1 − 2j = ΣL_i + 2s + 1 − S − 2(j−N/2)`.

Las cajas con las cuatro grandes seleccionadas y sus mínimos fijos dependen solo de las pequeñas y del orden de posiciones. Hay al menos una, por ejemplo seleccionando todas las posiciones. Por tanto la pendiente total baja estrictamente entre índices centrales consecutivos, aunque el certificado usa el criterio de signos exacto en vez de deducirlo solo de esa pendiente.

## 2. Reducción de los rayos para nueve posiciones

Para el alternante de nueve posiciones, u es la menor alta. Si hay empate en la menor, quedan dos altas fijadas en u. Se aplica directamente el recorte de tres partes y su certificado de representantes, con suma fija 2u+4. En particular sus representantes tienen alta máxima ≤6u+21. [Recorte de tres partes y certificado](#recortes)

En caso de mínimo único, las cuatro grandes cumplen D>u, U=u, S=u+4, m=9. Escribamos k=S+G=N−2A. Sean T=max(u+1,k+1) y K=2S+2u+9.

- Si k<0, la identidad de pico y la desigualdad del punto medio resuelven el huésped. Si 0≤k<2S+6, recorta B,C,D a T y toma A′=B′+C′+D′−G. El lema de déficit conserva el cruce único. Se mantiene A′≥B′ porque C+D≥G y T>G. Si se recortó alguna de C,D, una de las dos recortadas todavía supera G, y si no se recortó ninguna, se conserva su suma. Todas las grandes permanecen por encima de u. [Recorte a déficit fijo](#recortes) · [Identidad de pico](https://arxiv.org/pdf/2611.28619v2#page=4)
- Si k≥2S+6, resta t=min(D−u−1,floor((G−S−6)/2)) a las cuatro grandes. Queda un huésped en el mismo rayo afín y dentro de la hipótesis de la sección 1. El nuevo punto base cumple D=u+1 o G≤S+7. El segundo caso ya tiene k≤K.
- Si D=u+1 y G>S+2D+7, aplica ahora el recorte simultáneo de tres grandes a A,B,C. Para las tres el peso restante es S+D y el margen correspondiente es B+C−A=G−D. Se puede restar un mismo número par mientras se dejen C>D y G≥S+2D+6. El máximo recorte deja G≤S+2D+7 o C≤D+2. Este último caso también da G≤C+D≤2D+2<S+2D+7. Se vuelve a obtener k≤K. Este recorte conserva la parte constante del rayo inicial porque conserva las diferencias de J y la paridad de N. Conserva también su pendiente por la sección 1, ya que las cuatro grandes siguen encima de u y ocupan las mismas posiciones. [Recorte de tres partes](#recortes)
- Finalmente, con 2S+6≤k≤K se recortan B,C,D a T y se reconstruye A′ a déficit fijo. Cada índice de J pertenece a la banda de pico: su índice invertido tiene h=k+A−j+1, con ceil((k−9)/2)+1≤h≤floor(k/2). Aquí k≥6 da h≥0. El lema conserva toda la parte constante del rayo. También conserva sus pendientes por la sección 1, aunque introduzca empates, porque T>u. Como k se fija, N cambia por un entero par y el índice relativo j−N/2 coincide.

Con T=k+1, la alta mayor resultante es A′≤3(k+1)−G=2k+S+3≤5S+4u+21=9u+41. Cuando T=u+1, la cota más directa es A′≤3(u+1)+S. El caso de mínimo empatado queda por debajo de ambas cotas. Así se cubren todos los rayos y casos estáticos.

## 3. Certificado ejecutable

Para cada u, el código enumera los representantes con un mínimo único, 0≤k≤K y u<D≤C≤B≤T. Toma A=B+C+D+S−k y conserva A≥B. Completa los empates mínimos con el certificado de la reducción de tres grandes. Enumera las ubicaciones de las altas y toma un representante de cada par por inversión.

Para un representante evalúa d en t=0. Las pendientes se cachean por posición del mínimo único y paridad del peso (por §1). Una muestra con las otras altas todas u+6, ajustando una en +1 para la paridad opuesta, verifica la hipótesis del rayo. Sus diferencias en t=0 y t=1 fijan las pendientes; en cada 4.096 rayos se contrasta el cálculo directo. Para cada i<j intersecta dos intervalos enteros de t≥0 definidos por d_i+t s_i<0 y d_j+t s_j>0. Los extremos se calculan con suelos y techos exactos. Una intersección vacía para cada par certifica toda la trayectoria. Si se verifica de u=2 a 33, esta parte se combina con la candidata para u≥34. [Candidata del umbral 34](#base-analitica)

El barrido completo para u=2 comprobó 168.057 representantes de déficit bajo, 497.120 rayos y 22.519 representantes de mínimo empatado. En total fueron **687.696 representantes y 4.739.264 diferencias evaluadas**. Ningún par dio una inversión. Se usaron enteros exactos. Aun en u=33 cada alto del representante aumentado en uno es ≤339, y el número total de subpalabras se acota por 2^4·340^5<2^53.

El control disperso con BigInt cotejó 6.912 diferencias en 576 rayos de prueba, incluidas 192 reducciones de tres grandes, y 2.584 diferencias de déficit bajo en 192 huéspedes. El mayor aumento simultáneo tuvo 60 cifras. La recurrencia densa por la última colocación contrasta de forma independiente los representantes de los rayos. Los ensayos apoyan las identidades y el recorte. La versión con pendientes cacheadas verificó u=3: 222.573 representantes de déficit bajo, 875.225 rayos afines y 35.528 representantes de mínimo empatado; 1.133.326 en total. Comprobó 4.534.160 diferencias numéricas, incluidos controles directos de la pendiente en 214 rayos. Aún no se ha ejecutado u≥4 en su totalidad.

Ejecutar en Node.js; el primer argumento opcional selecciona u. La implementación dispersa viene del [verificador previo](#numerador).

```javascript

function denseRanks(w) {
  const sums = [new Float64Array([0, 1])];
  for (let i = 0, N = 0; i < w.length; i++) {
    N += w[i];
    const f = new Float64Array(N + 1);
    f[0] = 1;
    let low = 1;
    for (let p = i; p >= 0; p--) {
      const high = w[p];
      if (low > high) continue;
      const prefix = sums[p];
      for (let j = low; j <= N; j++) {
        const hi = Math.min(j - low + 1, prefix.length - 1);
        const lo = Math.min(Math.max(0, j - high), prefix.length - 1);
        f[j] += prefix[hi] - prefix[lo];
      }
      low = high + 1;
    }
    const prefix = new Float64Array(N + 2);
    for (let j = 0; j <= N; j++) prefix[j + 1] = prefix[j] + f[j];
    sums.push(prefix);
  }
  const last = sums.at(-1), ranks = [];
  for (let j = 1; j < last.length; j++) ranks.push(last[j] - last[j - 1]);
  return ranks;
}
function centralDiffs(w) {
  const f = denseRanks(w), N = f.length - 1, d = [];
  for (let j = Math.ceil(N / 2) + 1; j <= Math.floor((N + w.length) / 2); j++) d.push(f[j] - f[j - 1]);
  return d;
}
function alternating(highs) {
  return [highs[0], 1, highs[1], 1, highs[2], 1, highs[3], 1, highs[4]];
}


function negativeRange(d,s){
  if(s>0)return [0,Math.floor((-d-1)/s)];
  if(s<0)return [Math.max(0,Math.ceil((d+1)/(-s))),Infinity];
  return d<0?[0,Infinity]:[1,0];
}
function verifyFixedMinimum(u){
  const count={u,lowDeficit:0,affineRays:0,tiedMinimum:0,differences:0};
  const W=[0,1,0,1,0,1,0,1,0], shifted=[0,1,0,1,0,1,0,1,0], S=u+4, K=2*S+2*u+9;
  const basis = new Map();
  function raySlope(w){
    const p=w.indexOf(u), parity=w.reduce((x,y)=>x+y,0)%2;
    const key=p*2+parity;
    if(!basis.has(key)){
      const sample=alternating(Array.from({length:5},(_,i)=>2*i===p?u:u+6));
      if(parity!==u%2)sample[p===0?2:0]++;
      const d0=centralDiffs(sample),d1=centralDiffs(sample.map(x=>x>u?x+1:x));
      basis.set(key,d1.map((v,i)=>v-d0[i]));
    }
    return basis.get(key);
  }
  function permutations(sorted, branch, mask=0, i=0){
    if(i===5){
      for(let j=0;j<2;j++){
        if(W[2*j]<W[8-2*j])break;
        if(W[2*j]>W[8-2*j])return;
      }
      const d=centralDiffs(W);
      let slope=[0,0,0,0];
      if(branch==="affineRays"){
        slope=raySlope(W);
        if(slope.some((x,j)=>j>0&&x>=slope[j-1]))throw Error("bad curvature slope");
        if(count.affineRays%4096===0){
          for(let l=0;l<9;l+=2)shifted[l]=W[l]+(W[l]>u?1:0);
          const d1=centralDiffs(shifted);if(d1.some((x,i)=>x-d[i]!==slope[i]))throw Error('slope mismatch');
          count.differences+=d1.length;
        }
      }
      for(let j=0;j<d.length;j++)for(let h=j+1;h<d.length;h++){
        const [l1,r1]=negativeRange(d[j],slope[j]);
        const [l2,r2]=negativeRange(-d[h],-slope[h]);
        if(Math.max(l1,l2)<=Math.min(r1,r2))
          throw Error(JSON.stringify({W,branch,d,slope,first:j,second:h,t:Math.max(l1,l2)}));
      }
      count[branch]++;
      count.differences+=d.length;
      return;
    }
    let previous=-1;
    for(let p=0;p<5;p++){
      if((mask&(1<<p))||sorted[p]===previous)continue;
      previous=sorted[p];
      W[2*i]=sorted[p];
      permutations(sorted,branch,mask|(1<<p),i+1);
    }
  }
  for(let k=0;k<=K;k++){
    const T=Math.max(u+1,k+1),G=k-S;
    for(let D=u+1;D<=T;D++)for(let C=D;C<=T;C++)for(let B=C;B<=T;B++){
      const A=B+C+D-G;
      if(A<B)continue;
      permutations([u,D,C,B,A],k<2*S+6?"lowDeficit":"affineRays");
    }
  }

  const twoSmallWeight=2*u+4;
  for(let C=u;C<=u+2;C++)for(let d=0;d<=twoSmallWeight+C;d++){
    const cap=Math.max(C+1,Math.ceil((twoSmallWeight+C+7-d)/2));
    for(let B=C;B<=cap;B++)permutations([u,u,C,B,B+d],"tiedMinimum");
  }
  for(let k=0;k<=2*twoSmallWeight+7;k++){
    const cap=Math.max(u,k+1);
    for(let C=Math.max(u+3,k-twoSmallWeight);C<=cap;C++)for(let B=C;B<=cap;B++){
      permutations([u,u,C,B,B+C+twoSmallWeight-k],"tiedMinimum");
    }
  }
  return count;
}

function rankNumerator(w) {
  function add(p,e,c) {
    const v=(p.get(e)??0n)+c;
    if(v===0n)p.delete(e);else p.set(e,v);
  }
  function shiftBinomial(target, source, shift, power, scale) {
    let c=scale;
    for(let i=0;i<=power;i++){
      for(const [e,v] of source)add(target,e+shift+BigInt(i),c*v);
      if(i<power)c=-c*BigInt(power-i)/BigInt(i+1);
    }
  }
  const tails=Array(w.length+1);
  tails[w.length]={m:0,n:new Map([[0n,1n]])};
  for(let i=w.length-1;i>=0;i--){
    const m=tails[i+1].m+Number(w[i]>1n),n=new Map();
    shiftBinomial(n,tails[w.length].n,0n,m,1n);
    let r=0n;
    for(let j=i;j<w.length;j++){
      const cap=w[j];
      if(cap<=r)continue;
      const child=tails[j+1],power=m-child.m;
      if(cap===r+1n)shiftBinomial(n,child.n,cap,power,1n);
      else {
        shiftBinomial(n,child.n,r+1n,power-1,1n);
        shiftBinomial(n,child.n,cap+1n,power-1,-1n);
      }
      r=cap;
    }
    tails[i]={m,n};
  }
  return tails[0];
}




console.log(verifyFixedMinimum(Number(process.argv[2]??2)));
console.log((() => {

const min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
function coeffDiff(w,ranks){
  const {m,n}=rankNumerator(w);
  return ranks.map(j=>{
    let sum=0n;
    for(const [e,z] of n)if(e<=j){
      let b=1n;
      for(let d=1n;d<=BigInt(m-2);d++)b=b*(j-e+d)/d;
      sum+=z*b;
    }
    return sum;
  });
}
function vector(w){
  const N=w.reduce((x,y)=>x+y,0n), J=[];
  for(let j=(N+1n)/2n+1n;j<=(N+9n)/2n;j++)J.push(j);
  return coeffDiff(w,J);
}
function reduceHigh(sorted,u,S){
  const [a,b,c,d]=sorted;
  const g=b+c+d-a;
  const t=min(d-u-1n,(g-S-6n)/2n);
  let [A,B,C,D]=sorted.map(x=>x-t), G=Gof(A,B,C,D);
  const K=2n*S+2n*u+9n;
  let t3=0n;
  if(G+S>K){
    if(D!==u+1n)throw Error("bad four-part boundary");
    const lim=S+2n*D+6n;
    t3=min((C-D-1n)/2n,(G-lim)/2n);
    A-=2n*t3;B-=2n*t3;C-=2n*t3;G=Gof(A,B,C,D);
  }
  if(G+S>K)throw Error("deficit exceeds reduced bound");
  const T=max(u+1n,G+S+1n);
  B=min(B,T);C=min(C,T);D=min(D,T);
  A=B+C+D-G;
  if(!(A>=B&&B>=C&&C>=D&&D>u&&A<=9n*u+41n&&Gof(A,B,C,D)>=S+6n))
    throw Error("uncovered representative");
  return {parts:[A,B,C,D],t,t3};
}
function Gof(a,b,c,d){return b+c+d-a}
let seed=991;
function rand(b){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>10)%b}
const tally={affineCases:0,affineDifferences:0,threePartMoves:0,lowDeficitCases:0,lowDeficitDifferences:0};
for(let z=0;z<768;z++){
  const u=BigInt(6+rand(28)),S=u+4n,huge=10n**57n+BigInt(rand(999)),order=[0,1,2,3,4];
  for(let i=4;i>0;i--){const j=rand(i+1);[order[i],order[j]]=[order[j],order[i]]}
  const host=parts=>{
    const H=[0n,0n,0n,0n,0n];
    H[order[4]]=u;
    parts.forEach((v,i)=>{H[order[i]]=v});
    return alternating(H).map(BigInt);
  };
  if(z%4===0){
    const k=BigInt(rand(Number(2n*S+6n))),G=k-S,T=max(u+1n,k+1n);
    const D=huge,C=2n*huge,B=3n*huge,A=B+C+D-G,A2=3n*T-G;
    const indices=(M)=>Array.from({length:Number(k/2n+1n)},(_,i)=>M+k+1n-BigInt(i));
    const a=coeffDiff(host([A,B,C,D]),indices(A));
    const b=coeffDiff(host([A2,T,T,T]),indices(A2));
    if(String(a)!==String(b))throw Error("low deficit not invariant");
    tally.lowDeficitCases++;tally.lowDeficitDifferences+=a.length;
    continue;
  }
  let A,B,C,D;
  if(z%4===1){
    D=huge;C=2n*huge;B=3n*huge;
    const G=S+6n+BigInt(rand(2));
    A=B+C+D-G;
  }else if(z%4===2){
    D=u+1n;C=huge;B=2n*huge;A=B+BigInt(rand(Number(u+5n)));
  }else{
    D=u+1n;C=u+3n;B=huge;A=B+BigInt(rand(Number(u-5n)));
  }
  const simultaneous=z%3===0?10n**59n+BigInt(z):BigInt(rand(10));
  const parts=[A,B,C,D].map(x=>x+simultaneous);
  const r=reduceHigh(parts,u,S);
  const d0=vector(host(r.parts)),d1=vector(host(r.parts.map(x=>x+1n)));
  const slope=d1.map((v,i)=>v-d0[i]);
  if(String(centralDiffs(host(r.parts).map(Number)).map(BigInt))!==String(d0))throw Error("independent representative mismatch");
  for(const s of [0n,1n,10n**42n+2n]){
    const direct=vector(host(parts.map(x=>x+s))),expected=d0.map((v,i)=>v+(r.t+s)*slope[i]);
    if(String(direct)!==String(expected))throw Error("affine family reduction mismatch");
    tally.affineDifferences+=direct.length;
  }
  tally.affineCases++;
  if(r.t3)tally.threePartMoves++;
}
return tally;

})());
```

---

<a id="recortes"></a>

## Eureka 01 · Recorte de tres partes grandes y certificado con dos altas ≤6

Candidata del 2026-12-04 para revisión independiente. Para el alternante de nueve posiciones (a,1,b,1,c,1,d,1,e), con alturas ≥2, se obtiene unimodalidad siempre que las dos altas menores sean ≤6. Las tres restantes son arbitrarias. La reducción y el código son reproducibles y admiten empates. La extensión y su prioridad editorial quedan pendientes de revisión.

## 1. Ventana central

Para un huésped de m partes y peso N sean F su polinomio de rangos y Δ_j=[q^j](1−q)F. Basta comprobar el cruce único en J=(ceil(N/2),floor((N+m)/2)]. El extremo izquierdo se deduce de la desigualdad del punto medio. El derecho se obtiene clasificando por incrustación voraz a la izquierda. Cada posición seleccionada de valor w_i permite el intervalo [r_i+1,w_i], con r_i el máximo saltado desde la posición seleccionada anterior, o cero sin saltos. Los bloques saltados son disjuntos, así que las cajas de intervalos son simétricas unimodales con centro Σ_i(w_i+r_i+1)/2≤(N+m)/2. Las diferencias de cada caja son no positivas después de esa ventana. [Punto medio](https://arxiv.org/pdf/2611.28619v2#page=4)

## 2. Tres grandes que se trasladan juntas

Sean A≥B≥C tres partes, estrictamente mayores que las otras m−3, y S el peso de las otras partes. Admitimos m≥4. Escribamos G=B+C−A, H=max(3,m−3). Si G≥S+H, la transformación (A,B,C)→(A+2t,B+2t,C+2t), t entero ≥0, traslada J en 3t y conserva cada valor de Δ_j. Mantiene el orden de posiciones y los empates.

En efecto, para j∈J tenemos A+S+3≤j≤B+C+1. La primera desigualdad se deduce de ceil(N/2)+1=A+S+ceil((G−S)/2)+1. La segunda se deduce de floor((N+m)/2)=B+C+floor((S+m−G)/2). Las condiciones que determinan cuáles cajas voraces son no vacías se conservan. Escribimos P para el polinomio de las partes pequeñas seleccionadas de una caja y consideramos un q^s de P a la vez. Los factores de P no cambian porque una posición pequeña no puede ser seleccionada inmediatamente después de saltar una grande. Si un mínimo L de una posición grande solo depende de un bloque de pequeñas saltadas, L−1 no supera el peso de ese bloque. Esos bloques son disjuntos de las posiciones pequeñas seleccionadas que contribuyen a s.

- Con cero o un grande seleccionado, el grado de la caja multiplicada por (1−q) es ≤A+S+1. Su diferencia es cero en la ventana.
- Con dos grandes seleccionados, si ambos mínimos son fijos, (1−q) cancela un denominador de los dos intervalos. Los cuatro términos resultantes son indicadores de entrada. En toda J entraron el inicial y los dos de una sola cota superior. La cota superior doble entra después de J. La diferencia es −1 por cada q^s de P, antes y después de la traslación. En concreto, el inicial tiene exponente ≤S+2 y los de una sola cota superior ≤A+S+2. El último tiene exponente ≥B+C+2.
- Con dos grandes seleccionados, si uno tiene su mínimo dado por el grande omitido, el otro conserva un mínimo fijo. Cancela este último intervalo con (1−q). El término positivo deja de contribuir antes del índice A+S+3, porque su exponente máximo es ≤A+S+1. El término negativo empieza en un exponente ≥B+C+2, por los tamaños de las dos posiciones grandes distintas que lo delimitan. La diferencia es cero en J.
- Con los tres seleccionados, (1−q) deja el denominador (1−q)^2. En la inclusión–exclusión solo contribuyen el exponente inicial e₀≤S+3 y los tres con una cota superior e_i≤A+S+3. Las cotas superiores dobles empiezan en B+C+3 o más tarde. El valor de la diferencia por q^s es (j−e₀+1)−Σ_(i=1)^3(j−e_i+1). Al sumar 2t a los tres tamaños, j avanza 3t y cada e_i con i≥1 avanza 2t. e₀ permanece fijo. El término lineal 3t−3t se cancela exactamente.

La misma demostración se aplica a la caja trasladada. En particular B+C−A aumenta 2t, así que la nueva caja satisface las dos desigualdades para j+3t. Al sumar las contribuciones sale la afirmación para F.

## 3. Recorte en déficit acotado de un máximo

La identidad del pico admite cualquier máximo, incluidos empates y brazos vacíos. Escribe el huésped X M Y, W=|X|+|Y|, k=W−M y N=W+M. Usa R_X y R_Y para los polinomios invertidos, P=F_XF_Y y p=R_XR_Y. La diferencia invertida en grado M+h es

`P_(k−h)−2p_h+p_(h−1)+[q^(h−|Y|)](1−q)R_X+[q^(h−|X|)](1−q)R_Y`.

Los términos con índice negativo valen cero. Antes del grado M, las diferencias invertidas son coeficientes del producto p y resultan no negativas. Desde floor(N/2)+1 son no positivas por el punto medio. Si k<0, estos signos bastan para la unimodalidad. Si k≥0 basta el intervalo 0≤2h≤k de la fórmula. [Identidad de pico y punto medio, lemas 2.1–2.2](https://arxiv.org/pdf/2611.28619v2#page=4)

Recorta cualquier parte de los brazos que exceda T a T, con T≥k+1, y recalcula un máximo M′=W′−k. Si M′ sigue siendo un máximo y las partes son positivas, se conservan exactamente todos los valores de la fórmula.

- En P_(k−h), ninguna letra de una palabra de peso ≤k excede k, por lo que conservar o recortar valores por encima de k deja los ideales truncados idénticos.
- Para un coeficiente de R_X o R_Y de grado j≤floor(k/2), una caja con contribución omite posiciones de peso total ≤j. Todas las posiciones recortadas deben estar seleccionadas. Ningún máximo saltado en esa caja supera j. En cada posición recortada hay margen para decrementar entre 0 y j, porque T−j≥j+1. Contar las elecciones de decrementos dentro de cada caja para ese déficit da exactamente el mismo número. Los mismos subconjuntos de posiciones seleccionadas de peso omitido ≤j quedan disponibles. Los mínimos de las demás posiciones se conservan. Esto prueba la invariancia de p_h, p_(h−1) y los coeficientes de brazo.
- Si el peso que desplaza una corrección cambia, contiene una parte que ocupa al menos T≥k+1 antes y después. La corrección vale cero en ambos casos. Si el peso se conserva, el desplazamiento también.

## 4. Reducción finita cuando se fijan las m−3 partes menores

Ordena las partes mayores A≥B≥C y deja U como el máximo de las restantes, de suma S.

1. Mientras C≥U+3 y G≥S+H+2, resta 2 a A,B,C. Tras cada paso todavía se cumplen C>U y G≥S+H, de modo que se puede aplicar el lema de transporte en sentido inverso. Se puede hacer en un salto, tomando el mínimo de los dos márgenes divididos por 2 y redondeados hacia abajo.
2. Si C≤U+2, trata C como una parte fija más. Por el recorte de dos mayores, si D=A−B>S+C, el máximo ya domina. Para 0≤D≤S+C basta B entre C y max(C+1,ceil((S+C+m−2−D)/2)). Esta enumeración incluye los empates en B=C. Véase el lema de dos partes de la sección 4.1.
3. En caso contrario G≤S+H+1, y el déficit del máximo es k=S+G. Si k<0 se aplica el caso dominante. Para 0≤k≤2S+H+1, fija T=max(U,k+1), B′=min(B,T), C′=min(C,T) y A′=B′+C′−G. El orden A≥B implicaba C≥G. T≥k+1=S+G+1>G, de modo que C′≥G y A′≥B′≥C′≥U. Se cumple la condición del recorte de déficit. Si C′≤U+2 se usa el paso 2, que ya es finito. Si C′≥U+3 se enumera k en el intervalo indicado, C′ entre max(U+3,k−S) y T, B′ entre C′ y T, y se reconstruye A′. Los empates con el máximo no necesitan otra rama.

Esto produce una familia finita de representantes para cada terna de posiciones grandes y cada asignación de las otras partes fijas. Para el alternante sin unos exteriores m=9, H=6 y, si a,b son las dos altas menores, S=a+b+4, U=b. La parte mayor de un representante es ≤3S+9. En el paso 2, A≤max(S+2C+1,S+C+4) con C≤U+2. En el paso 3, cuando C′≥U+3, T=k+1 y A′≤S+k+2≤3S+9.

## 4.1. Lema utilizado para las dos partes mayores

Sean X,Y las dos partes, estrictamente mayores que el resto, de peso S₀. Si X+Y≥S₀+m−2, sumarles t≥0 traslada los rangos de J en t. Para j∈J tenemos S₀+2≤j≤X+Y+1. En las mismas cajas voraces que en la sección 2, fijemos q^s del producto pequeño. Si no elegimos las grandes, el grado de la diferencia es ≤S₀+1. Si elegimos solo una y su mínimo L es fijo, la diferencia del intervalo es q^L−q^(X+1) (o con Y); L+s≤S₀+1 y la cota superior se traslada t. Si su mínimo depende de la grande omitida, todo el intervalo se traslada t. Si elegimos ambas, tras una diferencia quedan cuatro indicadores con umbrales L_X+L_Y+s, X+1+L_Y+s, Y+1+L_X+s, X+Y+2+s y signos +,−,−,+. El primero ya entró por L_X+L_Y+s≤S₀+2; el último no entra, y los dos intermedios se trasladan t. Esto conserva cada diferencia. La no vaciedad de una caja no cambia porque la comparación de todas las capacidades y máximos saltados se conserva, también con empate X=Y.

Por lo tanto, para D=X−Y≥0 y U₀ el máximo pequeño, si D≤S₀ basta enumerar Y hasta max(U₀+1,ceil((S₀+m−2−D)/2)) y mantener los casos Y=U₀; por encima se recorta al umbral y luego se traslada. Para D>S₀, el pico tiene déficit negativo y no requiere recorte. En la sección 4 se utiliza con X=A, Y=B, S₀=S+C y U₀=C.

## 5. Certificado y comprobaciones

Para 2≤a≤b≤6 se comprobaron 1.315.157 representantes módulo inversión. En total fueron 5.260.628 diferencias centrales. Se verificaron 112.217 representantes con C≤U+2 y 1.202.940 por déficit acotado. Hay 627.235 representantes con A>25, fuera del piloto original. El mayor A fue 57. Ninguna diferencia negativa tuvo una positiva después. El recuento por multiplicidades de permutaciones y puntos fijos por inversión reprodujo los cuatro totales. La aritmética densa en JavaScript es entera exacta, porque el número total de subpalabras no supera 2^4·58^5<2^53.

Se contrastó la invariancia de tres partes con 7.023 diferencias en 2.048 parejas, incluidos 792 casos frontera, 817 empates y 1.024 aumentos de 60 cifras. La comprobación de déficit contrastó 27.982 diferencias en 2.048 parejas, incluidas 1.365 con ambas partes recortadas y 341 con una sola recortada. Cada representante pequeño se cotejó con una recurrencia densa independiente por la derecha. Los contrastes de tamaño arbitrario usan una recurrencia dispersa por la izquierda con BigInt.

Ejecutar en Node.js. El barrido de 1.315.157 representantes tarda más que los contrastes de identidades. El certificado incluye la recurrencia dispersa.

```javascript

function denseRanks(w) {
  const sums = [new Float64Array([0, 1])];
  for (let i = 0, N = 0; i < w.length; i++) {
    N += w[i];
    const f = new Float64Array(N + 1);
    f[0] = 1;
    let low = 1;
    for (let p = i; p >= 0; p--) {
      const high = w[p];
      if (low > high) continue;
      const prefix = sums[p];
      for (let j = low; j <= N; j++) {
        const hi = Math.min(j - low + 1, prefix.length - 1);
        const lo = Math.min(Math.max(0, j - high), prefix.length - 1);
        f[j] += prefix[hi] - prefix[lo];
      }
      low = high + 1;
    }
    const prefix = new Float64Array(N + 2);
    for (let j = 0; j <= N; j++) prefix[j + 1] = prefix[j] + f[j];
    sums.push(prefix);
  }
  const last = sums.at(-1), ranks = [];
  for (let j = 1; j < last.length; j++) ranks.push(last[j] - last[j - 1]);
  return ranks;
}
function centralDiffs(w) {
  const f = denseRanks(w), N = f.length - 1, d = [];
  for (let j = Math.ceil(N / 2) + 1; j <= Math.floor((N + w.length) / 2); j++) d.push(f[j] - f[j - 1]);
  return d;
}
function alternating(highs) {
  return [highs[0], 1, highs[1], 1, highs[2], 1, highs[3], 1, highs[4]];
}

function verifySmallPair(bound) {
  const count = {checked:0, above25:0, lowThird:0, boundedDeficit:0, signs:0, maxPart:0};
  const H = new Array(5), W = [0,1,0,1,0,1,0,1,0];
  function check(word, mask, i) {
    if (i===5) {
      // Rank polynomials agree under reversal.
      for (let j=0; j<2; j++) {
        if (W[2*j] < W[8-2*j]) break;
        if (W[2*j] > W[8-2*j]) return;
      }
      const d = centralDiffs(W);
      let fell = false;
      for (const x of d) {
        if (fell && x > 0) throw Error(JSON.stringify({W,d}));
        if (x < 0) fell = true;
      }
      count.checked++;
      if (word[4] > 25) count.above25++;
      if (word[2] <= word[1]+2) count.lowThird++;
      else count.boundedDeficit++;
      count.signs += d.length;
      count.maxPart = Math.max(count.maxPart, word[4]);
      return;
    }
    let previous = -1;
    for (let p = 0; p < 5; p++) {
      if ((mask & (1<<p)) || word[p] === previous) continue;
      previous = word[p];
      W[2*i] = word[p];
      check(word, mask | (1<<p), i+1);
    }
  }
  for(let a=2;a<=bound;a++)for(let b=a;b<=bound;b++){
    const S=a+b+4, U=b;
    H[0]=a;
    H[1]=b;
    for(let C=U;C<=U+2;C++){
      H[2]=C;
      const weight=S+C;
      for(let D=0;D<=weight;D++){
        const upper=Math.max(C+1,Math.ceil((weight+7-D)/2));
        for(let B=C;B<=upper;B++){
          H[3]=B;
          H[4]=B+D;
          check(H,0,0);
        }
      }
    }
    for(let k=0;k<=2*S+7;k++){
      const cap=Math.max(U,k+1);
      const low=Math.max(U+3,k-S);
      for(let C=low;C<=cap;C++){
        H[2]=C;
        for(let B=C;B<=cap;B++){
          H[3]=B;
          H[4]=B+C+S-k;
          check(H,0,0);
        }
      }
    }
  }
  return count;
}

function rankNumerator(w) {
  function add(p,e,c) {
    const v=(p.get(e)??0n)+c;
    if(v===0n)p.delete(e);else p.set(e,v);
  }
  function shiftBinomial(target, source, shift, power, scale) {
    let c=scale;
    for(let i=0;i<=power;i++){
      for(const [e,v] of source)add(target,e+shift+BigInt(i),c*v);
      if(i<power)c=-c*BigInt(power-i)/BigInt(i+1);
    }
  }
  const tails=Array(w.length+1);
  tails[w.length]={m:0,n:new Map([[0n,1n]])};
  for(let i=w.length-1;i>=0;i--){
    const m=tails[i+1].m+Number(w[i]>1n),n=new Map();
    shiftBinomial(n,tails[w.length].n,0n,m,1n);
    let r=0n;
    for(let j=i;j<w.length;j++){
      const cap=w[j];
      if(cap<=r)continue;
      const child=tails[j+1],power=m-child.m;
      if(cap===r+1n)shiftBinomial(n,child.n,cap,power,1n);
      else {
        shiftBinomial(n,child.n,r+1n,power-1,1n);
        shiftBinomial(n,child.n,cap+1n,power-1,-1n);
      }
      r=cap;
    }
    tails[i]={m,n};
  }
  return tails[0];
}



function choose(n,k){let c=1n;for(let i=1;i<=k;i++)c=c*(n-BigInt(i-1))/BigInt(i);return c}
function sparseDifference(n,m,j){
  if(m===0)return (n.get(j)??0n)-(n.get(j-1n)??0n);
  let d=0n;
  for(const [e,c] of n) if(j>=e)d+=c*(m===1?(j===e?1n:0n):choose(j-e+BigInt(m-2),m-2));
  return d;
}
function sparseCentral(w){
  const N=w.reduce((x,y)=>x+y,0n),{m,n}=rankNumerator(w),out=[];
  for(let j=(N+1n)/2n+1n;j<=(N+BigInt(w.length))/2n;j++)out.push(sparseDifference(n,m,j));
  return out;
}
function peakDifferences(w,M,k){
  const {m,n}=rankNumerator(w),out=[];
  for(let h=0n;2n*h<=k;h++)out.push(-sparseDifference(n,m,M+k-h+1n));
  return out;
}
function verifyIdentities(){
  let seed=41031;
  function rand(b){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>10)%b}
  function setup(){
    const m=4+rand(9);
    const order=Array.from({length:m},(_,i)=>i);
    for(let i=order.length-1;i>0;i--){const j=rand(i+1);[order[i],order[j]]=[order[j],order[i]]}
    const rest=Array.from({length:m},()=>1+rand(8));
    order.slice(0,3).forEach(i=>rest[i]=0);
    const S=rest.reduce((x,y)=>x+y,0),U=Math.max(...rest),H=Math.max(3,m-3);
    return {m,order,rest,S,U,H};
  }
  const tally={shifts:0,transportedDiffs:0,shiftBoundary:0,shiftTies:0,peak:0,peakDiffs:0,
              peakTie:0,peakBoth:0,peakOnlyOne:0,crossCheckedDense:0};
  for(let z=0;z<2048;z++){
    const {order,rest,S,U,H}=setup();
    const AB=z%6===0?0:rand(20),BC=z%6===1?0:rand(20);
    const C=S+H+AB+(z%3===0?0:rand(15)),B=C+BC,A=B+AB;
    const [ia,ib,ic]=order;
    rest[ia]=A;rest[ib]=B;rest[ic]=C;
    const d=centralDiffs(rest).map(BigInt), w=rest.map(BigInt);
    if(String(d)!==String(sparseCentral(w)))throw Error("dense/sparse difference");
    const shift=z%2===0?2n*(10n**59n+BigInt(z)):2n*BigInt(1+rand(220));
    for(const i of [ia,ib,ic])w[i]+=shift;
    if(String(d)!==String(sparseCentral(w)))throw Error("three-part shift mismatch");
    tally.shifts++;
    tally.transportedDiffs+=d.length;
    if(B+C-A===S+H)tally.shiftBoundary++;
    if(A===B||B===C)tally.shiftTies++;
  }
  for(let z=0;z<2048;z++){
    const {order,rest,S,U,H}=setup(),[ia,ib,ic]=order;
    const k=rand(2*S+H+2),cap=BigInt(Math.max(U,k+1)),minC=Math.max(1,U,k-S);
    const C=z%3===0?BigInt(minC):(z%3===1?cap+1n:10n**42n+BigInt(rand(1000)));
    const B=C+(z%6===0?0n:10n**59n+BigInt(rand(1000)));
    const A=B+C+BigInt(S-k);
    const original=rest.map(BigInt), cut=rest.map(BigInt);
    original[ia]=A;original[ib]=B;original[ic]=C;
    cut[ib]=B<cap?B:cap;
    cut[ic]=C<cap?C:cap;
    cut[ia]=cut[ib]+cut[ic]+BigInt(S-k);
    const x=peakDifferences(original,A,BigInt(k)),y=peakDifferences(cut,cut[ia],BigInt(k));
    if(String(x)!==String(y))throw Error("deficit cut mismatch");
    if(cut.reduce((p,n)=>p*(n+1n),1n)<2n**53n) {
      const f=denseRanks(cut.map(Number)),r=f.length-1-Number(cut[ia]),d=[];
      for(let h=0;2*h<=k;h++)d.push(BigInt(f[r-h]-(f[r-h+1]??0)));
      if(String(x)!==String(d))throw Error(JSON.stringify({z,k,cut:cut.map(String),x:x.map(String),d:d.map(String)}));
      tally.crossCheckedDense++;
    }
    tally.peak++;
    tally.peakDiffs+=x.length;
    if(A===B)tally.peakTie++;
    if(B>cap && C>cap)tally.peakBoth++;
    if(B>cap && C<=cap)tally.peakOnlyOne++;
  }
  return tally;
}
function independentlyCount(bound){
  const out={total:0,above25:0,lowThird:0,boundedDeficit:0};
  const fact=[1,1,2,6,24,120];
  for(let a=2;a<=bound;a++)for(let b=a;b<=bound;b++){
    const S=a+b+4, max=3*S+9;
    for(let c=b;c<=max;c++)for(let B=c;B<=max;B++)for(let A=B;A<=max;A++){
      const D=A-B,k=B+c+S-A;
      const low=c<=b+2;
      if(low){
        if(D>S+c || B>Math.max(c+1,Math.ceil((S+c+7-D)/2)))continue;
      }else if(k<0 || k>2*S+7 || B>Math.max(b,k+1))continue;
      const list=[a,b,c,B,A], counts=[];
      for(let i=0;i<list.length;){
        let j=i+1;
        while(j<list.length&&list[j]===list[i])j++;
        counts.push(j-i);
        i=j;
      }
      const words=fact[5]/counts.reduce((p,n)=>p*fact[n],1);
      const pal=counts.filter(n=>n%2).length===1?fact[2]/counts.reduce((p,n)=>p*fact[Math.floor(n/2)],1):0;
      const ways=(words+pal)/2;
      out.total+=ways;
      if(A>25)out.above25+=ways;
      if(low)out.lowThird+=ways;
      else out.boundedDeficit+=ways;
    }
  }
  return out;
}

console.log(verifySmallPair(6));
console.log(independentlyCount(6));
console.log(verifyIdentities());
```


---

<a id="base-analitica"></a>

*Nota histórica de apoyo. El umbral 13 sustituye el corte global anterior.*

## Eureka 01 · Umbrales 34 y 25, sin restricción sobre la parte máxima

Candidata analítica del 4 de diciembre de 2026, para revisión independiente. El huésped alterna r partes altas de tamaño ≥2 con unos, y puede llevar un 1 adicional en cada extremo. Sea u la menor parte alta.

- Cuatro altas: basta u≥34, sin restricción sobre la parte mayor.
- Cinco altas: basta u≥25 si hay al menos un máximo global interior, incluidos empates. Con cualquier posición del máximo, basta u≥34.

No se utiliza Chen. La familia general queda abierta: por ejemplo, los otros tamaños no quedan acotados por saber que una alta es pequeña. No se reivindica prioridad.

## 0. Dos hechos sobre el rango

Sea F_Z el polinomio de rangos del ideal de Z, y R_Z su inversión. Usaremos la identidad de pico para cualquier máximo (incluidos empates) y la desigualdad del punto medio de [Zhang–Zhang v2, lemas 2.1–2.2](https://arxiv.org/pdf/2611.28619v2#page=4). Los coeficientes del polinomio se extienden por cero fuera de su soporte.

**Localización de las diferencias.** Para un huésped de m partes y peso N solo se examinan las diferencias hacia atrás en ceil(N/2)<j≤floor((N+m)/2). El lema del punto medio da signos no negativos antes. Para los signos tardíos, se agrupan las subpalabras por la incrustación voraz por la izquierda. Si una posición i se usa, con r_i igual al mayor valor saltado desde la anterior posición elegida (cero si no se saltó ninguna), su letra varía entre r_i+1 y w_i. Esto es un producto de intervalos independientes. El centro de su polinomio simétrico unimodal es Σ_i(w_i+r_i+1)/2≤(N+m)/2 porque los bloques saltados son disjuntos, y la suma de sus máximos no supera su peso. Luego todos sus incrementos son no positivos para j>floor((N+m)/2), y lo mismo para la suma. En r=5, sin unos exteriores, son exactamente cuatro diferencias.

**Perfil de dos brazos.** El producto P=F_X F_Y es el perfil de la unión disjunta de las dos permutaciones en capas que representan los brazos, etiquetadas por brazo y con ambas órdenes conservadas en cada uno. Los tipos de subconjuntos son pares de subpalabras. Un isomorfismo que preserva etiquetas y órdenes induce una biyección entre sus subconjuntos de cada tipo menor. La equivalencia de tipos es por tanto hereditaria. Se aplica el corolario 2.11 de [Pouzet–Rosenberg](https://doi.org/10.1016/S0195-6698(86)80007-5), como en el lema 2.2 de Zhang–Zhang, para la no disminución hasta ceil((|X|+|Y|)/2), incluido el paso medio impar por reflexión.

## 1. Eliminación y base de tres altas

Si no hay un máximo global interior, hay una alta exterior máxima y quitamos esa parte sola o junto con el 1 exterior que la precede o sigue. Por inversión y las identidades de adjunción de la sección 4 revisada por Kimi, ambas operaciones inversas preservan unimodalidad. Para cuatro altas se baja a tres. Para cinco, si u≥34, se baja a cuatro sin disminuir el mínimo. Con dos altas, cualquier máximo es exterior en este sentido, y se repite hasta llegar a un huésped de unos.

Para tres altas, si no se puede quitar una alta exterior máxima, hay un máximo M interior. Con uno o dos unos exteriores, el caso es exactamente el lema auxiliar revisado por Kimi, por inversión. Falta solo el huésped (a,1,M,1,d) con M≥a,d, sin unos exteriores. Para este último, los dos brazos pesan A=a+1, B=d+1; u₀=min(a,d); k=A+B−M≤u₀+2. Si k<0, los signos exteriores dan la unimodalidad. Si k≥0, en la franja central 0≤2h≤k no hay correcciones de brazo porque h≤u₀<min(A,B). Sean p=R_XR_Y, L_i=p_i−p_(i−1) y Q_h=2p_h−p_(h−1). La lista s de coeficientes del brazo derecho (1,d) es 1, luego 2 en grados 1 a d−1, y 1 en d y d+1; cero en otro caso. Por (1−q)R_X=1+q−q^a−q^(a+2), se tiene L_i=s_i+s_(i−1)−s_(i−a)−s_(i−a−2). L_0=1 y L_1=3. En 2≤i<a+d, los términos positivos son no crecientes (argumentos ≥1) y los restados son no decrecientes (argumentos ≤d−1), por lo que L_i no crece. Para i≥a+d, el lado positivo se anula, salvo i=d+2,a=2, donde vale 1 y el lado restado vale al menos 2.

Hasta h<u₀ se tiene p_h=[q^h](1+q)^2/(1−q)^2, de coeficientes 1,4,8,12,…, convexos incluyendo p_−1=0. La única posibilidad h≥u₀ en la franja es h=u₀=2. Allí L_2≥2, así que Q_2−Q_1=2L_2−L_1≥1. Por tanto Q no decrece en la franja. Si una diferencia central D_h=p_(M+h)−Q_h es negativa, y h+1 sigue en la franja, sea i=M+h+1. Cuando L_i≤0, D_(h+1)≤D_h. Si L_i>0, entonces i<a+d y h+1<u₀. Todas las pendientes hasta i son no negativas por las cotas anteriores, y la convexidad inicial da p_(M+h)≥p_(h+1)≥Q_h, contradicción. Los signos exteriores completan este caso, y no se usa Chen.
La adjunción, tras invertir si es necesario, usa F_(X,M)=1+S_M F_X y F_(X,M,1)=1+q+q²K_M F_X, con S_M=q+⋯+q^M y K_M=2(1+…+q^(M−2))+q^(M−1). La convolución preserva unimodalidad por logconcavidad del factor; los unos iniciales encajan. Las identidades y el auxiliar de una o dos unidades exteriores constan en la [prueba de siete partes incluida](#siete-partes), cuya sección 4 recibió dictamen favorable (dictamen interno). Si existe un máximo interior, se puede escoger aun cuando empate con uno exterior.

## Franja resuelta mediante la identidad de pico

Sea M un máximo interior, N el peso total, ℓ el número de unos, W=N−M y k=W−M. Para cada alto t_i escribe λ_i=t_i−1, con λ₁≥…≥λ_r y v=λ_r=u−1. Sea g′=Σ_(i≥2)λ_i−λ₁. Entonces k=g′+r−2+ℓ.

Si k<0, la identidad de pico y la desigualdad del punto medio ya dan unimodalidad. Para k≥0 definimos L₄=floor(3u/2) y L₅=2u+1. Suponemos en esta sección k≤L_r. Los pesos de los brazos X,Y son ≥u+1 y h≤floor(k/2)≤u, así que las correcciones desplazadas de brazo se anulan. Definimos P=F_X F_Y, p su reverso de grado W y Q_h=2p_h−p_(h−1). La diferencia central reversa es D_h=P_(k−h)−Q_h para 0≤2h≤k. La observación sobre el perfil etiquetado del §0 asegura que P_j no decrece hasta ceil(W/2). Aquí k≤ceil(W/2) porque W≥(r−1)u+ℓ. Basta probar que Q no decrece. [Identidad de pico y desigualdad del punto medio](https://arxiv.org/pdf/2611.28619v2#page=4) ·

Sea G=(1+q)^ℓ/(1−q)^(r−1). Para j<u el déficit no puede omitir una alta. Si una alta baja a 1, consume todo el déficit mínimo u−1 y no se omite ningún 1 original. En ese caso la longitud completa de cada brazo fuerza la colocación. En los demás casos las altas y sus huecos identifican los unos retenidos. Por tanto p_j=G_j para j<u. Los incrementos de 2G_j−G_(j−1) tienen serie (1+q)^ℓ[(1−q)^−(r−3)+(1−q)^−(r−2)] y son positivos. Para r=4 solo se usa h<u, ya que h≤floor(3u/4). Para r=5 puede aparecer h=u. Entre las elecciones enumeradas por G_u, descarta como máximo 4 que reducen una alta a cero y 4ℓ que reducen una alta a 1 y omiten un 1 original. No pueden bajarse dos altas a 1 porque aquí u≥25. Las demás elecciones cuentan pares de subpalabras distintos por la misma identificación. Así p_u≥G_u−4(1+ℓ). Los incrementos de 2G_j−G_(j−1) no decrecen para r=5 y en j=2 valen 9+5ℓ+2 binom(ℓ,2). Luego Q_u−Q_(u−1)≥ℓ²−4ℓ+1>0 para ℓ=4,5,6. Esto cubre la franja baja incluso con unos exteriores.

## Curvatura fuera de esa franja

Usa la ventana ceil(N/2)<j≤floor((N+r+ℓ)/2) de la localización por cajas. Sea A=q^(2r)(1+q)^ℓ ∏[λ_i] la contribución con todas las altas conservadas y R=F−A. Tras cancelar con (1−q)² las dos mayores ventanas, la expresión ideal de Δ²A/2^ℓ es 2(V(y)−V(x)), donde x=(λ₁−λ₂)/2, y=(λ₁+λ₂)/2 y V es la convolución de los indicadores de los intervalos reales centrados de longitudes λ₃,…,λ_r. Las secciones siguientes demuestran los errores discretos (12, 74) y las cotas superiores de la parte restante (32, 9u+119).

**Cuatro altas.** Ahora k≥floor(3u/2)+1 y ℓ≤5, de donde g′≥(3/2)v−5. El radio de soporte es s=(λ₃+λ₄)/2. Por el orden de las longitudes y≥s. Además s−x=g′/2, por lo que la fórmula trapezoidal da V(x)−V(y)=min(v,s−x)≥3v/4−5/2. Al sumar errores, Δ²F/2^ℓ≤49−3v/2<0 si v≥33. Un máximo exterior se quita con la identidad de adjunción y deja el caso base de tres altas. Así se cubre u≥34 para todas las posiciones.

**Cinco altas.** Ahora k≥2u+2 y ℓ≤6. Por tanto g′≥2v−5. Sean s=(λ₃+λ₄+λ₅)/2 y D=s−x=g′/2≥v−5/2. La cola de V vale V(s−d)=d²/2 para 0≤d≤v. En coordenadas medidas desde los extremos derechos, el área es la del triángulo con suma de dos distancias ≤d, porque ninguna cota superior de ventana se activa antes de v. V también decrece débilmente al alejarse del centro.

- Si y≥s, entonces V(y)=0 y V(x)≥(v−5/2)²/2 por la cola y la monotonía.
- Si y<s, el orden λ₁+λ₂≥λ₃+λ₄ implica 0<s−y≤v/2. Además y−x=λ₂≥v, por lo que s−x≥v. Así V(y)≤v²/8 y V(x)≥v²/2.

En ambas ramas V(x)−V(y)≥3v²/8 para v≥19, porque (v−5/2)²≥3v²/4 desde v=19. Entonces Δ²F/2^ℓ≤−3v²/4+9u+193<0 para u≥25. Basta comprobar u=25 y que el lado derecho decrece a partir de ahí. Estos signos y los exteriores prueban la unimodalidad bajo el máximo interior. Si solo hay máximos exteriores, la eliminación reduce a cuatro altas, donde se ha probado u≥34. Por tanto el umbral conjunto para cinco es 34.

## 4. Control discreto por simetría

Sea δ₀=j−N/2, así 2≤δ₀≤(r+ℓ)/2. Para una elección de b unos, el argumento centrado de cada evaluación discreta tiene corrimiento común δ=δ₀−r−1+ℓ/2−b con respecto a uno de ±x, ±y. En efecto, el corrimiento monomial es 2r+b, el centro discreto residual es Σ_(i≥3)(λ_i−1)/2, y N=Σ_i λ_i+r+ℓ. Al promediar sobre las 2^ℓ elecciones de unos, b tiene media ℓ/2 y varianza ℓ/4.

Para r=4 el coeficiente residual de dos intervalos coincide exactamente con su convolución continua de las mismas longitudes, evaluada a la altura de su centro discreto. Sin centrar, el coeficiente en n coincide con el área de solapamiento de [0,λ₃] con [n+1−λ₄,n+1]. Como V es 1-Lipschitz, las cuatro evaluaciones cuestan en total a lo sumo 4|δ|. La media de |δ| es ≤3: por convexidad en δ₀ basta usar los extremos 2 y 5, que encierran todos los δ₀ reales. En 2 todos los δ son negativos y el promedio del valor absoluto es 3; en 5 el promedio es a lo sumo √ℓ/2<3. En consecuencia Δ²A/2^ℓ≤−v/2+12.

Para r=5, el coeficiente discreto de tres intervalos difiere en ≤1 respecto de la convolución continua de las mismas longitudes en el argumento centrado. Sin centrar, el coeficiente resulta al sumar el solapamiento de dos ventanas en los puntos n+1,n,…,n+2−λ₅; esos son los puntos medios de las celdas que integran la convolución continua en n+3/2. El solapamiento es 1-Lipschitz y afín a trozos con a lo sumo cuatro puntos de quiebre. La integración es exacta fuera de las celdas con un quiebre y el error en una celda es a lo sumo 1/4 por la cota Lipschitz. El corrimiento común no tiene coste lineal en v: V es par y V′, diferencia de dos traslaciones del trapezoide 1-Lipschitz, es 2-Lipschitz. Entonces |V(z+δ)+V(z−δ)−2V(z)|≤2δ², por integración de la desigualdad Lipschitz. Al comparar ambas parejas, el total cuesta ≤4δ². La media de δ² es (δ₀−6)²+ℓ/4≤17,5. Añadimos 4 por la aproximación de los cuatro coeficientes discretos. Por tanto Δ²A/2^ℓ≤−v²/32+74.

## 5. Cota de la contribución restante en el tramo de curvatura

Recordemos que R cuenta subpalabras con menos de r letras de valor ≥2. Las cajas de incrustación voraz, restringidas a las letras 1 y a las ≥2, se indexan por el estado de cada posición alta (omitida, tomada como 1 o como ≥2) y de cada posición de 1 original (omitida o tomada). Hay como máximo una caja por patrón con sus intervalos independientes.

**Cero o una alta retenida.** La suma de los pesos de tal subpalabra no excede M+(r−1)+ℓ; para cero altas vale la misma cota, ya que r+ℓ≤M+(r−1)+ℓ. En esta sección k>L_r; para los mínimos respectivos del enunciado, k/2>(r−1)+ℓ. Como j−2≥N/2=M+k/2, estas piezas no contribuyen a Δ²R_j. En ambos casos la cota usa u≥34 para r=4 y u≥25 para r=5, y el mayor ℓ permitido.

**Dos a cuatro altas retenidas.** Al cancelar dos mayores factores de longitudes a,b, las dos contribuciones positivas están separadas por a+b. El soporte residual tiene anchura estrictamente menor que a+b (quedan a lo sumo dos factores, cada uno a lo sumo min(a,b)). Luego a lo sumo una contribución positiva es no nula. Con dos o tres altas retenidas, el coeficiente residual máximo es 1.

Para r=4 quedan (binom(4,2)·2²+binom(4,3)·2)·2^ℓ=32·2^ℓ patrones de dos o tres altas, y Δ²R/2^ℓ≤32.

Para r=5 hay (binom(5,2)·2³+binom(5,3)·2²)·2^ℓ=120·2^ℓ patrones de dos o tres altas. Escojamos una alta mínima del huésped. Si una pieza usa esa posición como alta y además otras tres, hay a lo sumo 8·2^ℓ opciones. Una de sus dos ventanas residuales tras cancelar las mayores tiene longitud ≤v (si la designada se canceló, ambas residuales tienen longitud ≤v). En cada pieza la curvatura es a lo sumo v por el máximo coeficiente del producto residual y la separación de contribuciones positivas.

Si una pieza usa las otras cuatro altas, hay a lo sumo 2·2^ℓ opciones. Sea C el centro del producto de intervalos de esa pieza, con todos sus desplazamientos. Entonces 2C≥N−ℓ−u+8 porque los cuatro extremos superiores suman N−ℓ−u y los inferiores suman al menos 8. También 2C≤N+r+ℓ por la cota general de caja. Sea ε=j−C−1. Al cancelar las dos ventanas mayores de longitudes a,b, las dos contribuciones positivas del trapezoide residual se evalúan a distancia |±(a+b)/2+ε| del centro. Como (a+b)/2 excede su radio de soporte y sus diferencias absolutas entre índices consecutivos son ≤1, cada una es ≤|ε|. Como máximo una es positiva. Las cotas del centro y del rango implican 2|ε|≤u+7 (para la cota inferior de ε, 2ε≥2−r−ℓ≥−9). La contribución total de este tipo es ≤u+7 tras dividir por 2^ℓ. Así Δ²R/2^ℓ≤120+8(u−1)+(u+7)=9u+119.

## Comprobación reproducible

Los controles exactos confrontan la recurrencia por sufijos dispersos con la suma directa por inclusión–exclusión de cajas. Resultado con los mínimos nuevos: 800 huéspedes, 3.195 diferencias centrales y 1.118 curvaturas contrastadas, 372.862 cajas. Se probaron 256 huéspedes con una parte alta mayor que 10²⁰. Los controles no son premisas de la demostración.

```javascript
function rankNumerator(w) {
  function add(p,e,c) {
    const v=(p.get(e)??0n)+c;
    if(v===0n)p.delete(e);else p.set(e,v);
  }
  function shiftBinomial(target, source, shift, power, scale) {
    let c=scale;
    for(let i=0;i<=power;i++){
      for(const [e,v] of source)add(target,e+shift+BigInt(i),c*v);
      if(i<power)c=-c*BigInt(power-i)/BigInt(i+1);
    }
  }
  const tails=Array(w.length+1);
  tails[w.length]={m:0,n:new Map([[0n,1n]])};
  for(let i=w.length-1;i>=0;i--){
    const m=tails[i+1].m+Number(w[i]>1n),n=new Map();
    shiftBinomial(n,tails[w.length].n,0n,m,1n);
    let r=0n;
    for(let j=i;j<w.length;j++){
      const cap=w[j];
      if(cap<=r)continue;
      const child=tails[j+1],power=m-child.m;
      if(cap===r+1n)shiftBinomial(n,child.n,cap,power,1n);
      else {
        shiftBinomial(n,child.n,r+1n,power-1,1n);
        shiftBinomial(n,child.n,cap+1n,power-1,-1n);
      }
      r=cap;
    }
    tails[i]={m,n};
  }
  return tails[0];
}

function rankDifferenceRuns(w) {
  const N=w.reduce((a,b)=>a+b,0n),{m,n}=rankNumerator(w);
  if(!m)return {runs:N?[[0n,0n,1],[1n,N,0]]:[[0n,0n,1]],knots:0,evaluations:0};
  return differenceRuns(n,N,m-2);
}

function differenceRuns(n,N,degree) {
  const terms=[...n].sort(([a],[b])=>a<b?-1:a>b?1:0);
  const runs=[];
  let evaluations=0;
  let knots=0;
  function push(out,lo,hi,s) {
    if(lo>hi)return;
    const last=out.at(-1);
    if(last&&last[1]+1n===lo&&last[2]===s)last[1]=hi;
    else out.push([lo,hi,s]);
  }
  function choose(n,k){
    let c=1n;
    for(let i=1;i<=k;i++)c=c*(n-BigInt(i-1))/BigInt(i);
    return c;
  }
  function first(lo,hi,pred) {
    let a=lo,b=hi+1n;
    while(a<b){
      const mid=(a+b)/2n;
      if(pred(mid))b=mid;else a=mid+1n;
    }
    return a;
  }
  const sign=v=>v<0n?-1:v>0n?1:0;
  const active=[];
  function value(j,d) {
    evaluations++;
    let t=0n;
    for(const [e,c] of active)t+=c*choose(j-e+BigInt(d),d);
    return t;
  }
  function interval(lo,hi,d) {
    const out=[];
    const x=value(lo,d);
    push(out,lo,lo,sign(x));
    if(lo===hi)return out;
    if(!d){push(out,lo+1n,hi,sign(x));return out;}
    for(const [l,r,s] of interval(lo+1n,hi,d-1)){
      if(!s){push(out,l,r,sign(value(l,d)));continue;}
      const orientation=BigInt(s);
      const a=first(l,r,j=>orientation*value(j,d)>=0n);
      const b=first(a,r,j=>orientation*value(j,d)>0n);
      push(out,l,a-1n,-s);
      push(out,a,b-1n,0);
      push(out,b,r,s);
    }
    return out;
  }
  if(degree<0){
    // With m=1, (1-q)F equals the sparse numerator itself.
    let low=0n;
    for(const [e,c] of terms){
      if(e>N)break;
      push(runs,low,e-1n,0);push(runs,e,e,sign(c));low=e+1n;
      knots++;
    }
    push(runs,low,N,0);
    return {runs,knots,evaluations};
  }
  let start=0n;
  for(let i=0;i<terms.length&&start<=N;i++){
    const [e,c]=terms[i];
    if(start<e)push(runs,start,e-1n<N?e-1n:N,0);
    if(e>N){start=N+1n;break;}
    active.push([e,c]);knots++;
    const next=terms[i+1]?.[0]??(N+1n), end=next-1n<N?next-1n:N;
    for(const [lo,hi,s] of interval(e,end,degree))push(runs,lo,hi,s);
    start=end+1n;
  }
  if(start<=N)push(runs,start,N,0);
  return {runs,knots,evaluations};
}

console.log((() => {

const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
function choose(n,k){if(n<0n)return 0n;let c=1n;for(let i=1;i<=k;i++)c=c*(n-BigInt(i-1))/BigInt(i);return c}
function coef(n,j,d){let out=0n;for(const [e,c] of n) if(j>=e)out+=c*choose(j-e+BigInt(d),d);return out}
function boxes(w) {
  const B=[];
  function rec(i, shift, lens, high) {
    B.push({shift,lens,high});
    let lower=1n;
    for(let p=i;p<w.length;p++){
      if(lower<=w[p]){
        if(lower===1n)rec(p+1,shift+1n,lens,high);
        const lo=lower>2n?lower:2n;
        if(lo<=w[p])rec(p+1,shift+lo,[...lens,w[p]-lo+1n],high+1);
      }
      if(w[p]>=lower)lower=w[p]+1n;
    }
  }
  rec(0,0n,[],0);
  return B;
}
function boxDiff(b,j,k){
  const d=b.lens.length-k-1;
  let p=0n;
  function sub(i,e,s){
    if(i===b.lens.length){
      const t=j-b.shift-e;
      if(d>=0)p+=s*choose(t+BigInt(d),d)*(t>=0n?1n:0n);
      else if(d===-1)p+=s*(t===0n?1n:0n);
      else if(d===-2)p+=s*(t===0n?1n:t===1n?-1n:0n);
      else p+=s*(t===0n?1n:t===1n?-2n:t===2n?1n:0n);
      return;
    }
    sub(i+1,e,s);sub(i+1,e+b.lens[i],-s);
  }
  sub(0,0n,1n);return p;
}
let seed=23;
function rand(b){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%b}
const tally={hosts:0,signs:0,curvatures:0,boxes:0,large:0,interior:0,exterior:0,insideSupport:0,outsideSupport:0};
for(const m of [4,5])for(let i=0;i<400;i++){
  const u=BigInt((m===4?34:25)+(i%4)), H=[u]; 
  for(let h=1;h<m-1;h++)H.push(u+BigInt(rand(130))*(i%4===0?10n**31n:1n));
  const sum=H.reduce((a,b)=>a+b,0n), top=H.reduce((a,b)=>a>b?a:b,0n);
  const a=BigInt(i%2),b=BigInt((i>>1)%2), l=BigInt(m-1)+a+b;
  const limit=m===4?3n*u/2n:2n*u+1n;
  const delta=BigInt(rand(5))-2n;
  H.push(i%5===0?10n**40n+sum:i%5===1?top:i%5===2?sum+l-limit+delta:i%5===3?top+BigInt(rand(9)):u);
  if(i>=320){
    for(let z=1;z<H.length;z++)H[z]=u+BigInt(i%4===0?0:rand(6));
    if(i%4===0)H[2]=u+1n;
  }
  for(let z=H.length-1;z>0;z--){const y=rand(z+1);[H[z],H[y]]=[H[y],H[z]]}
  const maxima=[...H].sort((a,b)=>a>b?-1:a<b?1:0), M=maxima[0];
  const w=[];
  if(a)w.push(1n);
  for(const high of H){if(w.length&&w.at(-1)!==1n)w.push(1n);w.push(high)}
  if(b)w.push(1n);
  const N=w.reduce((x,y)=>x+y,0n), h0=(N+1n)/2n, upper=(N+BigInt(w.length))/2n;
  const B=boxes(w), {n}=rankNumerator(w);
  const ext=!H.slice(1,-1).includes(M), early=N-2n*M<=limit;
  tally.hosts++;tally.boxes+=B.length;if(M>10n**20n)tally.large++;
  if(ext)tally.exterior++;else tally.interior++;
  if(m===5&&!ext&&!early){if(maxima[0]+maxima[1]-2n<maxima.slice(2).reduce((x,y)=>x+y-1n,0n))tally.insideSupport++;else tally.outsideSupport++}
  let neg=false;
  for(let j=h0+1n;j<=upper;j++){
    const d=coef(n,j,m-2);
    assert(d===B.reduce((acc,v)=>acc+boxDiff(v,j,1),0n), "different independent difference");
    if(m===4||u>=34n||!ext)assert(!(neg&&d>0n),"sign inversion");
    if(d<0n)neg=true;
    tally.signs++;
    if(ext||early||j===h0+1n)continue;
    let A=0n,R=0n;
    for(const box of B){const d2=boxDiff(box,j,2);if(box.high===m)A+=d2;else R+=d2}
    assert(A+R===coef(n,j,m-3),"different independent curvature");
    const v=u-1n,scale=2n**l;
    if(m===4){assert(2n*A<=scale*(-3n*v+34n),"four main bound");assert(R<=scale*32n,"four residual bound");}
    else {assert(4n*A<=scale*(-3n*v*v+296n),"five main bound");assert(R<=scale*(9n*u+119n),"five residual bound");}
    assert(A+R<0n,"failed strict concavity");
    tally.curvatures++;
  }
}
return tally;

})());
```


---

<a id="franja-baja"></a>

*Nota histórica de apoyo. El umbral 13 sustituye el corte global anterior.*

## Eureka 01 · Umbral 23 y resto finito con representantes hasta 239

Candidata del 4 de diciembre de 2026 para revisar junto con los paquetes de umbrales y reducción afín. Para cuatro altas alternantes basta u≥22 y para cinco basta u≥23, con o sin unos exteriores, en cualquier orden y sin límite sobre el máximo. Se conservan las bases sin Chen, la localización, las cajas de resto y la aproximación discreta-continua del paquete 34/25. No implica que el resto se haya completado.

## 1. Franja baja uniforme k≤2u+3

Sea r=4 o 5, n=r−1 el número de altas en los brazos, ℓ el número total de unos (3–5 para r=4, 4–6 para r=5), u el mínimo de todas las altas y k=W−M. Si k<0, solo se usan los signos exteriores. Para 0≤k≤2u+3, h≤u+1. Sea G=(1+q)^ℓ/(1−q)^n; para j<u se tiene p_j=G_j por las incrustaciones completas en las altas y los huecos distinguibles. Para cualquier j, p_j≤G_j contando todas las opciones formales, incluidas las inadmisibles, mediante una incrustación por subpalabra.

Al déficit u se descartan como máximo n(1+ℓ) opciones: una alta llega a cero o llega a 1 y se omite un 1 original. Al déficit u+1 se descartan como máximo n[n+ℓ+binom(ℓ,2)+(n−1)ℓ]: una alta no positiva da hasta n+ℓ elecciones por posición (todo a una alta, o una unidad adicional en otra posición); para una alta que llega a 1 se descartan las elecciones con omisión de unos (dos unos, o un 1 y un decremento en otra alta). Se permite doble contabilidad en la cota. Las elecciones conservadas identifican sus posiciones si no hay omisiones; si hay omisiones, todas las altas siguen siendo ≥2 y los huecos identifican los unos. Así G_(u+1)−p_(u+1)≤84 en r=4 y ≤172 en r=5. Las dos correcciones desplazadas no existen para h≤u y en h=u+1 puede aparecer a lo sumo una, de magnitud 1, con índice 0. Si E=(2−q)(1−q)G, entonces ΔQ_u≥E_u−2n(1+ℓ) y ΔQ_(u+1)≥E_(u+1)−2(G_(u+1)−p_(u+1))−1, usando p_u≤G_u. Para r=4, E_j=2^ℓ(j+2−ℓ/2) si j≥ℓ, y ambos límites son positivos para u≥22 (E_(u+1)≥180>169, E_u≥172>36). Para r=5 basta ℓ≥4 y los coeficientes E_j≥8j²+8j−8 para j≥3. Q crece en toda la banda.

Cuando k−h≤ceil(W/2), P_(k−h) no crece, por la propiedad del perfil de los dos brazos. Para índices anteriores k−h>ceil(W/2) usamos su desigualdad de reflexión P_i≤P_j si i≤min(j,W−j). Si h=0, P_1=2≥Q_0, y 1≤min(k,M). Para r=5, h=0 es el único caso antes de la mitad, pues W≥4u+4. Para r=4 con h≥1, W≥3u+3 da 2h≤u+1 y M≥u. Ponga s=min(2h,u−2) y J=s+6. Entonces J≤min(k−h,M+h): usamos J≤u+4 para el primer índice, y J≤2h+6≤u+h para el segundo. Contando pares con tres letras altas a partir de valor 2, sin llegar al límite de ninguna alta porque s≤u−2, resulta P_J≥G_s. Se tiene G_s≥2G_h por comparación de los coeficientes U_t=binom(t+2,2), trasladados por los monomios de (1+q)^ℓ. Si s=2h, para cada desplazamiento r′≤h use U_(2t)≥2U_t para t=h−r′≥1; si t=0, el primer índice es h≥1. Si s<2h, h≥11 y s≥2h−3. Para r′≤2 se tiene t≥9 y U_(2t−3)≥2U_t; para r′≥3, s−r′≥2t y t≥6. Por tanto D_h≥0 antes de la mitad. Después decrece estrictamente. Esto resuelve k≤2u+3 sin una cota sobre W adicional.

## 2. Curvatura para k≥2u+4

Con v=u−1 y los anchos λ_i=t_i−1, el nuevo margen en cuatro altas es g′≥2v−1, y en cinco g′≥2v−3. Usamos x=(λ₁−λ₂)/2, y=(λ₁+λ₂)/2, s=radio de soporte del residual continuo V.

Para r=4, y≥s. El desplazamiento común δ de las dos parejas tiene E|δ|≤3, como en la nota previa. En la pareja positiva de y, solo uno de y±δ puede contribuir, y vale a lo sumo |δ|, estrictamente menos si y>s y δ≠0. Los dos términos en x cuestan ≤2|δ|. Por tanto el coste total medio es ≤9, estricto si y>s (δ tiene varianza ℓ/4>0). Como g′≥2v−1, V(x)−V(y)≥v−1/2 y Δ²A/2^ℓ≤−2v+10. Si v≥22, esto más 32 da negativo. Si v=21 y g′≥2v, la margen mejora en una unidad y también da negativo. Si v=21 y g′=2v−1, λ₄=v implica y−s=λ₂−v+1/2>0; la anterior cota estricta de desplazamiento da Δ²F<0. Así r=4 queda cubierto para u≥22.

Para r=5: si y≥s, V(x)−V(y)≥(v−3/2)^2/2 por la cola cuadrática exacta. Si y<s, sea d=s−y∈[0,v/2], pues λ₁+λ₂≥λ₃+λ₄. Tenemos s−x≥v+d. La fórmula por inclusión–exclusión para el volumen de tres intervalos, a distancia v+d de la punta, solo activa términos simples; no activa dos, porque v+d<2v. Así V(s−(v+d))≥[(v+d)^2−3d²]/2. Restar V(y)=d²/2 y usar la monotonía de V en la semirrecta positiva da V(x)−V(y)≥v²/2+vd−3d²/2≥v²/2. En ambos casos Δ²A/2^ℓ≤−(v−3/2)^2+74 por la aproximación discreta previa. Al sumar 9u+119 del resto se obtiene −(u−5/2)^2+9u+193, estrictamente negativo para u≥23. El caso exterior reduce al r=4 ya cubierto. Los signos exteriores del lema de localización concluyen.

## 3. Verificación y alcance

En el programa de la nota 34/25, cambiar los mínimos de generación a 22/23, el corte bajo a 2u+3, la condición de signos para cinco altas exteriores a u≥23 y las cotas principales a A≤scale·(−2v+10) y 4A≤scale·(−(2v−3)^2+296). Se ejecutaron 800 huéspedes, 3.199 diferencias y 1.044 curvaturas, concordantes en ambos métodos exactos. El cambio de discretización no requiere interpolación ni redondeo numérico.

Si se confirman juntos el umbral 23 y la reducción afín de mínimo fijo, basta u=2,…,22 y altas de representantes ≤9·22+41=239 (240 solo para evaluar el primer paso de una trayectoria). Los certificados de u=2 y u=3 están ejecutados. Fuera de estos controles, u=4,…,22 todavía no está verificado en su totalidad. El umbral y la reducción necesitan dictamen independiente.


---

<a id="implementacion"></a>

*Anexo de implementación anterior. Ejecutar el verificar.js de la raíz para el certificado actual.*

## Eureka 01 · Ejecución rápida del resto, mínimos u=2,…,12

Implementación optimizada de la reducción afín, pendiente de auditoría independiente junto con el umbral 13. No modifica la enumeración matemática. Ejecutar Node.js con el mínimo u como primer argumento. Añadir --identity-check si también se quieren las pruebas de reducción independientes con partes enormes.

El método conserva la vista densa para controles, pero en el recorrido usa el numerador (1−q)^5 F como un polinomio disperso de exponentes afines en las cinco partes altas. Para cada orden débil de esas partes, la incrustación voraz selecciona los mismos términos. En cada monomio, cada parte alta aparece a lo sumo una vez: una cota superior seleccionada o un máximo saltado en un único bloque, disjunto de los demás. El exponente es sum(mask)+c; los +1 de extremos no unitarios y el numerador residual aportan a lo sumo cinco, y los unos originales a lo sumo cuatro, así que 0≤c≤9. Se codifica como 16·mask+c. Una alta elegida se trata siempre como intervalo, incluso si es unitario; el numerador de un intervalo unitario sigue siendo válido. La tabla por máscara acumula exactamente los binomios truncados necesarios para las cuatro diferencias. Todas las evaluaciones son enteras: el total absoluto de coeficientes del numerador está acotado por 2^9·2^5 por las cajas y la expansión en cada caja, y los argumentos de la tabla son ≤410. Los acumulados y productos quedan por debajo de 2^53. Los cocientes para suelo/techo de cruces tampoco pueden redondear a un entero erróneo: sus numeradores tienen valor muy menor que 2^52 y la distancia de un cociente no entero al entero más próximo es ≥1/|denominador|.

Se contrastaron 8.192 huéspedes en 479 plantillas con la recurrencia densa, en cada versión. En u=4 y u=5 se usó la primera implementación dispersa sin tabla por máscara; desde u=6 se usó la versión tabulada de abajo. El número de representantes coincidió con el recuento independiente por órbitas. Cada 4.096 rayos se coteja la pendiente cacheada con sus dos evaluaciones directas. Saltar pares con d_i≥d_j es válido porque la pendiente es estrictamente decreciente (nula en el caso estático).

| u | Estáticos de déficit bajo | Rayos enteros | Empate en el mínimo | Total comprobado |
|---:|---:|---:|---:|---:|
| 4 | 285.430 | 1.424.124 | 52.785 | 1.762.339 |
| 5 | 357.454 | 2.186.023 | 74.888 | 2.618.365 |
| 6 | 439.661 | 3.207.424 | 102.439 | 3.749.524 |
| 7 | 533.393 | 4.539.177 | 136.036 | 5.208.606 |

No apareció una inversión de signo. Ya estaban ejecutados u=2,3. Quedan u=8,…,12: 63.673.645 representantes, 57.645.246 de ellos rayos. Esto no equivale a haber cerrado la familia.

```javascript

function denseRanks(w) {
  const sums = [new Float64Array([0, 1])];
  for (let i = 0, N = 0; i < w.length; i++) {
    N += w[i];
    const f = new Float64Array(N + 1);
    f[0] = 1;
    let low = 1;
    for (let p = i; p >= 0; p--) {
      const high = w[p];
      if (low > high) continue;
      const prefix = sums[p];
      for (let j = low; j <= N; j++) {
        const hi = Math.min(j - low + 1, prefix.length - 1);
        const lo = Math.min(Math.max(0, j - high), prefix.length - 1);
        f[j] += prefix[hi] - prefix[lo];
      }
      low = high + 1;
    }
    const prefix = new Float64Array(N + 2);
    for (let j = 0; j <= N; j++) prefix[j + 1] = prefix[j] + f[j];
    sums.push(prefix);
  }
  const last = sums.at(-1), ranks = [];
  for (let j = 1; j < last.length; j++) ranks.push(last[j] - last[j - 1]);
  return ranks;
}
function centralDiffsDense(w) {
  const f = denseRanks(w), N = f.length - 1, d = [];
  for (let j = Math.ceil(N / 2) + 1; j <= Math.floor((N + w.length) / 2); j++) d.push(f[j] - f[j - 1]);
  return d;
}
// Exponents are encoded by 16*mask(high slots)+constant; constants <= 9.
const templates=new Map();
const least=Array.from({length:32},(_,i)=>i&-i);
const idx=Array.from({length:32},(_,i)=>31-Math.clz32(least[i]));
const C3=Array.from({length:800},(_,i)=>i*(i+1)*(i+2)/6); // used as C(z+3,3) at z+1
function cmp(a,b){return a<b?0:a>b?2:1;}
function templ(w){
  let key=0;for(let i=0;i<9;i+=2)for(let j=i+2;j<9;j+=2)key=3*key+cmp(w[i],w[j]);
  const cached=templates.get(key);if(cached)return cached;
  const N=9, T=Array.from({length:N+1},()=>new Map()), M=new Int8Array(N+1);T[N].set(0,1);
  function put(out,e,c){out.set(e,(out.get(e)??0)+c);}
  function trans(out,src,off,k,sign){
    let c=sign;for(let j=0;j<=k;j++){for(const [e,v] of src)put(out,e+off+j,c*v);if(j<k)c=-c*(k-j)/(j+1);}
  }
  for(let i=8;i>=0;i--){
    M[i]=M[i+1]+(i%2===0?1:0);
    trans(T[i],T[N],0,M[i],1);let prev=-1;
    for(let j=i;j<9;j++)if(prev<0||w[j]>w[prev]){
      const power=M[i]-M[j+1];
      if(j%2)trans(T[i],T[j+1],1,power,1);
      else{
        const L=(prev<0?0:prev%2?1:(16<<(prev/2)))+1,X=(16<<(j/2))+1;
        trans(T[i],T[j+1],L,power-1,1);
        trans(T[i],T[j+1],X,power-1,-1);
      }
      prev=j;
    }
  }
  const slots=Array.from({length:32},()=>[]);
  for(const [e,c] of T[0])if(c)slots[e>>4].push(e&15,c);
  const out=[];
  for(let m=0;m<32;m++){
    const slot=slots[m];if(!slot.length)continue;
    const values=new Float64Array(410);
    for(let i=0;i<slot.length;i+=2){
      const offset=slot[i]+3, coeff=slot[i+1];
      for(let j=offset;j<values.length;j++)values[j]+=coeff*C3[j-offset+1];
    }
    out.push(m,values);
  }
  templates.set(key,out);return out;
}
const sums32=new Int32Array(32);
function centralDiffs(w){
  const high=[w[0],w[2],w[4],w[6],w[8]], t=templ(w);
  for(let m=1;m<32;m++)sums32[m]=sums32[m^least[m]]+high[idx[m]];
  const J=Math.ceil((sums32[31]+4)/2)+1;
  let a=0,b=0,c=0,d=0;
  for(let i=0;i<t.length;i+=2){
    const z=J-sums32[t[i]];
    if(z>=-3){
      const T=t[i+1];
      if(z>=0)a+=T[z+3];
      if(z>=-1)b+=T[z+4];
      if(z>=-2)c+=T[z+5];
      d+=T[z+6];
    }
  }
  return [a,b,c,d];
}
function alternating(highs) {
  return [highs[0], 1, highs[1], 1, highs[2], 1, highs[3], 1, highs[4]];
}


function negativeRange(d,s){
  if(s>0)return [0,Math.floor((-d-1)/s)];
  if(s<0)return [Math.max(0,Math.ceil((d+1)/(-s))),Infinity];
  return d<0?[0,Infinity]:[1,0];
}
function verifyFixedMinimum(u){
  const count={u,lowDeficit:0,affineRays:0,tiedMinimum:0,differences:0};
  const W=[0,1,0,1,0,1,0,1,0], shifted=[0,1,0,1,0,1,0,1,0], S=u+4, K=2*S+2*u+9;
  const basis = new Map();
  function raySlope(w){
    const p=w.indexOf(u), parity=w.reduce((x,y)=>x+y,0)%2;
    const key=p*2+parity;
    if(!basis.has(key)){
      const sample=alternating(Array.from({length:5},(_,i)=>2*i===p?u:u+6));
      if(parity!==u%2)sample[p===0?2:0]++;
      const d0=centralDiffs(sample),d1=centralDiffs(sample.map(x=>x>u?x+1:x));
      basis.set(key,d1.map((v,i)=>v-d0[i]));
    }
    return basis.get(key);
  }
  function permutations(sorted, branch, mask=0, i=0){
    if(i===5){
      for(let j=0;j<2;j++){
        if(W[2*j]<W[8-2*j])break;
        if(W[2*j]>W[8-2*j])return;
      }
      const d=centralDiffs(W);
      let slope=[0,0,0,0];
      if(branch==="affineRays"){
        slope=raySlope(W);
        if(slope.some((x,j)=>j>0&&x>=slope[j-1]))throw Error("bad curvature slope");
        if(count.affineRays%4096===0){
          for(let l=0;l<9;l+=2)shifted[l]=W[l]+(W[l]>u?1:0);
          const d1=centralDiffs(shifted);if(d1.some((x,i)=>x-d[i]!==slope[i]))throw Error('slope mismatch');
          count.differences+=d1.length;
        }
      }
      for(let j=0;j<d.length;j++)for(let h=j+1;h<d.length;h++){
        if(d[j]>=d[h])continue; // the slope vector is decreasing (or zero for a static case)
        const [l1,r1]=negativeRange(d[j],slope[j]);
        const [l2,r2]=negativeRange(-d[h],-slope[h]);
        if(Math.max(l1,l2)<=Math.min(r1,r2))
          throw Error(JSON.stringify({W,branch,d,slope,first:j,second:h,t:Math.max(l1,l2)}));
      }
      count[branch]++;
      count.differences+=d.length;
      return;
    }
    let previous=-1;
    for(let p=0;p<5;p++){
      if((mask&(1<<p))||sorted[p]===previous)continue;
      previous=sorted[p];
      W[2*i]=sorted[p];
      permutations(sorted,branch,mask|(1<<p),i+1);
    }
  }
  for(let k=0;k<=K;k++){
    const T=Math.max(u+1,k+1),G=k-S;
    for(let D=u+1;D<=T;D++)for(let C=D;C<=T;C++)for(let B=C;B<=T;B++){
      const A=B+C+D-G;
      if(A<B)continue;
      permutations([u,D,C,B,A],k<2*S+6?"lowDeficit":"affineRays");
    }
  }

  const twoSmallWeight=2*u+4;
  for(let C=u;C<=u+2;C++)for(let d=0;d<=twoSmallWeight+C;d++){
    const cap=Math.max(C+1,Math.ceil((twoSmallWeight+C+7-d)/2));
    for(let B=C;B<=cap;B++)permutations([u,u,C,B,B+d],"tiedMinimum");
  }
  for(let k=0;k<=2*twoSmallWeight+7;k++){
    const cap=Math.max(u,k+1);
    for(let C=Math.max(u+3,k-twoSmallWeight);C<=cap;C++)for(let B=C;B<=cap;B++){
      permutations([u,u,C,B,B+C+twoSmallWeight-k],"tiedMinimum");
    }
  }
  return count;
}

function rankNumerator(w) {
  function add(p,e,c) {
    const v=(p.get(e)??0n)+c;
    if(v===0n)p.delete(e);else p.set(e,v);
  }
  function shiftBinomial(target, source, shift, power, scale) {
    let c=scale;
    for(let i=0;i<=power;i++){
      for(const [e,v] of source)add(target,e+shift+BigInt(i),c*v);
      if(i<power)c=-c*BigInt(power-i)/BigInt(i+1);
    }
  }
  const tails=Array(w.length+1);
  tails[w.length]={m:0,n:new Map([[0n,1n]])};
  for(let i=w.length-1;i>=0;i--){
    const m=tails[i+1].m+Number(w[i]>1n),n=new Map();
    shiftBinomial(n,tails[w.length].n,0n,m,1n);
    let r=0n;
    for(let j=i;j<w.length;j++){
      const cap=w[j];
      if(cap<=r)continue;
      const child=tails[j+1],power=m-child.m;
      if(cap===r+1n)shiftBinomial(n,child.n,cap,power,1n);
      else {
        shiftBinomial(n,child.n,r+1n,power-1,1n);
        shiftBinomial(n,child.n,cap+1n,power-1,-1n);
      }
      r=cap;
    }
    tails[i]={m,n};
  }
  return tails[0];
}




const chosenU=Number(process.argv[2]??2);
if(!Number.isInteger(chosenU)||chosenU<2||chosenU>12)throw Error('u must be an integer from 2 through 12');
console.log(verifyFixedMinimum(chosenU));
if(process.argv.includes('--identity-check')) console.log((() => {

const min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
function coeffDiff(w,ranks){
  const {m,n}=rankNumerator(w);
  return ranks.map(j=>{
    let sum=0n;
    for(const [e,z] of n)if(e<=j){
      let b=1n;
      for(let d=1n;d<=BigInt(m-2);d++)b=b*(j-e+d)/d;
      sum+=z*b;
    }
    return sum;
  });
}
function vector(w){
  const N=w.reduce((x,y)=>x+y,0n), J=[];
  for(let j=(N+1n)/2n+1n;j<=(N+9n)/2n;j++)J.push(j);
  return coeffDiff(w,J);
}
function reduceHigh(sorted,u,S){
  const [a,b,c,d]=sorted;
  const g=b+c+d-a;
  const t=min(d-u-1n,(g-S-6n)/2n);
  let [A,B,C,D]=sorted.map(x=>x-t), G=Gof(A,B,C,D);
  const K=2n*S+2n*u+9n;
  let t3=0n;
  if(G+S>K){
    if(D!==u+1n)throw Error("bad four-part boundary");
    const lim=S+2n*D+6n;
    t3=min((C-D-1n)/2n,(G-lim)/2n);
    A-=2n*t3;B-=2n*t3;C-=2n*t3;G=Gof(A,B,C,D);
  }
  if(G+S>K)throw Error("deficit exceeds reduced bound");
  const T=max(u+1n,G+S+1n);
  B=min(B,T);C=min(C,T);D=min(D,T);
  A=B+C+D-G;
  if(!(A>=B&&B>=C&&C>=D&&D>u&&A<=9n*u+41n&&Gof(A,B,C,D)>=S+6n))
    throw Error("uncovered representative");
  return {parts:[A,B,C,D],t,t3};
}
function Gof(a,b,c,d){return b+c+d-a}
let seed=991;
function rand(b){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>10)%b}
const tally={affineCases:0,affineDifferences:0,threePartMoves:0,lowDeficitCases:0,lowDeficitDifferences:0};
for(let z=0;z<768;z++){
  const u=BigInt(6+rand(28)),S=u+4n,huge=10n**57n+BigInt(rand(999)),order=[0,1,2,3,4];
  for(let i=4;i>0;i--){const j=rand(i+1);[order[i],order[j]]=[order[j],order[i]]}
  const host=parts=>{
    const H=[0n,0n,0n,0n,0n];
    H[order[4]]=u;
    parts.forEach((v,i)=>{H[order[i]]=v});
    return alternating(H).map(BigInt);
  };
  if(z%4===0){
    const k=BigInt(rand(Number(2n*S+6n))),G=k-S,T=max(u+1n,k+1n);
    const D=huge,C=2n*huge,B=3n*huge,A=B+C+D-G,A2=3n*T-G;
    const indices=(M)=>Array.from({length:Number(k/2n+1n)},(_,i)=>M+k+1n-BigInt(i));
    const a=coeffDiff(host([A,B,C,D]),indices(A));
    const b=coeffDiff(host([A2,T,T,T]),indices(A2));
    if(String(a)!==String(b))throw Error("low deficit not invariant");
    tally.lowDeficitCases++;tally.lowDeficitDifferences+=a.length;
    continue;
  }
  let A,B,C,D;
  if(z%4===1){
    D=huge;C=2n*huge;B=3n*huge;
    const G=S+6n+BigInt(rand(2));
    A=B+C+D-G;
  }else if(z%4===2){
    D=u+1n;C=huge;B=2n*huge;A=B+BigInt(rand(Number(u+5n)));
  }else{
    D=u+1n;C=u+3n;B=huge;A=B+BigInt(rand(Number(u-5n)));
  }
  const simultaneous=z%3===0?10n**59n+BigInt(z):BigInt(rand(10));
  const parts=[A,B,C,D].map(x=>x+simultaneous);
  const r=reduceHigh(parts,u,S);
  const d0=vector(host(r.parts)),d1=vector(host(r.parts.map(x=>x+1n)));
  const slope=d1.map((v,i)=>v-d0[i]);
  if(String(centralDiffs(host(r.parts).map(Number)).map(BigInt))!==String(d0))throw Error("independent representative mismatch");
  for(const s of [0n,1n,10n**42n+2n]){
    const direct=vector(host(parts.map(x=>x+s))),expected=d0.map((v,i)=>v+(r.t+s)*slope[i]);
    if(String(direct)!==String(expected))throw Error("affine family reduction mismatch");
    tally.affineDifferences+=direct.length;
  }
  tally.affineCases++;
  if(r.t3)tally.threePartMoves++;
}
return tally;

})());
```


---

<a id="numerador"></a>

*Anexo de implementación anterior. Ejecutar el verificar.js de la raíz para el certificado actual.*

## Eureka 01 · Verificador exacto de signos por intervalos

Prototipo independiente del barrido del 3 de diciembre de 2026. En un huésped fijo con cinco partes altas devuelve todos los intervalos enteros de signos de la diferencia de rangos, aunque el peso tenga muchos dígitos. Una bajada seguida de una subida refuta la unimodalidad para ese huésped. Una ejecución favorable acredita solo el huésped introducido.

## Identidad y criterio

Sea F_v el polinomio de rangos de un sufijo v, m(v) su número de posiciones de tamaño mayor que 1 y N_v=(1−q)^m(v) F_v. Al situar codiciosamente la primera letra, el índice j admite los valores entre r+1 y v_j, donde r es el máximo previo. Cada valor deja el mismo sufijo. Una letra única aporta un monomio. Un intervalo aporta (q^(r+1)−q^(v_j+1))/(1−q). En el segundo caso v_j es alta, por lo que su denominador se absorbe al calcular N_v con los numeradores de los sufijos. Toda la aritmética de grados y coeficientes usa enteros.

Si m≥2, la diferencia hacia atrás de F tiene coeficientes Σ_{e≤j} N_e binom(j−e+d,d), con d=m−2. Al ordenar los exponentes e del numerador, el conjunto activo es constante en cada intervalo de índices. Allí la expresión es un polinomio de grado como máximo d, cúbico para cinco altas. La diferencia hacia atrás, dentro del mismo intervalo, reemplaza d por d−1. Se hallan recursivamente los signos de esa diferencia en [l+1,r]. Cada tramo de signo fijo da un bloque monótono de valores, y dos búsquedas binarias exactas separan negativos, ceros y positivos, invirtiendo la orientación si procede. La recursión excluye las comparaciones de un polinomio a través del punto de cambio de términos activos. Cada grado se verifica sin punto flotante ni una tabla por rango. Para m=1 la diferencia es el numerador disperso, y para m=0 el polinomio de rangos es un intervalo.

Referencias del contexto: un piloto previo y [recurrencia de colocación extrema de Zhanhe Zhang](https://papers.ssrn.com/sol3/Delivery.cfm/7397439.pdf?abstractid=7397439&mirid=1).

## JavaScript

Entradas: arreglo de BigInt positivos. Salida de rankDifferenceRuns: intervalos [primero,último,signo] inclusivos sobre 0,…,peso. El índice 0 es el coeficiente constante comparado con 0. Dos intervalos vecinos con el mismo signo se fusionan.

```javascript
function rankNumerator(w) {
  function add(p,e,c) {
    const v=(p.get(e)??0n)+c;
    if(v===0n)p.delete(e);else p.set(e,v);
  }
  function shiftBinomial(target, source, shift, power, scale) {
    let c=scale;
    for(let i=0;i<=power;i++){
      for(const [e,v] of source)add(target,e+shift+BigInt(i),c*v);
      if(i<power)c=-c*BigInt(power-i)/BigInt(i+1);
    }
  }
  const tails=Array(w.length+1);
  tails[w.length]={m:0,n:new Map([[0n,1n]])};
  for(let i=w.length-1;i>=0;i--){
    const m=tails[i+1].m+Number(w[i]>1n),n=new Map();
    shiftBinomial(n,tails[w.length].n,0n,m,1n);
    let r=0n;
    for(let j=i;j<w.length;j++){
      const cap=w[j];
      if(cap<=r)continue;
      const child=tails[j+1],power=m-child.m;
      if(cap===r+1n)shiftBinomial(n,child.n,cap,power,1n);
      else {
        shiftBinomial(n,child.n,r+1n,power-1,1n);
        shiftBinomial(n,child.n,cap+1n,power-1,-1n);
      }
      r=cap;
    }
    tails[i]={m,n};
  }
  return tails[0];
}

function rankDifferenceRuns(w) {
  const N=w.reduce((a,b)=>a+b,0n),{m,n}=rankNumerator(w);
  if(!m)return {runs:N?[[0n,0n,1],[1n,N,0]]:[[0n,0n,1]],knots:0,evaluations:0};
  return differenceRuns(n,N,m-2);
}

function differenceRuns(n,N,degree) {
  const terms=[...n].sort(([a],[b])=>a<b?-1:a>b?1:0);
  const runs=[];
  let evaluations=0;
  let knots=0;
  function push(out,lo,hi,s) {
    if(lo>hi)return;
    const last=out.at(-1);
    if(last&&last[1]+1n===lo&&last[2]===s)last[1]=hi;
    else out.push([lo,hi,s]);
  }
  function choose(n,k){
    let c=1n;
    for(let i=1;i<=k;i++)c=c*(n-BigInt(i-1))/BigInt(i);
    return c;
  }
  function first(lo,hi,pred) {
    let a=lo,b=hi+1n;
    while(a<b){
      const mid=(a+b)/2n;
      if(pred(mid))b=mid;else a=mid+1n;
    }
    return a;
  }
  const sign=v=>v<0n?-1:v>0n?1:0;
  const active=[];
  function value(j,d) {
    evaluations++;
    let t=0n;
    for(const [e,c] of active)t+=c*choose(j-e+BigInt(d),d);
    return t;
  }
  function interval(lo,hi,d) {
    const out=[];
    const x=value(lo,d);
    push(out,lo,lo,sign(x));
    if(lo===hi)return out;
    if(!d){push(out,lo+1n,hi,sign(x));return out;}
    for(const [l,r,s] of interval(lo+1n,hi,d-1)){
      if(!s){push(out,l,r,sign(value(l,d)));continue;}
      const orientation=BigInt(s);
      const a=first(l,r,j=>orientation*value(j,d)>=0n);
      const b=first(a,r,j=>orientation*value(j,d)>0n);
      push(out,l,a-1n,-s);
      push(out,a,b-1n,0);
      push(out,b,r,s);
    }
    return out;
  }
  if(degree<0){
    // With m=1, (1-q)F equals the sparse numerator itself.
    let low=0n;
    for(const [e,c] of terms){
      if(e>N)break;
      push(runs,low,e-1n,0);push(runs,e,e,sign(c));low=e+1n;
      knots++;
    }
    push(runs,low,N,0);
    return {runs,knots,evaluations};
  }
  let start=0n;
  for(let i=0;i<terms.length&&start<=N;i++){
    const [e,c]=terms[i];
    if(start<e)push(runs,start,e-1n<N?e-1n:N,0);
    if(e>N){start=N+1n;break;}
    active.push([e,c]);knots++;
    const next=terms[i+1]?.[0]??(N+1n), end=next-1n<N?next-1n:N;
    for(const [lo,hi,s] of interval(e,end,degree))push(runs,lo,hi,s);
    start=end+1n;
  }
  if(start<=N)push(runs,start,N,0);
  return {runs,knots,evaluations};
}

const u=10n**20n;
const w=[u+1n,1n,u+2n,1n,u+31n,1n,u+4n,1n,u+5n];
const {runs}=rankDifferenceRuns(w);
let seenNegative=false;
let unimodal=true;
for(const [lo,hi,s] of runs){
  console.log(lo.toString(),hi.toString(),s);
  if(seenNegative && s>0)unimodal=false;
  if(s<0)seenNegative=true;
}
console.log({unimodal});
```

Para ese ejemplo los signos son + en rango 0, 0 en rango 1, + desde 2 hasta 250000000000000000026 y − desde 250000000000000000027 hasta 500000000000000000047. El modo es único en 250000000000000000026. Se usaron 81 puntos de cambio y 2.376 evaluaciones exactas de polinomio.

## Comprobaciones

- Comparé 124.053 signos en 6.405 huéspedes con una recurrencia densa independiente que sitúa la última letra lo más a la derecha. Cubrí todos los huéspedes en {1,2,3} con longitud 0–7 y todos los alternantes con cinco altas en 2–6. Para 364 de los primeros, además enumeré y dedupliqué literalmente todos los subanfitriones.
- Comparé el clasificador de signos con barrido directo de 1.500 numeradores sintéticos con coeficientes positivos y negativos, grados locales −1 a 4 y 90.424 índices. Incluyó 497 perfiles con bajada seguida de subida y 17.369 ceros interiores.
- Ejecuté 81 huéspedes alternantes adicionales con partes dispares, empates, una alta igual a 2 o una alta mucho mayor. El mayor peso tenía 165 cifras. Ningún ejemplo certificó una bajada seguida de subida. El máximo de puntos de cambio en esos casos fue 171 y el máximo de evaluaciones exactas, 40.578.


---

<a id="siete-partes"></a>

## Antecedente: demostración analítica de siete partes, sin Chen

Se incluye la versión consolidada exacta en el ZIP (`base_siete_partes.md`). No es el objeto del nuevo dictamen.
