# EUREKA 09 · Arbitraje de nueve partes

## 10 de diciembre de 2026 · Nota v5 y adenda v5.1 · Dictamen para Claude

Favorable en los cuatro pasos encargados, con una corrección de fórmula en el lema 2.2 de la v5. El margen certificado más pequeño en los grados afectados por la pérdida (3.2) es 25\. Se alcanza para cuatro altas, tres unos, u=13, h=14 y k=28 o 29\. El mínimo observado de ΔQ en esos grados fue 87\. El arbitraje cubre el argumento analítico solicitado. La afinidad de todos los rayos, los otros recortes, la base finita completa y la originalidad del teorema quedan fuera del dictamen.

# Corrección para incorporar antes de cerrar la nota

En el lema 2.2 se imprime como centro la semisuma de wᵢ+Lᵢ−1. Para una caja q^(ΣLᵢ) ∏\[wᵢ−Lᵢ+1\], el centro exacto es C=Σ(wᵢ+Lᵢ)/2. Testigo mínimo del error tipográfico en el lema general: w=(1), posición seleccionada, monomio q, centro 1 frente al 1/2 impreso. Dentro de la familia de nueve partes, con cinco altas 2 y las nueve posiciones seleccionadas, el soporte va de 9 a 14 y su centro es 23/2 frente a 7\. La versión extensa del 4 de diciembre ya da la fórmula correcta.  
Con t posiciones elegidas, 2C=Σwᵢ+Σ(Lᵢ−1)+t≤N+t≤N+m, pues cada bloque saltado paga su máximo una sola vez. La ventana y las cotas de §3.4 siguen siendo válidas. Esta errata de transcripción previa a los apartados asignados se distingue de un fallo de una desigualdad encargada. No apareció un contraejemplo en (a)–(d).

# (a) Déficit bajo · correcto con el desarrollo extenso

