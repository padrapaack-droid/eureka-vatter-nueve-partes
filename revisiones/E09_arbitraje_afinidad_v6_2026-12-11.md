# EUREKA 09 · Dictamen de afinidad v6

## 11 de diciembre de 2026   /   Nueve partes   /   Arbitraje interno   /   Versión 1

Favorable en los cuatro pasos de la afinidad y en el lema opcional de dos mínimos. La prueba escrita justifica todo t entero no negativo dentro de sus hipótesis. El teorema completo de nueve partes sigue siendo candidato.

# 1\. Qué se intentó refutar

Para las cinco altas de W separadas por cuatro unos, F cuenta subpalabras generalizadas distintas por suma. N es la suma de W. Se estudian las cuatro diferencias Δ\_j \= \[q^j\](1−q)F con ceil(N/2) \< j ≤ floor((N+9)/2). En cada traslado se conserva δ \= 2j−N. La cuestión decisiva era si al mover la ventana cambiaba alguna contribución y aparecía una curvatura oculta.

## Mínimo único · 9.353.000 igualdades exactas, sin fallos

46.765 rayos distintos bajo traslación, sin identificar inversiones. Para u \= 2, 3, 4, 5, 6 se probaron respectivamente 8.425, 8.805, 9.545, 9.665 y 10.325. En cada uno se calculó la base t \= 0 y se contrastaron los cuatro índices en cada t de 1 a 50\. Hubo 16.895 rayos de frontera, 16.285 con empates entre altas transportadas y 5.495 en ambas categorías. N fue impar en 22.690.

## Dos mínimos · 9.828.720 igualdades exactas, sin fallos

48.180 configuraciones iniciales, u de 2 a 12, diez pares de posiciones, seis capas y t de 0 a 50\. Pueden coincidir configuraciones trasladadas. Se contabilizan igualdades deterministas, sin inferir probabilidades de error ni independencia estadística.

## Método propio y control negativo

Un autómata guarda el primer final posible i del prefijo leído. Desde i, cada valor x lleva al primer j posterior que lo admite. El intervalo es max(W entre i y j) \< x ≤ W\_j, con máximo vacío cero. Sumé por intervalos las vías que llegan a cada suma. Así cada palabra cuenta una vez. Este cálculo no usa las pendientes ni la expansión en cajas para obtener Δ.  
Cinco controles por conjuntos explícitos de palabras coincidieron. Fuera del dominio, las altas (2,3,3,3,3) dan G \= S \= 6 y segunda diferencia en t igual a (20, 0, −1, −4). El control detecta curvatura. No establece que la guarda sea óptima.

# 2\. Los cuatro pasos de la afinidad

Denoto por p la posición del mínimo único u y por r el número de intervalos crecientes, para separar dos usos de p en la nota. Las demás altas son A ≥ B ≥ C ≥ D \> u. Sean S \= u+4 y G \= B+C+D−A ≥ S+6. A las cuatro se suma t. El índice se mueve 2t.

## (i) Fibras disjuntas · Favorable

Tras la última selección, la siguiente letra debe superar todas las capacidades omitidas y caber en la nueva. Esto es necesario y suficiente, por inducción en la longitud del prefijo. Las posiciones finales omitidas no restringen. Si se salta una grande, solo otra grande estrictamente mayor puede seguirla y entonces todo su intervalo se traslada. La igualdad de capacidades mantiene vacía la fibra. Las demás grandes elegidas crecen con mínimo fijo, pues superan u. La partición no varía.

## (ii) Activación de términos · Favorable

