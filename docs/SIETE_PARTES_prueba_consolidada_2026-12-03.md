# Eureka 01 · Familia alternante de siete partes sin cota de déficit

3 de diciembre de 2026. **Versión analítica consolidada.** Incluye el caso extremo sin depender de Chen. Kimi revisó favorablemente el caso interior de la versión anterior; el nuevo lema de la sección 4 se incorpora para revisión separada. No se reivindica prioridad. No es una afirmación sobre todas las composiciones de siete partes ni sobre la conjetura general de Vatter.

## Encargo de arbitraje para Kimi o DeepSeek

Revisa la sección 4, que sustituye el uso de Chen por un lema directo. Comprueba las dos operaciones de eliminación, la deducción por signos y las seis filas del umbral. El resto de la prueba es la versión interior ya revisada por Kimi.

## Enunciado

Para todo $a,b,c,d\ge2$, la sucesión por peso de las subcomposiciones distintas bajo $(a,1,b,1,c,1,d)$ en orden de subpalabra generalizado es unimodal. No se acota el peso, el tamaño de las partes ni el déficit. Se distinguen los máximos alcanzados en un extremo de los máximos exclusivamente interiores; se admiten empates en ambos casos.

## 1. Identidad de pico y diferencias

Denotamos por $F_W(q)$ el polinomio de rangos del ideal de $W$ y por $R_W(q)=q^{|W|} F_W(q^{-1})$ su inversión. Escribimos $[t]=1+q+\cdots+q^{t-1}$ y $S_t=q[t]$. Los coeficientes fuera del soporte son cero.

Si uno de los extremos es máximo (también si hay empate), invertimos el huésped si hace falta para que acabe en $M$. Entonces $F_{(W,M)}=1+S_MF_W$: toda subpalabra no vacía se puede contar colocando su última letra en la posición final, de forma única como par prefijo/última letra. El prefijo $W$ tiene seis partes. Tiene la forma $(1,x,1,y,1,z)$ y su unimodalidad se demuestra en la sección 4. La convolución con un intervalo uniforme preserva la unimodalidad (Zhang y Zhang, lema 2.3); $S_MF_W$ empieza en rango 1 con coeficiente 1, por lo que añadir el 1 inicial tampoco la rompe.

En otro caso, por inversión se puede escribir el huésped como $(a,1,M,1,c,1,d)$ con $M>a,d$ y $M\ge c$. Sean $X=(a,1)$, $Y=(1,c,1,d)$, $A=a+1$, $B=c+d+2$, $p=R_XR_Y$, $s_i=[q^i]R_Y$, $L_i=p_i-p_{i-1}$, y $k=A+B-M$. Usaremos
$$
K=\min(B,a+c+2,a+d+3),\quad m=\max(a+1,c,d+1),\quad u=\min(a,c,d).
$$
Se tiene $M\ge m$ y $k\le K$. El peso total es $N=M+A+B$. La identidad de pico (Zhang y Zhang, ec. 2.2) da el polinomio invertido
$$
H_{rev}=([M]-q^M)p +q^{M+B}R_X+q^{M+A}R_Y.
$$
Para $j<M$, la diferencia en rango $j$ es $p_j\ge0$. Para $j>\lfloor N/2\rfloor$, es no positiva por el lema 2.2 de Zhang y Zhang aplicado al polinomio sin invertir. Así $k<0$ no requiere cálculo. Si $k\ge0$, solo queda $j=M+h$, $0\le h\le\lfloor k/2\rfloor$. En esa franja $h<B$ porque $k\le K\le B$, de modo que desaparece el término desplazado de $R_X$. Al multiplicar por $1-q$ resulta
$$
D_h=p_{M+h}-Q_h, \qquad Q_h=2p_h-p_{h-1}-s_{h-A}+s_{h-A-1}.
$$
De $R_X=(1+q)[a]+q^{a+1}$ sale $(1-q)R_X=1+q-q^a-q^{a+2}$. Por tanto,
$$
L_i=s_i+s_{i-1}-s_{i-a}-s_{i-a-2},\qquad
Q_h-Q_{h-1}=2s_h+s_{h-1}-s_{h-2}-2s_{h-a}.
$$
Para la segunda igualdad, se escribe $Q_h-Q_{h-1}=2L_h-L_{h-1}-s_{h-A}+2s_{h-A-1}-s_{h-A-2}$ y se cancelan los tres desplazamientos usando $A=a+1$.

