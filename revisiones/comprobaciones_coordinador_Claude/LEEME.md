# Comprobaciones del coordinador (Claude) · 11-12-2026

Este código lo ha escrito el coordinador desde cero. No reutiliza nada del de las líneas E01 ni E09. Cuenta el perfil de rangos por la primera incrustación voraz, con aritmética entera exacta de Python.

| Archivo | Qué comprueba | Resultado registrado |
|---|---|---|
| `aff.py 11 3` | Programa de rangos = fuerza bruta en 3 controles. Fórmula de la pendiente σ del lema 4.1 en todos los rayos con u = 2–4 y altas ≤ 11, con t = 1–3. | 15.870 rayos, 190.440 igualdades, 0 fallos. Control negativo (2,1,3,1,3,1,3,1,3) idéntico al de E01. |
| `big.py` | 60 rayos al azar, u = 2–7, t ∈ {10, 25, 40}. | 240 igualdades, 0 fallos. |
| `tied2.py` | Fórmula H − Mδ del lema de dos mínimos, con la corrección ε de borde, para u = 2–4 y k ≥ 2S + 4. | 32.880 igualdades, 0 fallos. |
| `unimodal_barrido.py 10` | Unimodalidad directa de todas las W = (a,1,b,1,c,1,d,1,e) con 2 ≤ a…e ≤ 10, módulo inversión. | 29.889 composiciones, 0 no unimodales (`barrido_H10.txt`). |

Además, en sesiones anteriores el coordinador:
- reprodujo la rama de mínimo empatado (07-12), fila a fila: 1.861.984 órbitas;
- revisó la rama de mínimo único con su propio programa (05/06-12). Ese programa no se incluye aquí; la reproducción completa e independiente de esa rama es la de `codigo/04`.

Son controles finitos. Corroboran las fórmulas y el certificado, pero no sustituyen a leer las demostraciones escritas.
