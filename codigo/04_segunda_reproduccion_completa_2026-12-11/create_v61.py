from pathlib import Path
import json, csv
base=Path('/mnt/data/e01_20261210/NOTA_v6_AFINIDAD_2026-12-10.md').read_text()
root=Path('/mnt/data/e01_20261211')
paths=['u2.jsonl','u3_12.jsonl','u8.jsonl','u9_10.jsonl','u10.jsonl','u11.jsonl','u12.jsonl']
res={}
for fn in paths:
    for line in (root/fn).read_text().splitlines():
        if line.startswith('{'):
            x=json.loads(line);res[x['u']]=x
assert len(res)==11
vals=list(res.values());sums={k:sum(v[k] for v in vals) for k in ['lowDeficit','affineRays','tiedMinimum','total','pairsOfSigns','elapsedCPU']}
assert sums['total']==78833501 and sums['affineRays']==70374339 and sums['lowDeficit']==6597178 and sums['tiedMinimum']==1861984
(root/'results.json').write_text(json.dumps({'program':'replica_sigma.c','series':vals,'total':sums,'comparison':'all exact matches to E01 reference table 2026-12-04','failures':0},ensure_ascii=False,indent=2)+'\n')
with (root/'results.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['u','lowDeficit','affineRays','tiedMinimum','total','pairsOfSigns','minSlope','maxSlope','elapsedCPU'])
    writer.writeheader();writer.writerows(vals)
header='| u | Déficit bajo | Rayos | Mínimo empatado | Total | Pares de signo |\n|---:|---:|---:|---:|---:|---:|\n'
rows=''.join(f"| {r['u']} | {r['lowDeficit']:,} | {r['affineRays']:,} | {r['tiedMinimum']:,} | {r['total']:,} | {r['pairsOfSigns']:,} |\n" for r in vals)
rows+=f"| **Total** | **{sums['lowDeficit']:,}** | **{sums['affineRays']:,}** | **{sums['tiedMinimum']:,}** | **{sums['total']:,}** | **{sums['pairsOfSigns']:,}** |\n"
rows=rows.replace(',', '.')
base=base.replace('title: "EUREKA 01: Afinidad exacta de los rayos de cuatro altas"','title: "EUREKA 01: Nota v6.1 - afinidad y certificado completo de nueve partes"')
base=base.replace('subtitle: "Nota v6 de integración y contraste independiente. Manuscrito interno, no publicar."','subtitle: "Integración v6.1 del Lema 4.1, reproducción completa u=2..12 y corrección de centro. Manuscrito interno."')
base=base.replace('date: "10 de diciembre de 2026"','date: "11 de diciembre de 2026"')
text='''# Estado y novedad de la revisión v6.1

**Resultado documentado el 11-12-2026.** El Lema 4.1 (afinidad para todo entero $t\\ge0$) mantiene su demostración escrita. En esta sesión hemos reproducido de manera **independiente y completa**, con un programa C nuevo, los once mínimos del certificado finito, $u=2,\\ldots,12$, incluidos los $70\\,374\\,339$ rayos y los $78\\,833\\,501$ representantes. La reproducción no ejecuta `verificar.js`. Para cada rayo obtiene las cuatro diferencias en $t=0$ con una recurrencia voraz sobre sufijos; luego decide sin acotar $t$ la ausencia de inversión de signo mediante las pendientes cerradas y desigualdades estrictas enteras. Hay cero discrepancias con la tabla del 04-12.

**Estado epistemológico.** Es una segunda reproducción **informática** y no una prueba formal en Lean, ni revisión humana ni certificación de originalidad. La conclusión del teorema global de nueve partes sigue dependiendo de todos los lemas de cobertura, del umbral 13, de las premisas externas y de su auditoría.

**Conservación.** Las notas v5, v5.1, v6 y los dos anexos de E01 del 10-12 permanecen inalterados. Esta v6.1 añade una reproducción y corrige la errata de centro que encontró E09; no altera los certificados históricos.

'''
pos=base.index('\n# 1. Resultado y alcance')
base=base[:pos]+'\n'+text+base[pos:]
needle='''Las fibras son disjuntas porque la incrustación voraz de cada palabra es única. Los índices **posteriores a la última posición elegida** no imponen restricciones.'''
repl=needle+'''

**Fe de erratas de E09 al Lema 2.2 de la nota v5.** Para la fibra $q^{\\sum L_h}\\prod_h(1+q+\\cdots+q^{U_h-L_h})$ el centro exacto es
$$
C=\\frac12\\sum_h(U_h+L_h),
$$
**no** $\\frac12\\sum_h(U_h+L_h-1)$. Para una sola posición de capacidad $1$, la única palabra no vacía es $(1)$, cuyo centro es $1$ y no $1/2$. Se conserva la cota correcta $2C\\le N+r\\le N+9$ porque $U_h+L_h=(U_h)+(L_h-1)+1$ y las capacidades saltadas están en bloques disjuntos. El error tipográfico de v5 no se propaga a esta prueba ni invalida la localización de $J$.
'''
assert needle in base
base=base.replace(needle,repl)
# Preserve original v6 controls and insert new complete campaign.
base=base.replace('# 4. Mapa de premisas de la candidata v6', '# 5. Mapa de premisas de nueve partes (actualizado v6.1)')
base=base.replace('# 5. Alcance y próxima decisión', '# 7. Alcance y próxima decisión')
newsection='''# 4. Segundo certificado completo con $\\sigma$: $u=2,\\ldots,12$

## 4.1 Procedimiento que decide todos los $t\\ge0$

Para un representante fijo de mínimo único, las cuatro diferencias se escriben $d_j(t)=a_j+t b_j$, con $a_j=\\Delta_j(W)$ calculado directamente y $b_j=\\sigma(u,p,2j-N)$ calculado por la fórmula demostrada en el apartado 2. La recurrencia de sufijos (archivo `replica_sigma.c`) cuenta cada **palabra distinta** una sola vez. Esta ruta es conceptualmente distinta de la evaluación por numeradores dispersos y la interpolación de `verificar.js`.

La condición de valle prohibido es la existencia de $j<\\ell$ y un entero $t\\ge0$ que satisfaga simultáneamente
$$
a_j+t b_j<0,\\qquad a_{\\ell}+t b_{\\ell}>0.
$$
Cada una de esas dos desigualdades determina un intervalo entero, finito o semirrecta, obtenido con las divisiones matemáticas $\\lfloor\\cdot\\rfloor$ y $\\lceil\\cdot\\rceil$; **solo una intersección no vacía** refutaría la propiedad. El código calcula las seis intersecciones $j<\\ell$ por rayo. No recorre $t=1,2,\\ldots$ ni utiliza valores aproximados.

El código representa las cotas superiores infinitas con $H=\\lfloor\\mathrm{INT64\\_MAX}/8\\rfloor$. **No supone que $t\\le H$:** todas las intersecciones posibles tienen, si no son vacías, un testigo entero $t\\le H$, porque los valores base satisfacen $|a_j|\\le16(150)^5<1.3\\cdot10^{12}$ (cinco altas $\\le149$, cuatro unos) y toda raíz de $a+bt$ con pendiente entera $b\\ne0$ aparece antes de $|a|+1$. Para $b=0$, el signo es constante. Así el marcador es una codificación exacta de infinito para este dominio certificado.

## 4.2 Resultados de la ejecución, sin reusar los recuentos del autor

'''+header+rows+'''
**Suma verificada:** $6\\,597\\,178$ estáticos por déficit bajo, $70\\,374\\,339$ rayos, $1\\,861\\,984$ casos de mínimo empatado y $78\\,833\\,501$ representantes. Para todos los rayos se hicieron seis contrastes exactos de signos, en total $422\\,246\\,034$ parejas. Cero inversiones; no se generó lista de rayos indecididos porque **su cardinal es cero**. Se reprodujeron los once recuentos de la tabla del 04-12, no solo el total.

**Coste realmente medido:** $185.61$ segundos de CPU acumulados entre las once ejecuciones completas. Esta suma **no** incluye intentos parciales anteriores detenidos por límites de la herramienta; esos registros no se cuentan como certificados. La compilación fue con C11, optimización `-O3 -march=native`, contadores `uint64_t` y pendientes/raíces `int64_t`, todos dentro de cotas matemáticas verificables. El ZIP conserva los logs por mínimo.

Controles independientes adicionales (semilla 20261211): 160 perfiles completos cotejados con generación literal de subcomposiciones; control histórico exacto; 330 rayos legales contrastados por evaluación directa en $t=1,2,5$ (**3.960 igualdades**) y control negativo fuera de la hipótesis $G\\ge S+6$ con segunda diferencia $(20,0,-1,-4)\\ne0$. El lema opcional de dos mínimos se contrastó en 1.440 igualdades fuera de las capas de borde, sin discrepancias; su corrección $\\varepsilon$ de borde no se ha reejecutado en esta sesión.

## 4.3 Reproducibilidad

Archivos ejecutados: `replica_sigma.c` (C11), `profile_cli.c`, `controls.py` y `check_two_minima.py`. La primera función cuenta perfiles por fibras de sufijos; los controles Python enumeran literalmente palabras. El programa guarda JSON por mínimo y se incluyen `results.csv`, `results.json`, logs y manifiesto SHA-256. Para ejecutar toda la reproducción: compilar y llamar `./replica_sigma 2 12`; en entornos con límite corto de ejecución, lanzar un mínimo por llamada, siempre con el mismo código y entradas. Los binarios no son obligatorios: se recompilan desde las fuentes.

'''
base=base.replace('# 5. Mapa de premisas de nueve partes (actualizado v6.1)', newsection+'# 5. Mapa de premisas de nueve partes (actualizado v6.1)')
base=base.replace('**Pendiente: E09 revisa §3.1 y cotas geométricas**','E09 dio dictamen favorable sobre v5/v5.1 el 10-12, con corrección de centro; pendiente cotejo humano final')
base=base.replace('**Demostrado analíticamente; contrastado con oráculo independiente**','Demostrado analíticamente en v6; contrastado con E01, Claude y oráculo independiente; **arbitraje nuevo de E09 pendiente**')
base=base.replace('Comprobación parcial independiente; $u=7,\\ldots,12$ aún no reproducido por una segunda implementación','**Segunda reproducción completa** para $u=2,\\ldots,12$, 70.374.339 rayos, 0 inversiones')
base=base.replace('**PENDIENTE**','**Pendiente** (arbitraje de afinidad y revisión humana; no confundir con el arbitraje favorable v5/v5.1)')
optional='''# 6. Lema opcional: exactamente dos mínimos iguales

Este lema se **incorpora** del anexo E01 `EUREKA01_ANEXO_v6_DOS_MINIMOS_PERFIL_CERRADO_2026-12-10`. **No es una hipótesis del certificado de mínimo único** y se conserva separado.

Sean exactamente dos de las cinco altas iguales al mínimo $u\\ge2$, y las otras tres $A\\ge B\\ge C>u$. Sean $S=2u+4$, $k=B+C+S-A$, $N=A+B+C+S$ y $J$ la ventana central. Para $k\\ge2S+6$, las diferencias centrales tienen fórmula $\\Delta_j=H-M\\delta$, $\\delta=2j-N$, con los siguientes coeficientes, según las posiciones $p_1<p_2$ de los dos mínimos, **módulo inversión**:

| Pareja de posiciones | $M$ | $H$ |
|:--|:--|:--|
| (1,2) | $16u^2+4$ | $112u^2-24u+8$ |
| (1,3) o (1,4) | $16u^2+8u$ | $112u^2+16u-10$ |
| (1,5) | $16u^2+16u+4$ | $112u^2+72u+8$ |
| (2,3) | $16u^2-8u+4$ | $112u^2-76u+16$ |
| (2,4) | $16u^2$ | $112u^2-40u$ |

Para las dos capas $k=2S+4,2S+5$, el anexo añade una corrección entera $\\varepsilon$ **solo** a la última diferencia: $+1$ si las tres altas mayores son iguales; $-1$ cuando la alta central de esas tres (en orden espacial) es estrictamente mayor que las otras dos; cero en los demás casos. La caída entre diferencias consecutivas es al menos $2M-1>0$. No se presupone que ese término de borde sea siempre nulo. El contraste propio de 1.440 igualdades se limita a $k\\ge2S+6$; los casos fronterizos están pendientes del arbitraje de E09.

'''
base=base.replace('# 7. Alcance y próxima decisión', optional+'# 7. Alcance y próxima decisión')
base=base.replace('El resultado nuevo de **esta sesión** es el contraste independiente del Lema 4.1 y la integración explícita de su prueba.','El resultado nuevo de **esta sesión** es la reproducción independiente completa de los once mínimos y la integración de la corrección del centro y del lema opcional de dos mínimos.')
base=base.replace('**Vía audaz única:** utilizar $\\sigma(u,p,\\delta)$ para reemplazar el test de pendiente de los 70.374.339 rayos del certificado por **una sola evaluación exacta de la ordenada en $t=0$**, sin alterar el conjunto de representantes. La equivalencia de decisión se demostraría por intersección exacta de condiciones de signo de las cuatro rectas; solo después sería lícito optimizar el verificador. No se ha aplicado esta sustitución al certificado original ni se ha cambiado ningún resultado histórico.', '**Vía audaz ejecutada:** se ha realizado exactamente esa segunda reproducción: una evaluación directa en $t=0$ por representante y un contraste de seis intersecciones exactas usando $\\sigma$, sin tocar el original. La mejora no amplía por sí sola el enunciado; retira la reserva de “segunda implementación completa”. **Próxima prioridad:** arbitraje estructural por E09, revisión humana y comprobación de originalidad. El certificado del 04-12 y los anexos precedentes permanecen intactos.')
base=base.replace('**Dictamen:** la afinidad para todo $t$ está establecida mediante una prueba escrita que controla todos los cambios de términos activos; la fórmula de la pendiente ha pasado verificaciones independientes y permite auditar el signo sin extrapolación numérica. El teorema completo de nueve partes sigue siendo una **candidata asistida por ordenador** hasta cerrar la §3.1 del umbral y completar el arbitraje de las reducciones y la comparación de antecedentes.','**Dictamen:** la afinidad para todo $t$ cuenta con demostración escrita y controles de Claude; el certificado de signos ha sido reproducido **completamente** mediante otro algoritmo, con 70.374.339 rayos. El teorema completo de nueve partes **sigue siendo una candidata asistida por ordenador** hasta el arbitraje de la prueba de afinidad, la revisión humana y la comprobación de originalidad. El arbitraje de E09 sobre v5/v5.1 fue favorable el 10-12, pero no cubre automáticamente todos los lemas posteriores.')
base=base.replace('**Fuentes:** [1] Claude, auditoría de 10-12-2026', '**Fuentes:** [0] Claude, auditoría vigente de 11-12-2026; E09, dictamen de 10-12. [1] Claude, auditoría de 10-12-2026')
(root/'EUREKA01_NOTA_v6_1_2026-12-11.md').write_text(base)
print('wrote',len(base),'characters; stats',sums)