## 2. Prueba analítica de las cuatro desigualdades

Sean $E=c+d$, $e=\max(c,d+1)$, $g=\max(c,d)$ y $t_i=s_i-s_{i-1}$, con $m=\max(a+1,e)$. El coeficiente $t_i$ se obtiene de $(1-q)R_Y$. Usamos las fórmulas
$$
\begin{aligned}
d\ge c:\quad R_Y &= [d]((1+q)^2[c]-q^c+q^{c+2})+q^{c+d+2},\\
d<c:\quad R_Y &= ((1+q)[c]-q^c)((1+q)[d]+q^{d+1})+q^{c+d+1}(1+q).
\end{aligned}
$$
La primera sale de añadir el máximo $d$ a $(1,c,1)$, la segunda de partir en $c$. Usando $(1-q)[v]=1-q^v$, expandimos $(1-q)^2R_Y$. Al dividir otra vez por $1-q$, cada grupo de monomios da sus sumas acumuladas. Una lista desplazada es cero antes del desplazamiento, toma los valores indicados y después permanece en su último valor.

La aportación común a $t_i$ es **(1,3,4)** desde 0 más **(2,3,4,3,4)** desde $E$. Se restan estas dos listas:

| Caso | Desde $c$ | Desde $d$ |
|---|---|---|
| $d\ge c$ | 2, 3, 3, 4 | 1, 3, 4 |
| $d<c$ | 2, 4 | 1, 2, 3, 4 |

### Consecuencias de las listas

- En $2\le i<E$, los $t_i$ son no crecientes, pues el término común es 4 y las listas restadas son no decrecientes. Para $i\le g-1$ son no negativos, porque como máximo se aplica una lista restada; también lo son hasta $\min(c,d)$, incluido el caso de igualdad.
- Si $d\ge c$: $t_{d-1}\le4$, $-1\le t_d\le1$, $t_{d+1}\le-2$, y $t_{d+2},t_{d+3}\le-1$. Si $d<c$: $t_{c-2}\le4$, $t_{c-1}\le3$, $t_c\le0$, $t_{c+1}\le-3$ y $t_{c+2}\le-2$. En este último caso la suma $t_{c-1}+t_c$ es 3 si $c-d=1$, 1 si $c-d=2$, y no positiva si $c-d\ge3$. Además, $t_i\ge3$ para $1\le i\le d$ cuando $d<c$.
- En $E$, $t_E=-2$, salvo $c=d=2$, en que vale $-1$. Los cuatro valores posteriores son $-1,0,-1,0$, y luego se anulan. Como $R_Y$ tiene grado $E+2$, se deduce $s_E=2$, $s_{E+1}=s_{E+2}=1$ y $3\le s_{E-1}\le4$. También $s_1=4$. Junto con el signo y la monotonía de $t_i$ hasta $E-1$, esto da $s_i\ge3$ para $1\le i\le E-1$, y $s_i$ es no creciente desde $e$.

### (1) $Q_h$ no decrece en la franja salvo el triple excepcional

Sea $1\le h$ y $2h\le K\le E+2$. Si $s$ no ha bajado hasta $h$, es inmediato por $\Delta Q_h=2(s_h-s_{h-a})+s_{h-1}-s_{h-2}$. Las únicas caídas que pueden aparecer hasta $\lfloor(E+2)/2\rfloor$ son las dos siguientes. En efecto, el punto medio solo alcanza el mayor de $c,d$ cuando su diferencia es a lo sumo 2. Si $d>c$ y la brecha es 1 o 2, $t_d=0$; si $c>d$ con brecha 1, $t_c=0$.