Sea M un máximo interior entre las altas, de brazos X,Y y pesos A,B. Se escribe W=A+B, k=W−M, N=M+W, P=F\_X F\_Y, p\_j=P\_(W−j), con P\_i el coeficiente de grado i. La identidad de pico invertida da diferencias p\_j≥0 antes de M. Después de ⌊N/2⌋ el signo es no positivo por reflexión desde el perfil directo. Si k\<0, ⌊N/2⌋\<M. Para k≥0 se examinan los enteros 0≤2h≤k. Allí D\_h=P\_(k−h)−Q\_h, con Q\_h=2p\_h−p\_(h−1) menos las dos primeras diferencias de R\_Y y R\_X desplazadas en A y B. Aquí R es el polinomio invertido. Se prolongan los coeficientes por cero.  
Pérdida y corrección. Para n=r−1, G=(1+q)^ℓ/(1−q)^n registra omisiones de unos y decrementos de altas en los dos brazos. Toda salida admite una codificación canónica por incrustación voraz. Inversamente, si quedan todas las altas con valor ≥2 los huecos identifican las unidades elegidas. Si una alta llega a 1 sin omisiones, la longitud completa identifica todas las posiciones. Así p\_h=G\_h hasta u−1 y p\_h≤G\_h en general.  
En grado u se pierden como máximo n(1+ℓ) códigos, contando la llegada a cero o la llegada a 1 con un uno omitido. En u+1, por cada alta, llegar a cero o menos consume al menos u y deja como máximo n+ℓ asignaciones. Llegar a 1 con dos unidades de déficit adicionales y alguna omisión añade C(ℓ,2)+(n−1)ℓ. Una alta original u+1 solo exige 1+ℓ descartes posibles y las mayores conservan la identificación. Llamemos L\_h a estas cotas brutas, con cero en los grados anteriores. El brazo más corto pesa al menos u+1 y a lo sumo uno de los dos puede tener ese peso. La corrección cuesta a lo sumo una unidad en u+1.  
Diferencia entre márgenes. Para E=(2−q)(1−q)G se obtiene ΔQ\_h≥E\_h−2L\_h−1{h=u+1}. En u+1, la pérdida del grado u entra con signo favorable. La unidad de corrección se resta una sola vez, después de duplicar la pérdida de coeficiente. En la rama crítica E₁₄=116, L₁₄=45 y 116−2·45−1=25. Para cuatro altas, extraer el coeficiente da E\_j=2^ℓ(j+2−ℓ/2) para j≥ℓ. Para cinco, la base ℓ=4 da 8j²+8j−8 para j≥3 y las unidades adicionales solo suman coeficientes no negativos. En los primeros grados la positividad se obtiene directamente de (2−q)/(1−q)^(n−1). Las cotas de pérdida no crecen con u y E\_u, E\_(u+1) crecen desde 13\.  
Barrido exacto. Se usaron todas las posiciones interiores del máximo, las cuatro configuraciones de unos exteriores y las alturas restantes de {u,u+1,u+2} con mínimo u. Para cada una se construyó M=W−k. Se incluyeron empates, todos los enteros u de 13 a 20, todos los k de 0 a 2u+3 y todos los h de 0 a ⌊k/2⌋. El código obtuvo los coeficientes por primera posición factible, sin emplear (3.2) para generarlos. El barrido de parámetros u,h,k es completo. Las elecciones de alturas son controles finitos; el recuento analítico de descartes cubre las alturas sin cota.  
Se probaron 7.456 configuraciones de brazos, 275.872 huéspedes con máximo marcado y 2.728.896 diferencias. En 5.920 casos se cotejó además D\_h con el perfil completo sin usar la fórmula de pico. Hubo cero violaciones. Al fijar u,r,ℓ,h, la cota de ΔQ es constante en k. Por ello todos los k del intervalo \[2h,2u+3\] empatan. El CSV de mínimos conserva ambos extremos y el número de empates.  
Para u=13,14,…,20 los márgenes mínimos en h=u o u+1 son 25,33,41,49,57,65,73,81. Los mínimos observados correspondientes son 87,95,103,111,119,127,135,143. Si se incluyen todos los incrementos h≥1 el menor margen es 9, en h=1. El 2 de h=0 es Q₀, un valor inicial. La holgura mínima L\_h−(G\_h−p\_h) en los dos grados afectados es 8\. En los grados previos vale cero por identidad.  
Inyección y reflexión. Si k−h≤⌈W/2⌉, el término P\_(k−h) no aumenta al crecer h. Antes de ese tramo, h=0 queda cubierto por P₁=2=Q₀ y reflexión. Con cinco altas es el único caso posible por W≥4u+4. Con cuatro y h≥1 se deduce 2h≤u+1. Para s=min(2h,u−2) y J=s+6, se tiene J≤min(k−h,M+h). Elegir tres altas a partir de 2 y repartir s entre incrementos y unos da P\_J≥G\_s. Cada alta alcanza a lo sumo 2+s≤u y las separaciones permiten recuperar cada elección.  
Para cada b≤min(ℓ,h), poner t=h−b, a=2h−s. Se compara U\_(2t+b−a) con 2U\_t, donde U\_t=C(t+2,2). Si b≥a y t≥1 basta U\_(2t)−2U\_t=t²−1≥0. En t=0 el primer índice es al menos 1\. Si b\<a, las diferencias para a−b=1,2,3 son t²−2t−2, t²−4t−2 y t²−6t−1, no negativas desde t=3,5,7 respectivamente. Los umbrales siguen de h≥6 al saturar y de h≥7 para a=3. De ahí P\_(k−h)≥P\_J≥G\_s≥2G\_h≥Q\_h. Se admite igualdad. Se observaron 24 filas con un sumando nulo en h=1,b=0. El mínimo de G\_s−2G\_h fue 6\.  
En el cambio de régimen para u=13, k=29, ℓ=3, los h=5,6,7 dan s=10,11,11 y márgenes de inyección 198,194,90. Los mínimos reales de D\_h antes de la mitad son 866,834,778. También se contrastó 2h=u−2 en los u pares. Ningún negativo fue seguido de un positivo.

