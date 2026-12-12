# EUREKA 01 — Adenda a la nota v5 (v5.1)
**06-12-2026. Programa B.** Texto sustitutivo de los pasajes indicados, no nueva edición íntegra del PDF. Conservar v5 sin modificación. El enunciado de nueve partes sigue siendo una prueba candidata asistida por ordenador.

## §3.4. Precisión de la tabla de cajas
En la tabla, «caja con r altas» significa **r altas seleccionadas con valor estrictamente mayor que 1**, es decir, r estados 2 del autómata. Las altas seleccionadas con valor 1 (estado 1) no cuentan en r. Las cifras de v5 no cambian. Esta precisión incorpora la observación del coordinador del 06-12.

## §4. Reducción de mínimo empatado (texto que sustituye su párrafo abreviado)
Sean las cinco alturas ordenadas `(u,u,C,B,A)` con `2≤u≤12` y `u≤C≤B≤A`. Se fijan dos ocurrencias del mínimo, incluso si hay tres, cuatro o cinco. Se conservan las posiciones originales de las altas y de los unos. Sea `S₂=2u+4` el peso de las dos mínimas y los cuatro unos; `G=B+C−A`, `k=S₂+G=N−2A`, `d=A−B`. Si k<0, la identidad de pico y la desigualdad exterior resuelven el huésped, incluidos máximos exteriores.

### Transporte de tres grandes
Mientras `C≥u+3` y `G≥S₂+8`, sustituir `(A,B,C)` por `(A−2,B−2,C−2)`. La terna resultante supera estrictamente las otras dos altas, `G′=G−2≥S₂+6` y `k′=k−2≥0`. Es el lema de transporte en sentido inverso, con N reducido en 6 y J desplazada en −3. Puede hacerse en un salto par hasta el primero de los dos límites. El peso variable `A+B+C` decrece en 6 por paso.

### Región I y transporte de dos grandes
Si `u≤C≤u+2`, fijar C también. El resto pesa `S₀=S₂+C`. Como `k=S₀−d`, para k≥0 basta `0≤d≤S₀`. Sea

`L=max(C+1, ceil((S₀+7−d)/2))`.

Si `B>L`, disminuir A y B simultáneamente en 1, con C fija. En el punto reducido `B′>C` y `A′+B′≥S₀+7`, de modo que se aplica el lema de dos grandes en sentido inverso; d y k quedan fijos, N baja en 2 y J se desplaza en −1. El peso variable decrece en 2. La región finita es

`u≤C≤u+2, 0≤d≤S₂+C, C≤B≤L, A=B+d`.

La cota B=C admite empates, incluso cuando C=u; no se excluyen B=C ni A=B ni palíndromos. El techo es esencial. Una formulación entera equivalente es `(B≤C+1) o (A+B≤S₂+C+8)`, además de las restantes restricciones. El punto B=C+1 se conserva aun si excede el umbral de suma.

### Región II y recorte a déficit fijo
Si `C≥u+3` y no se puede transportar la terna, entonces `G≤S₂+7` y `0≤k≤2S₂+7` (salvo k<0 ya resuelto). Definir `T=max(u,k+1)`, `C′=min(C,T)`, `B′=min(B,T)`, `A′=B′+C′+S₂−k`. Se conserva k y el mínimo empatado. La condición `A′≥B′` se sigue de `C≥G` y `T≥k+1>G`; también `B′≥C′≥u`. El recorte es válido para máximos interiores o exteriores (brazos vacíos admitidos). Si B>T, reduce el peso variable en `2[(B−B′)+(C−C′)]>0`. Si `C′≤u+2`, pasar a la Región I. En otro caso `T=k+1`, y se obtiene

`0≤k≤2S₂+7, max(u+3,k−S₂)≤C≤B≤k+1, A=B+C+S₂−k`.

Los intervalos de C de I y II son disjuntos; d y k están determinados por el multiconjunto. Se toman todas las permutaciones distintas y exactamente una de cada pareja por inversión, incluida cada permutación palindrómica. La altura máxima es ≤3S₂+9=6u+21≤93. El criterio de mínimo único de v5 se mantiene, con cota 9u+41≤149; no se modifica ni se reenumera su certificado.

**Cobertura algebraica:** Z3 4.13.3.0 devuelve UNSAT para las negaciones de cobertura, no negatividad y descenso de la medida, preservación de hipótesis y región final, para todos los enteros del dominio, sin límite de altura. Hay 13 obligaciones en la rama empatada y 12 obligaciones simbólicas nuevas en la única. No se está formalizando mediante SMT la identidad de las diferencias de rango, la afinidad para todo t ni el argumento de umbral 13. Esas premisas conservan su estatuto de revisión matemática.

## §4. Aclaración del ejemplo del recorte
Sustituir «para cualquier máximo interior» por «para cualquier máximo global escogido, incluidos los máximos exteriores y los empates (los brazos pueden ser vacíos)», conforme al lema extenso del 04-12. En el ejemplo se especifica el orden: `(2,1,3,1,3,1,4,1,14)` pasa a `(2,1,3,1,3,1,3,1,13)`. El máximo está a la derecha y el brazo derecho es vacío; k=2, N pasa de 30 a 28. Las diferencias de J pasan de `(7,−1,−4,−8)` a `(7,−1,−4,−7)`. En el perfil invertido las dos diferencias en M y M+1 son `(1,−7)` en ambos huéspedes. El lema preserva la banda de pico pertinente, no necesariamente todas las aristas de J. El ejemplo ilustra justamente esta distinción y no presupone un máximo interior.

## §5. Tabla completada de mínimo empatado
| u | Región I | Región II | Total | Mayor alta |
|---:|---:|---:|---:|---:|
|2|3085|19434|22519|33|
|3|3776|31752|35528|39|
|4|4503|48282|52785|45|
|5|5264|69624|74888|51|
|6|6061|96378|102439|57|
|7|6892|129144|136036|63|
|8|7759|168522|176281|69|
|9|8660|215112|223772|75|
|10|9597|269514|279111|81|
|11|10568|332328|342896|87|
|12|11575|404154|415729|93|
|TOTAL|77740|1784244|1861984|93|

Los perfiles completos de todos los representantes se calcularon con una recurrencia voraz densa sobre sufijos; 0 inversiones estrictas. Recuento independiente por Burnside a partir de alturas ordenadas, no por k ni d: identidad exacta en los once mínimos. Para u=2 se entregan 933 multiconjuntos, 44.431 permutaciones, 607 palíndromos y las 22.519 órbitas canónicas; la diferencia neta con la cifra del coordinador, 22.214, no identifica el conjunto faltante sin su enumerador o lista. No se atribuye causa sin el cotejo. El cambio techo→suelo elimina 342, no 305.

Fuentes internas del 6 de diciembre y documentos relacionados · [Nota v5](../../docs/historial/NOTA_v5_2026-12-05.pdf) · [Manuscrito extenso](../../docs/historial/MANUSCRITO_EXTENSO_candidata_2026-12-04.md) (sección Recortes, §§2–4.1) · [Material del informe independiente](../02_reimplementacion_independiente_2026-12-05) .