- $d=c$, $h=c+1$. La terna $(s_{h-2},s_{h-1},s_h)$ vale $(4c-4,4c-3,4c-5)$. De $2h\le a+c+2$ se deduce $a\ge c$, luego $s_{h-a}\le4$. Así $\Delta Q_h\ge8c-17>0$ si $c\ge3$. Si $c=2<a$, se tiene $s_{h-a}\le1$ y el límite inferior es 5.
- $c=d+2$, $h=c$. La terna vale $(4c-9,4c-7,4c-8)$. De $2h\le a+d+3$ se deduce $a\ge c-1$, luego $s_{h-a}\le4$. Así $\Delta Q_h\ge8c-22>0$.

### (3) $L_i\ge0$ para $1\le i\le m-2$

Si $m=a+1$, los dos índices restados en $L_i$ son negativos. Si $m=e$, se tiene $i\le e-2\le g-1$; en ese rango $s$ no decrece, y cada sumando restado tiene índice anterior al de su pareja positiva.

### (4) $L_i\le L_{i-1}$ para $m\le i<m+u$

La diferencia es $t_i+t_{i-1}-t_{i-a}-t_{i-a-2}$. De hecho, primero se prueba el signo en todo $m\le i<E$.

- Si $i>e$ e $i<E$, comparamos $t_i$ con $t_{i-a}$ y $t_{i-1}$ con $t_{i-a-2}$. Cuando el índice retrasado es al menos 2, usamos que los incrementos no crecen en $[2,E-1]$. Si es menor que 2, su valor es no negativo y el del índice no retrasado es no positivo.
- Si $i=e=d+1$ y $d\ge c$, la suma de los dos incrementos no retrasados es a lo sumo $-2+1$; los dos retrasados son no negativos por estar a lo sumo en $d-1$. Si $i=e=c$ y $d<c$, ambos retrasos son a lo sumo $c-2$. Si la suma no retrasada es positiva, la brecha es 1 o 2; entonces $1\le i-a\le c-2\le d$ y $t_{i-a}\ge3$, suficiente para dominarla. Aquí $i\ge m\ge a+1$.
- Si $E\le i<m+u$ y $m=a+1$, los índices retrasados son a lo sumo $u$ y sus incrementos no negativos. Los otros dos son no positivos, ya que $E-1\ge e$. Si $m=e$, para que exista algún $i\ge E$ es necesario $d\ge c$, $u=c$ e $i=E$: cuando $d<c$ se tiene $e+u\le E$ y cuando $d\ge c$ se tiene $e+u\le E+1$. En este caso $t_E+t_{E-1}\le-1$; los índices retrasados son a lo sumo $d$ y $d-2$, respectivamente, y su suma es al menos $-1$.

### (2) $L_i\le0$ para $i\ge m+u$

Pongamos $r=m+u$, $y=i-a$ y $z=i-a-2=y-2$. Para $i\ge r$ se tiene $y\ge3$, $z\ge1$. Queremos $s_i+s_{i-1}\le s_y+s_z$.

- Si $i=E$, el lado izquierdo es a lo sumo 6. Ambos retrasos pertenecen a $[1,E-1]$ y aportan al menos 3 cada uno.
- Si $i>E$, el lado izquierdo es a lo sumo 3. Si $y\le E-1$, ya basta $s_y\ge3$. Si $y\ge E$, se tiene $s_i\le s_y$. Cuando $z\ge e$, se tiene $s_{i-1}\le s_z$ por monotonía; si $1\le z<e$, basta $s_z\ge3$.
- Si $r\le i<E$, necesariamente $m=e$ y $u=a$. En efecto, si $u=c$ o $u=d$, resulta $r\ge E$. Si $m=a+1$ y $u=a$, resulta $d=a$ y $c\le a+1$, de nuevo $r\ge E$. Basta comprobar $i=r=e+a$, porque la parte anterior probó que $L$ no crece en todo $m\le i<E$. Como $a\ge2$ y $s$ no crece desde $e$, se obtiene
$$
L_r\le s_{e+2}+s_{e+1}-s_e-s_{e-2}
\le s_{e+2}+s_{e+1}-s_e-s_{e-3}.
$$
La última desigualdad usa $s_{e-2}\ge s_{e-3}$ (los rangos no superan $g-1$). Esta última expresión es no positiva si $t_e+t_{e-1}+t_{e-2}\le -2t_{e+1}-t_{e+2}$. Para $d\ge c$, los dos lados están acotados superior e inferiormente, respectivamente, por 3. Para $d<c$, el primero es a lo sumo 7 y el segundo al menos 8. Son las cotas leídas directamente de las listas.