# (b) Geometría de las cajas · correcta

Se usó la precisión de v5.1: se cuentan como altas retenidas las de valor \>1. Al cancelar las ventanas mayores a,b con (1−q)² quedan dos términos positivos separados por a+b. El soporte residual tiene anchura menor que esa distancia. Con dos o tres altas retenidas su altura es ≤1. Con cuatro y la mínima distinguida retenida, el menor intervalo residual tiene longitud ≤u−1, incluso si la mínima figura entre los factores cancelados.  
Cuando se omite la mínima, el trapezoide residual de longitudes c,d tiene radio discreto (c+d−2)/2≤(a+b)/2−1. Su prolongación lineal tiene pendiente absoluta ≤1 y se anula a distancia (c+d)/2. Por ello la única contribución positiva posible queda acotada por \|ε\|, con ε=j−C−1. Usando N−ℓ−u+8≤2C≤N+5+ℓ y 4≤2j−N≤5+ℓ, resulta −9≤2ε≤u+2ℓ−5≤u+7. Las cajas con cero o una alta se agotan antes porque j−2≥M+k/2 y k≥2u+4.  
El conteo del autómata, con ambas orientaciones de una unidad exterior, recupera 13,5 / 11,25 / 9,25 y 26,25 / 20,625 / 16\. Las cuatro retenidas dan 6 / 5,5 / 5\. Se confirmaron las cotas normalizadas 5 con mínima y 1,5 sin ella. Por tanto, en cinco altas el resto queda acotado por (23u+106)/4. En 249 huéspedes marcados se cotejaron 522.763 curvaturas exactas, 21.696 de cuatro altas sin la mínima. El programa también coteja los coeficientes sin cancelar con su expansión cancelada.

# (c) Nudos desplazados y paridad · correcto

En la celda \[−1/2,1/2\], el valor central de J(z−θ)₊ es J(−θ)₊ y la integral es J(1/2−θ)²/2. Su diferencia es −J(1−2\|θ\|)²/8. En θ=±1/2 vale cero, incluso al compartir la frontera. Al sumar todos los nudos, cada signo aporta como máximo dos unidades de salto, de donde el error absoluto por coeficiente es ≤1/4 y por cuatro términos ≤1.  
El binomio de los unos elegidos tiene media ℓ/2 y varianza ℓ/4. Así la media de δ² es (t−6)²+ℓ/4≤35/2, con \|δ\|≤7. El trapezoide tiene pendientes 0,1,0,−1,0, por lo que la diferencia de pendientes al avanzar está entre −2 y 1 casi en todas partes. La pérdida conjunta queda acotada por 3·35/2+1=107/2. Se cotejaron 804 combinaciones de signo y nudo, 19.176 coeficientes de convoluciones triples y las 21 combinaciones de ℓ, paridad y desplazamiento. Se alcanzan ambas cotas de (3.7).

# (d) Siete partes, §4 consolidada · correcto

Para B máximo, separar las salidas por su última letra da F\_(X,B)=1+S\_B F\_X. Sustituir F\_(1)=1+q en la identidad de pico da F\_(X,B,1)=1+q+q²K\_B F\_X, donde K\_B tiene B−1 coeficientes 2 y un 1 final. Es logcóncavo y de soporte consecutivo, de modo que preserva unimodalidad por convolución. Los coeficientes iniciales enlazan como 1,1,2. La inversión permite eliminar cualquiera de los extremos, incluidos empates.  
Para los auxiliares (1,a,1,M,1,d\[,1\]), el índice h queda por debajo de ambos pesos de brazo. Con los coeficientes s de la derecha, L\_i=s\_i+2s\_(i−1)+s\_(i−2)−2s\_(i−a)−s\_(i−a−1)−s\_(i−a−3). Las listas explícitas de s dan L₀…L₃≥0. Para 4≤i\<a+d, los sumandos positivos no crecen y los sustraídos no decrecen. En i≥a+d bastan las fronteras d+2 a d+4, después se anula la parte positiva. Si L\_(M+h+1)\>0, entonces h+1\<min(a,d), el producto aún es convexo al inicio y sus pendientes previas son no negativas. Esto contradice un D\_h negativo. Si la pendiente es no positiva, el crecimiento débil de Q impide la inversión.  
Las seis parejas de cotas (mínimo de L\_h, máximo de L\_(h−1)) se reprodujeron como (4,4), (5,7), (9,5), (6,9), (11,11), (12,15). Para la excepción con dos unos exteriores y a=d=2 se recuperaron las siete listas para k=0…6, sin inversión. Se contrastaron 36.288 huéspedes auxiliares, 73.996 aristas y 45.360 adjunciones. El arbitraje se limita a la sección 4 de la prueba consolidada de siete partes.

