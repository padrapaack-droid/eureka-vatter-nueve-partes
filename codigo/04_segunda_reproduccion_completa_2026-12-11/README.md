# EUREKA01 · Reproducción independiente completa de los rayos afines (11-12-2026)

**Objetivo:** comprobar las 70.374.339 clases de rayos afines, u=2..12, de la
candidata de nueve partes. Se mantiene la enumeración matemática de representantes
(umbral/recortes) pero el evaluador de rangos y la decisión de cada rayo son nuevos.
NO se ejecutó ni se tradujo `verificar.js` del certificado del 04-12.

## Resultado

- 11/11 mínimos exactos respecto a la tabla de 04-12, 0 discordancias.
- 6.597.178 casos de déficit bajo; 70.374.339 rayos; 1.861.984 casos de mínimo empatado.
- 78.833.501 representantes; 422.246.034 pruebas exactas de pares de signos.
- Ningún rayo con descenso seguido de ascenso en los cuatro saltos de la ventana.
- Controles: 160 perfiles literales; 3.960 igualdades directas de sigma; 1.440 igualdades
  del anexo OPCIONAL de dos mínimos, lejos de las capas de corrección epsilon.

## Ejecución

En GNU/Linux con compilador C11 y Python 3 (solo biblioteca estándar):

```bash
cc -O3 -march=native -std=c11 -o replica_sigma replica_sigma.c
for u in $(seq 2 12); do ./replica_sigma "$u" "$u"; done > new_run.jsonl 2> new_run.log
python3 verify_results.py new_run.jsonl
cc -O3 -std=c11 -o profile_cli profile_cli.c
python3 controls.py
python3 check_two_minima.py
sha256sum -c SHA256SUMS.txt
```

La llamada `./replica_sigma 2 12` es equivalente, pero en algunas herramientas de sesión
conviene lanzar un mínimo por llamada para evitar un límite de tiempo de proceso.
El programa imprime JSON por mínimo únicamente al concluirlo, y aborta con código distinto
de cero si encuentra una inversión. Dos orquestadores iniciales agotaron el límite de sesión
cuando el mínimo siguiente estaba en curso; sus mínimos ya completados se conservaron,
y los mínimos interrumpidos se recalcularon enteros en llamadas separadas. No se contabiliza
ningún resultado parcial como terminado. `execution_rows.jsonl` contiene las once filas
concluidas; `results.json` agrega el resultado; `results.csv` permite inspección humana.

## Método

Para W=(a,1,b,1,c,1,d,1,e) con mínimo alto único u, se calculan los cuatro
coeficientes de (1-q)F_W en la ventana J mediante programación dinámica voraz por
sufijos: cada palabra distinta pertenece a su primera incrustación admisible.
Para cada rayo legal G>=S+6, las pendientes sigma(u,posicion,delta) vienen de la nota v6,
con prueba analítica para todos los enteros t>=0. A cada par j<k se aplica la
intersección EXACTA de dos intervalos enteros para a_j+t*b_j<0<a_k+t*b_k.
No se recorre t. El marcador de infinito INT64_MAX/8 no acota el teorema:
en este dominio los interceptos satisfacen |a|<=16*150^5<1.3e12, así que cualquier
cambio de signo relevante tiene un primer testigo <1.3e12 (pendientes enteras).

El código original del 04-12 y los documentos v5/v5.1/v6 permanecen intactos.
La nueva reproducción comprueba exhaustivamente los REPRESENTANTES definidos en esos
trabajos; no sustituye la demostración SMT de cobertura ni el arbitraje de E09.

## Origen y alcance de fuentes

- Decisión vigente Claude 11-12.
- Informe y nota v6 E01 10-12.
- Anexo de afinidad E01 10-12.
- Anexo dos mínimos E01 10-12.
- Nota candidata del 04-12 E01.
- Revisión E09 10-12.

**No es prueba original de la conjetura de Vatter ni revisión externa.**