## 3. Deducción de la unimodalidad

Exceptuemos por un momento $(2,2,2)$. Supongamos que $D_h\le0$ y que $h+1$ sigue en la franja. Sean $i=M+h+1\ge m+1$ y $D_{h+1}=p_i-Q_{h+1}$.

- Si $L_i\le0$, de (1) resulta $D_{h+1}\le D_h\le0$.
- Si $L_i>0$, por (2) se cumple $i<m+u$ y, como $M\ge m$, también $h+1<u$. Por (4), al retroceder desde $i$ hasta $m-1$, todos los $L_v$ de ese tramo son positivos: la comparación en $m$ enlaza con $m-1$. Por (3), todos los anteriores desde 1 son no negativos. Así $p_{M+h}=p_{i-1}\ge p_{h+1}$.
- Hasta grado $h+1<u$, las fórmulas de los brazos coinciden con la serie $(1+q)^3/(1-q)^3$ al multiplicarlas. Tiene coeficiente 1 en grado cero y $4r^2+2$ en grado $r\ge1$. Con $p_{-1}=0$, la segunda diferencia es estrictamente positiva incluso en $h=0,1$. Además $h<A$, de modo que la corrección de $s$ en $Q_h$ es cero. Se obtiene $p_{h+1}>2p_h-p_{h-1}=Q_h$. En conjunto, $p_{M+h}>Q_h$, contradicción con $D_h\le0$.

Por tanto, una diferencia central no positiva no va seguida de una positiva dentro de esa franja. En particular, una estrictamente negativa nunca va seguida de una positiva en toda la sucesión invertida, pues antes de la franja las diferencias son no negativas y después no positivas. La unimodalidad se conserva al invertir los coeficientes.

Para $(a,c,d)=(2,2,2)$ se tiene $K=6$, y los casos $k<0$ ya se resolvieron. Por multiplicación directa de los dos brazos se obtiene $p=(1,6,14,18,17,13,8,5,2,1)$ como lista de coeficientes y $(Q_0,Q_1,Q_2,Q_3)=(2,11,22,21)$. Restando $Q_h$ de $p_{9-k+h}$ se obtiene, para $k=0,\ldots,6$, respectivamente:
```text
[-1]
[0]
[3, -9]
[6, -6]
[11, -3, -17]
[15, 2, -14]
[16, 6, -9, -13]
```
Ninguno presenta un aumento después de una diferencia estrictamente negativa. La inversión del huésped cubre la otra posición del máximo interior. Si $M=c$, la identidad de pico sigue válida y no se introdujo ninguna desigualdad estricta entre los dos máximos interiores.

## 4. Prueba directa para el máximo en un extremo

**Lema auxiliar.** Los ideales de `(1,a,1,M,1,d)` y `(1,a,1,M,1,d,1)`, para $a,M,d\ge2$, son rank-unimodales. Para obtener el primer huésped tras quitar el máximo extremo de la familia del enunciado, basta renombrar las tres partes altas restantes.

### Reducción a un máximo central