Para un término q^(e+ct)/(1−q)^r antes de diferenciar, la distancia es j−e+(2−c)t. De N \= 2A+G+S se deduce A+S+4 ≤ j ≤ B+C+D+1. Las posiciones pequeñas usadas o saltadas para fijar mínimos son disjuntas. Su coste es a lo sumo S.  
Con c ≤ 1 hay a lo sumo una grande que aporta capacidad, incluso si el intervalo trasladado aporta su máximo. Así e ≤ A+S+r ≤ j. Con r ≤ 1 hasta e+1 queda estrictamente antes. Con c ≥ 3 cada carga usa una posición distinta, superior elegida o grande saltada que fija el mínimo, más al menos uno. Luego e ≥ B+C+D+3 ≥ j+2. Los empates no identifican posiciones. Con c \= 2 la distancia es constante, incluso en las deltas puntuales de r \= 0,1. No se necesita acotar e en ese caso.  
En 1.405 anclas con G \= S+6 examiné 985.079 grupos de términos. Los márgenes mínimos fueron 0 y 2 en los dos extremos. De 371.684 grupos con c \= 2, 125.224 solapaban J al inicio, incluidos 10.874 con r \< 2\. Excluirlos en bloque sería injustificado.

## (iii) Cancelación · Favorable

Con r ≤ 2 todo es constante. Con r \= 3 la cuarta grande solo puede quedar al final sin seleccionar. Las velocidades con signo dan 2−3 \= −1. Con r \= 4, escribiendo T(x) \= (x+1)(x+2)/2, se resta de T(j−e₀+2t) la suma de los cuatro T(j−eᵢ+t). Como eᵢ \= e₀+Uᵢ+1−Lᵢ, el término cuadrático es 2−4/2 \= 0 y el lineal es ΣLᵢ+2s+1−S−δ, con s suma pequeña. Los dobles superiores solo cambian el término constante.

## (iv) Pendiente cerrada · Favorable

Para cada subconjunto de posiciones pequeñas fijé los intervalos \[l,h\] admitidos. Su multiplicidad es el producto de h−l+1. El peso por elección, en promedio, es ΣLᵢ \+ Σ(l+h), porque el doble de la media de cada letra es l+h. Es una identidad simbólica para u ≥ 2\. Al omitir la última grande se trunca justo antes de ella. Así se obtienen (C₄, W₄, C₃) sin ajustar coeficientes a muestras.  
p \= 1    (16u+8, 16u²+184u+68, 16u+8)  
p \= 5    (16u+8, 16u²+168u+68, 8\)  
p \= 2, 3, 4    (16u, 16u²+176u−20, 16u)  
En σ \= W₄+(1−S−δ)C₄−C₃, ambas posiciones extremas dan 112u+36−(16u+8)δ. Las interiores dan 112u−20−16uδ. Para u \= 2 resultan 260−40δ y 204−32δ. Para u \= 3 se obtienen 372−56δ y 316−48δ.

# 3\. Dos mínimos · Favorable

Ahora S \= 2u+4, A ≥ B ≥ C \> u, k \= B+C+S−A y w \= k−2S ≥ 4\. Las tres grandes aumentan 2t y el índice 3t. Se tiene min J ≥ A+S+3 y max J \= B+C+floor((9−w)/2). Para c ≤ 1 la carga es a lo sumo A+S más el número de grandes seleccionadas. Con r ≤ 1 ese número es ≤ r+c, lo que excluye también las deltas. Con c ≥ 2 se exige e ≥ B+C+2 y la distancia decrece al menos una unidad por paso.  
Con r \= 3, las velocidades 3−1−1−1 se cancelan y queda ΣLᵢ+2s+1−S−δ. Con r \= 2 se seleccionan las primeras dos grandes y se obtiene 1−2 \= −1 por elección pequeña. De ahí H \= W+(1−S)M−Q, con Q el conteo truncado. El cálculo simbólico de las diez posiciones da las siguientes parejas (M,H), salvo inversión.  
(1,2)    16u²+4     \|     112u²−24u+8  
(1,3) y (1,4)    16u²+8u     \|     112u²+16u−10  
(1,5)    16u²+16u+4     \|     112u²+72u+8  
(2,3)    16u²−8u+4     \|     112u²−76u+16  
(2,4)    16u²     \|     112u²−40u

# 4\. La excepción de borde