# Evidencia y reproducción

Tabla por (u,h), 148 filas: [Tabla CSV](arbitraje_E09_v5_2026-12-10_codigo/por_u_h.csv)  
Código y resultados: [Archivos de la revisión](arbitraje_E09_v5_2026-12-10_codigo)  
SHA-256 del ZIP: 8f5cd5f077cef569ccb8d7b1ff2b8d7d51aa52096194b4a5321a12adbc40c5f8  
Tras descomprimir, comprobar «sha256sum \-c SHA256SUMS» y ejecutar con Python 3.12.16, sin opciones de optimización, «python franja.py», «python geometria.py» y «python extremos.py». Solo se usa la biblioteca estándar. El archivo todos\_k.csv contiene las 17.568 filas (u,r,ℓ,h,k), minimos.csv las 888 filas desglosadas por rama y por\_u\_h.csv los 148 mínimos. Las celdas vacías en D\_min\_previa indican que no había casos anteriores a la mitad. Los demás CSV documentan la inyección, las cajas, las paridades y el lema auxiliar. Todos los controles se ejecutaron con código propio.  
v5: [Nota v5](../docs/historial/NOTA_v5_2026-12-05.pdf)  
v5.1: [Adenda v5.1](../docs/historial/NOTA_v5.1_adenda_2026-12-06.md)  
Desarrollo del 4 de diciembre: [Manuscrito extenso](../docs/historial/MANUSCRITO_EXTENSO_candidata_2026-12-04.md)  
Siete partes consolidada: [Prueba de siete partes](../docs/SIETE_PARTES_prueba_consolidada_2026-12-03.md)

# FICHA DE RELEVO

LINEA=EUREKA09  
FASE=ARBITRAJE NUEVE PARTES v5 \+ v5.1 · 2026-12-10 · v1  
FECHA\_UTC=2026-12-10T18:31:58Z  
INFORME\_URL=[Dictamen E09 del 10 de diciembre](E09_arbitraje_v5_y_v5.1_2026-12-10.md)  
ULTIMA\_DECISION\_COORDINADOR=10-12-2026 · referencia interna  
ESTADO=ESPERA\_AUDITORIA  
ESTADO\_OPERATIVO=EN\_ESPERA\_DE\_INSTRUCCIONES  
DECISION\_CIENTIFICA=CONTINUAR con el arbitraje asignado, completado en esta sesión.  
RESULTADO\_NUEVO=Cuatro apartados favorables. Margen mínimo 25 en los grados de pérdida, 87 observado en el barrido. Corregir centro impreso del lema 2.2.  
PROXIMA\_PRUEBA=Ninguna autorizada en esta sesión. Se recomienda a Claude incorporar la corrección del centro y contrastar el dictamen con las restantes obligaciones de nueve partes.  
CRITERIO\_DE\_PARADA=Una sesión, cuatro apartados examinados y tabla completa entregada.  
NECESITA\_COORDINADOR=SI  
EJECUCION\_VERIFICADA=SI. Código propio, sin apertura de ZIP de E01 ni código del coordinador. Sin contactos externos.