Si una parte alta exterior es máxima, se puede quitar sola si está en un extremo, o junto con el 1 que tiene por fuera si está a un paso del extremo. Para justificar el segundo caso, por inversión basta escribir el huésped como $(X,B,1)$, con $B\ge2$ máximo del huésped. Aplicando la identidad de pico con $F_{(1)}=1+q$ y simplificando:
$$
F_{(X,B,1)}=1+q+q^2 K_B F_X,
\qquad K_B=2(1+q+\cdots+q^{B-2})+q^{B-1}.
$$
Los coeficientes de $K_B$ son positivos y logcóncavos; su convolución con una sucesión no negativa unimodal es unimodal (Vatter, proposición 2.3). Los coeficientes iniciales 1 y 1 son compatibles con el coeficiente 2 en grado 2. El caso de quitar solo $B$ usa la identidad de adjunción de la sección 1. Quitado un máximo exterior, quedan a lo sumo dos partes altas, separadas por un 1 y rodeadas por a lo sumo un 1 por lado. Cualquier máximo restante se puede quitar por una de las dos operaciones. El huésped vacío o de solo unos tiene polinomio de rangos de coeficientes constantes 1. Por tanto, en lo que sigue basta demostrar el lema para $M\ge a,d$, con empates permitidos.

### Franja y fórmulas de los brazos

Sea $\varepsilon=0$ sin el 1 final y $\varepsilon=1$ con él. Los brazos son $X=(1,a,1)$ e $Y=(1,d[,1])$, de pesos $A=a+2$ y $B=d+1+\varepsilon$. Sean $p=R_XR_Y$, $L_i=p_i-p_{i-1}$, $k=A+B-M$ y $u=\min(a,d)$. Los signos exteriores son los de la sección 1. En la franja $j=M+h$, $0\le h\le\lfloor k/2\rfloor$, tenemos $k\le u+3+\varepsilon$ y $h<\min(A,B)$ (para $\varepsilon=0$, $\lfloor(u+3)/2\rfloor\le u$; para $\varepsilon=1$, $\lfloor(u+4)/2\rfloor\le u+1$). No hay correcciones desplazadas, de modo que
$$
D_h=p_{M+h}-Q_h,\qquad Q_h=2p_h-p_{h-1}.
$$

Sean $s_i=[q^i]R_Y$, con valor cero fuera del soporte. Las identidades de adjunción y de pico dan
$$
(1-q)R_{(1,d)}=1+q-q^d-q^{d+2},\qquad
(1-q)R_{(1,d,1)}=(1+q)^2-q^d(2+q+q^3).
$$
Para $\varepsilon=0$, $s_0=1$, $s_1=\cdots=s_{d-1}=2$, $s_d=s_{d+1}=1$. Para $\varepsilon=1$, $s_0=1$, $s_1=3$, $s_i=4$ para $2\le i<d$, $s_d=2$ y $s_{d+1}=s_{d+2}=1$ (el tramo constante 4 es vacío si $d=2$). Usando la segunda identidad con $a$ en lugar de $d$,
$$
L_i=U_i-V_i,\qquad U_i=s_i+2s_{i-1}+s_{i-2},\qquad V_i=2s_{i-a}+s_{i-a-1}+s_{i-a-3}.
$$

### Signo y monotonía de las pendientes

- En $0\le i\le3$, $L_i\ge0$: $L_0=1$; $L_1$ vale 4 o 5; $L_2$ es al menos 4 o 9; y en $i=3$, $U_3\ge5$ o 8 mientras $V_3\le5$ o 7, respectivamente para $\varepsilon=0$ o 1.
- En $4\le i<a+d$, $U_i$ es no creciente (sus argumentos son al menos 2) y $V_i$ es no decreciente (sus argumentos son a lo sumo $d-1$). Por ello $L_i$ es no creciente en ese tramo.
- En $i\ge a+d$, $L_i\le0$. Si $i=d+2$, necesariamente $a=2$: $U_i$ vale 3 o 5 y $V_i$ es al menos 4 o 7. Si $i=d+3$, $a\in\{2,3\}$: $U_i$ vale 1 o 3 y $V_i$ es al menos 3 o 4. Si $i=d+4$, $U_i$ vale 0 o 1; en el segundo caso $d\le i-a\le d+2$, así que $V_i\ge2$. Después $U_i=0$.

### Monotonía del umbral