Solo w \= 4, 5 permite e \= B+C+2 en el último índice y en t \= 0\. Se deben usar dos cargas mínimas sin letras pequeñas elegidas ni una tercera grande seleccionada. Dos traslados simultáneos necesitarían cuatro grandes. Quedan dos superiores o un traslado y un superior. Para las grandes en orden espacial (x,y,z), la contribución es  
ε \= \[z ≥ max(x,y)\] − \[y \> x e y ≥ z\] − \[z \> y y z ≥ x\].  
Los corchetes valen uno si se cumple la condición. Los tres términos corresponden a omitir z, x e y, en ese orden. Los 13 órdenes débiles dan \+1 con igualdad triple, −1 con máximo central estricto y cero en otro caso. Desde t \= 1 el exponente avanza 4t frente a 3t. El borde desaparece. En 16.060 anclas de frontera hubo 220 correcciones positivas, 4.620 negativas y 11.220 nulas.

## La caída mínima es 103

Para u ≥ 2, M ≥ 52 por las cinco fórmulas. Por ello la caída consecutiva es al menos 2M−1 ≥ 103\. Se alcanza con las altas (12,2,2,12,12), u \= 2 y w \= 4\. El perfil es (208,104,0,−103). La cota es exacta y el perfil decrece estrictamente en este dominio.

## Qué cambia si se omite la corrección

Las altas (2,2,12,12,12) dan (272,136,0,−135). Sin ε se obtendría −136 al final. La frontera afecta a la igualdad exacta aunque se conserve la monotonía. La afinidad de cuatro grandes y el perfil con tres grandes tienen hipótesis distintas.

## Alcance del ahorro

Con n \= S+2, bajo las filas del censo descritas en el anexo, 6+32(n−1)+30(n−1)(n−2)/2 \= 15n²−13n+4. Las cuatro capas y u de 2 a 12 suman 279.136, aproximadamente el 15 % de 1.861.984. Verifiqué la aritmética condicionada a esa parametrización. No comprobé la cobertura del censo ni apliqué recortes. El desfase histórico de 305 queda fuera.

# 5\. Mapa consolidado de nueve partes

A · Demostrada y arbitrada internamente. V · Verificada por ordenador dentro del alcance indicado. P · Pendiente de la comprobación identificada. Se distingue el dictamen E09 de la revisión humana. Los antecedentes proceden del mapa v6 y del cierre de Claude del 11 de diciembre.  
A   Orden y fibras voraces. Correspondencia única y estabilidad de intervalos, §2.1 de v6, revisadas aquí.  
P   Identidad de pico, signos exteriores y localización de J. Falta verificar el encaje exacto de hipótesis y convenciones de las referencias citadas.  
A   Siete partes alternantes. Dictamen interno previo favorable en el alcance de (d). Los contrastes SMT aportan apoyo finito. El encaje global requiere revisión humana.  
A   Umbral u ≥ 13, inyección y cotas geométricas. Dictamen previo (a)–(d), margen certificado 25 y observado 87\. Usar el centro corregido C \= Σ(wᵢ+Lᵢ)/2. Claude no revalidó las cotas de pérdida L\_h.  
A   Lema 4.1 de cuatro grandes. Revisados (i)–(iv) para todo t, bajo G ≥ S+6. Alcance analítico y contraste finito separados.  
V   Transportes con tres y dos grandes. Pruebas y controles SMT documentados. P para el arbitraje de su aplicación general.  
V   Recorte de déficit fijo. Conserva las diferencias invertidas de pico en el alcance documentado. No autoriza conservar las cuatro aristas centrales en general.  
V   Terminación y cobertura de representantes. Certificación SMT comunicada en v6. P para cotejar la traducción de las obligaciones al certificado.  
V   Mínimo empatado. Censo comunicado de 1.861.984 órbitas. P para la completitud independiente y la conciliación histórica.  
A   Exactamente dos mínimos y w ≥ 4\. Lema opcional revisado aquí. No incluye tres mínimos ni sustituye al censo.  
V   Mínimo único y corte de signos. Comprobación independiente documentada para u \= 2…6. P para la segunda reproducción de u \= 7…12. El muestreo de σ no reproduce el certificado.  
P   k \< 0 y máximos exteriores. Pendiente el enlace entre identidad de pico, punto medio y reducción de dimensión.  
P   Originalidad y prioridad. Sin cotejo bibliográfico en esta sesión.  
P   Revisión matemática humana independiente y conclusión global. Candidata asistida por ordenador.

