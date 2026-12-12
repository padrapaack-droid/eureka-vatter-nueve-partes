# Estado de cada paso · Status of every step

Fecha: 11-12-2026 · versión 0.1.0

Este mapa resume el mapa de premisas de la nota v6.1 (§5) y el del dictamen de E09 del 11-12 (§5). Lo ha actualizado el coordinador con los resultados del 11-12.

Claves:
- **A** — demostración escrita, arbitrada internamente por otra IA.
- **V** — verificada por ordenador dentro del alcance indicado.
- **P** — pendiente.

**Ningún paso tiene todavía revisión humana.**

| Paso | Estado | Evidencia en este repositorio | Qué falta |
|---|---|---|---|
| Orden, incrustación voraz y fibras disjuntas | A | Nota v6.1 §2.1; dictamen E09 11-12 §2(i) | Revisión humana |
| Identidad de pico, signos exteriores y localización de la ventana J | P | Nota v5 §§2–3; cita a Zhang–Zhang (arXiv:2611.28619v2, lemas 2.1–2.3) | Comprobar que hipótesis y convenciones del lema citado encajan exactamente |
| Siete partes alternantes (a,1,b,1,c,1,d) | A | docs/SIETE_PARTES…; dictamen E09 03-12; Kimi 04-12 | Revisión humana del encaje global |
| Umbral analítico u ≥ 13 (inyección, cotas geométricas, nudos) | A | Notas v5 y v5.1; dictamen E09 10-12 (margen certificado 25, observado 87) | Las cotas de pérdida L_h solo las ha comprobado E09; el coordinador no |
| Errata del centro en el lema 2.2 de v5 | Corregida | E09 10-12; nota v6.1 §2.1: C = ½Σ(U_h + L_h) | — |
| Lema 4.1: afinidad para todo t ≥ 0 con pendiente cerrada σ | A + V | Nota v6.1 §2; dictamen E09 11-12 (9.353.000 igualdades con t ≤ 50); coordinador: 15.870 rayos y 190.440 igualdades | Revisión humana |
| Condiciones lineales de los transportes con tres y dos altas y del recorte de déficit fijo | V | codigo/03 (SMT, 25 negaciones UNSAT y un control negativo SAT) | Arbitraje de su aplicación general |
| Terminación y cobertura de representantes | V | codigo/02 (coverage_v2.c) y codigo/03 (SMT) | Cotejar la traducción de las obligaciones al certificado |
| Mínimo empatado | V | Censo de 1.861.984 órbitas (codigo/03); el coordinador lo reprodujo fila a fila el 07-12 | Conciliación del antiguo desfase de 305 (histórico, no bloquea el recuento actual) |
| Mínimo único, u = 2…12: ningún valle prohibido | **V ×2** | Certificado original (codigo/01, 04-12) y **segunda reproducción completa e independiente** (codigo/04, 11-12): 6.597.178 representantes de déficit bajo y 70.374.339 rayos, 76.971.517 representantes de mínimo único, 422.246.034 pares de signo, 0 inversiones, 11/11 filas idénticas | Revisión humana del código |
| Exactamente dos mínimos (lema opcional) | A + V | Anexo de E01; dictamen E09 11-12 (9.828.720 igualdades); coordinador: 32.880 igualdades | No es necesario para el teorema |
| k < 0 y máximos exteriores | P | Nota v5 (ruta documental) | Enlazar identidad de pico, punto medio y reducción |
| Comprobación directa de unimodalidad, cinco altas de 2 a 10 | V | revisiones/comprobaciones_coordinador_Claude: 29.889 composiciones (módulo inversión), 0 no unimodales | Solo es un control finito |
| Originalidad y prioridad | P | — | Búsqueda bibliográfica (Vatter 2026; Zhang–Zhang 2026; Chen, SSRN 7385218; otros) |
| **Revisión matemática humana** | **P** | — | **Sin hacer** |

El certificado reúne **78.833.501 representantes** al sumar los 76.971.517 de mínimo único y los 1.861.984 de mínimo empatado.

## Registro de errores encontrados

- 10-12-2026, E09: centro mal transcrito en el lema 2.2 de la nota v5. Corregido en v6.1; no afecta a la ventana J ni a las cotas.

Si encuentras un error, abre una incidencia: se añadirá aquí con tu nombre.