Para $0\le h<u$, los coeficientes son los de $(1+q)^{3+\varepsilon}/(1-q)^2$. Empiezan con $1,5,12,20,28,\ldots$ o $1,6,17,32,48,\ldots$, con incrementos finalmente constantes, de 8 o 16. Son convexos en ese tramo con $p_{-1}=0$. Por ello $Q_h-Q_{h-1}=2L_h-L_{h-1}\ge0$ para $1\le h<u$. Para $h\ge u$, la condición $2h\le u+3+\varepsilon$ deja las seis filas siguientes. Se obtienen sustituyendo las listas de $s_i$ en $U_i$ y $V_i$.

| $\varepsilon$ | $u$ | $h$ | Mínimo garantizado de $L_h$ | Máximo garantizado de $L_{h-1}$ |
|---|---|---|---|---|
| 0 | 2 | 2 | 4 | 4 |
| 0 | 3 | 3 | 5 | 7 |
| 1 | 2 | 2 | 9 | 5 |
| 1 | 2 | 3 | 6 | 9 |
| 1 | 3 | 3 | 11 | 11 |
| 1 | 4 | 4 | 12 | 15 |

Se excluye de la tabla el triple de parámetros $(\varepsilon,a,d)=(1,2,2)$. En la fila $\varepsilon=1,u=2,h=3$, si $d=2<a$, vale $U_3=8$, $V_3\le2$ y $L_2=9$; si $a=2<d$, vale $U_3\ge13$, $V_3=7$ y $L_2=9$. Todas las filas dan $2L_h\ge L_{h-1}$, por tanto $Q$ no decrece en la franja. Para la excepción, $p=(1,6,13,14,12,10,5,2,1)$. El déficit no negativo toma valores $k=0,\ldots,6$, y las listas de diferencias son:
```text
[-1]
[0]
[3,-9]
[8,-6]
[10,-1,-15]
[12,1,-10]
[11,3,-8,-5]
```
No hay una diferencia positiva después de una estrictamente negativa.

### Deducción

Fuera de la excepción, supóngase $D_h<0$ con $h+1$ en la franja y sea $i=M+h+1$. Si $L_i\le0$, la monotonía de $Q$ implica $D_{h+1}\le D_h<0$. Si $L_i>0$, la cota final fuerza $i<a+d$, y por $M\ge\max(a,d)$ se tiene $h+1<u$. La positividad inicial y la monotonía en $4\le i<a+d$ implican que todas las pendientes anteriores hasta $i$ son no negativas. En particular, $p_{M+h}\ge p_{h+1}$. La convexidad inicial da $p_{h+1}\ge2p_h-p_{h-1}=Q_h$, en contradicción con $D_h<0$.

Esto prueba el lema, y la adjunción del máximo extremo concluye la demostración del enunciado principal. Las seis filas y las dos excepciones pequeñas del documento se obtienen por aritmética directa; no se usa enumeración de partes sin cota ni un solver. Como control adicional, una comprobación independiente por primera posición admisible confirmó las dos formas del lema en 6.422 huéspedes con $2\le a,d\le14$ y $2\le M\le20$.

## Fuentes primarias

- Dictamen interno de Kimi sobre la versión interior

- Yibo Zhang y Zhanhe Zhang, *Rank-unimodality of one-descent composition ideals*, arXiv:2611.28619v2, lemas 2.1–2.3 y ec. (2.2): https://arxiv.org/pdf/2611.28619v2#page=4
- Lizhong Chen, *Rank-unimodality and tail log-concavity of composition ideals*, SSRN 7385218, afirma el resultado más general para todos los huéspedes de hasta seis partes. Se conserva como antecedente y no se usa en la prueba: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7385218
- Vincent Vatter, *An assortment of problems in permutation patterns*, arXiv:2602.16355v4, proposición 2.3 y conjetura 2.6: https://arxiv.org/abs/2602.16355v4


Trabajo relacionado: Ryutaro Yonezu, [preprint de la familia periódica bivaluada](https://aixiv.online/abs/2611.00543), DOI 10.5281/zenodo.23954556. Su enunciado indexado para alternancias pares se solapa con nuestro caso de cuatro partes altas iguales al añadir el último máximo. No se verificó el PDF y no se reivindica prioridad para las partes altas desiguales.