# 6\. Lectura recomendada para el revisor humano

1\. Fijar las convenciones de rango, la palabra vacía y el pico. Cotejar las referencias de v6 §4 sobre signos exteriores, la localización de J y los casos k \< 0 antes de aceptar la reducción central.  
2\. Revisar siete partes y la reducción de nueve para u ≥ 13 en v5 y v5.1. Recalcular las cotas L\_h, con el centro corregido y las paridades de la franja de pérdidas.  
3\. Leer v6 §§1–2.4, empezando por el tratamiento de c \= 2, la desigualdad no estricta para c ≤ 1 y el recuento asimétrico de C₃. Usar §3 como contraste, no como prueba universal.  
4\. Cotejar transportes, recorte de déficit, terminación y cobertura en v5 y v5.1 contra las fórmulas SMT. Verificar qué signos debe retener cada reducción.  
5\. Reconciliar representantes y multiplicidades del censo. Leer el anexo opcional de dos mínimos antes de usar su ahorro. Revisar las intersecciones enteras de signos y la reproducción independiente completa cuando esté disponible. Separar después el examen de originalidad.

## Trazabilidad y reproducción

Como entradas matemáticas utilicé solo el PDF v6 y el anexo de dos mínimos. Consulté también la ficha E09 anterior para el relevo. No abrí el ZIP de E01 ni el código del coordinador. Sin comunicaciones externas. El comando sh repetir.sh regenera y contrasta las salidas del paquete. Una guarda de mi primer programa detenía la ejecución sobre 160\. La amplié a 180 para admitir el máximo previsto de 164\. Sin cambios de muestra ni del criterio. Solo se informan ejecuciones completas.  
Nota v6   [Nota v6](../docs/historial/NOTA_v6_afinidad_2026-12-10.pdf)  
Dos mínimos   [Lema de dos mínimos en v6.1](../docs/NOTA_v6.1_nueve_partes_2026-12-11.pdf)  
Código y datos   [Archivos de la revisión](arbitraje_E09_afinidad_2026-12-11_codigo)  
SHA256 ZIP  7a2ad481aa72130834f719a8df21d4cb5003780f4d9c31daf59c5cc0d1781e85

# FICHA DE RELEVO

LINEA=EUREKA09  
FASE=ARBITRAJE DE AFINIDAD v6 Y DOS MÍNIMOS · v1  
FECHA\_UTC=2026-12-11T07:21:41Z  
INFORME\_URL=[Dictamen E09 del 11 de diciembre](E09_arbitraje_afinidad_v6_2026-12-11.md)  
ULTIMA\_DECISION\_COORDINADOR=11-12-2026 · §3 E09  
referencia interna  
ESTADO=ESPERA\_AUDITORIA  
ESTADO\_OPERATIVO=EN\_ESPERA\_DE\_INSTRUCCIONES  
DECISION\_CIENTIFICA=Favorable en los dos lemas. Mantener nueve partes como candidata.  
RESULTADO\_NUEVO=Cuatro pasos favorables. Caída mínima exacta 103 con dos mínimos.  
PROXIMA\_PRUEBA=Corresponde a E01 la réplica u \= 7…12. E09 sin nueva ejecución autorizada.  
CRITERIO\_DE\_PARADA=Una sesión completada sin contraejemplo en dominio.  
NECESITA\_COORDINADOR=SI  
EJECUCION\_VERIFICADA=SI. Código propio, reproducción desde ZIP y cotejo de SHA256.