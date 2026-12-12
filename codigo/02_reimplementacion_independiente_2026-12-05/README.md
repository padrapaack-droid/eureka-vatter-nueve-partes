# EUREKA01 — Reproducción independiente, 5 de diciembre de 2026

Este paquete **no** incorpora ni ejecuta `verificar.js` de E01.
Incluye una implementación C11 independiente por recuento voraz sobre sufijos, la reducción de cobertura, las tablas exactas del umbral 13 y la nota matemática v5.

## Requisitos y pruebas

Compilador C11 con enteros sin signo de 64 bits, Python 3 (biblioteca estándar). En una carpeta con los archivos:

```bash
sha256sum -c SHA256SUMS.txt
cc -O3 -std=c11 -o check_c independent.c
./check_c 2 6
cc -O3 -std=c11 -o check_cover_v2 coverage_v2.c
./check_cover_v2 2 15
./check_cover_v2 16 22
./check_cover_v2 23 26
./check_cover_v2 27 30
python3 audit_bounds.py
```

La certificación completa `./check_c 2 6` tiene resultados reproducidos en los JSON. Por defecto, `./check_c 2 6` tarda menos de unos minutos CPU en el equipo de esta auditoría. La cobertura completa puede tardar varios minutos. Ejecutar por rangos no debe solaparlos: la suma de cuatro tramos cubre todos los máximos entre 2 y 30 sin huecos.

* `independent.c`: el polinomio de rangos se calcula por primer encaje en un sufijo, con acumulados densos enteros; para cada rayo se calculan separadamente t=0 y t=1, sin cachés. La inversión se detecta por intersección exacta de intervalos enteros. `./check_c -p 2 1 3 1 4 1 5 1 6` muestra un polinomio completo.
* `coverage_v2.c`: enumera clases por inversión, aplica cada transformación del reductor y contrasta **las diferencias legítimamente conservadas**. Los transportes preservan cuatro diferencias de la ventana J; el recorte a déficit fijo solo las diferencias de pico.
* `audit_bounds.py`: autómata de cajas 0/1/2 y fracciones racionales exactas del umbral 13.
* `EUREKA01_NOTA_v5_2026-12-05.pdf`: texto lineal, PDF de ocho páginas. Para consultar código y fórmulas también está el Markdown.
* `u*`, `cov*`, `coverage_totals.json` y `box_analytic_exact.json`: salidas exactas registradas, sin aleatoriedad.

## Resultados principales

Mínimos u=2..6: 9.951.250 representantes, de ellos 8.189.916 rayos; cero inversiones de signo. Coincide en las cuatro columnas con el certificado original. Mínimos u=7..12 **no reproducidos en C**.

Cobertura: 29^5=20.511.149 huéspedes ordenados, (29^5+29^3)/2=10.267.769 órbitas; 947.700 asignadas al umbral u≥13, 66.000 al déficit negativo y 9.254.069 a reducciones. Cero casos sin rama o con invariante violado.

**Testigo de una afirmación que sería incorrecta:** ordenar las altas [2,3,3,4,14] y caparlas a [2,3,3,3,13] cambia la última de las cuatro diferencias de la ventana central: (7,-1,-4,-8) frente a (7,-1,-4,-7). La igualdad exigida por el lema de recorte se restringe a las diferencias invertidas de pico: (1,-7) en ambos.

El ejercicio es una **auditoría interna** y NO demuestra que la prueba universal haya recibido arbitraje matemático externo. Los resultados se preservan como candidatos pendientes de revisión.
