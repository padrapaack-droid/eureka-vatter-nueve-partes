# EUREKA01 — Cobertura y mínimo empatado, 06-12-2026

Reproducción ejecutada: C11/GCC 14.2.0, Python 3.13.5, Z3 4.13.3.0 (API C a través de ctypes). No se ejecutó el verificador original ni se repitió el censo del mínimo único. Para esa rama solo se ejecutaron obligaciones simbólicas nuevas de la orden y un ejemplo ilustrativo de recorte. No se abrió una reserva ciega ni se contactó a nadie.

## Reproducción (Linux, gcc, Python 3, libz3.so.4)

```sh
sha256sum -c SHA256SUMS.txt
cc -O3 -std=c11 tied.c -o tied
./tied > tabla.csv
python controles.py
python cobertura_smt.py
```

Los `.smt2` son autónomos para Z3 con `-smt2`; cada negación tiene su log de prueba `(get-proof)` y cada consulta se hizo sin límite sobre A,B,C,D. `NC01` es un control negativo deliberado, SAT, no una obligación fallida. No se ha usado un comprobador externo de los objetos proof. La cobertura de las relaciones lineales no equivale a certificar formalmente los lemas polinómicos. Los archivos `tabla.csv`, `orbitas_u2.csv`, `multiconjuntos_u2.csv` proceden de una única ejecución C sobre la rama empatada; `controles.json` procede de recuento alternativo por altura máxima y Burnside y controles literales, con 40 huéspedes y sus reversos. No hay aleatoriedad en los censos. Los perfiles se verifican completos, no solo en J. El mayor A fue 93; cota del número de palabras ≤16·13²·94³=2.245.899.136, muy inferior a INT64_MAX (incluso el doble para operaciones de diferencias).

## Cotejo 305: no confundir cardinalidad con conjunto

En `orbitas_u2.csv` las columnas h1,…,h5 son las cinco altas EN ORDEN DE POSICIONES, canonicalizadas por inversión. Las columnas C,B,A son las alturas ordenadas; rama 0=Región I, rama 1=Región II. d1,…,d4 son las cuatro diferencias centrales. `multiconjuntos_u2.csv` contiene P, Q y R=(P+Q)/2. Hay 22.519 claves únicas. El archivo `diferencia_suelo_no_claude.csv` contiene 342 claves que se perderían con un suelo en vez de techo; **NO es la diferencia con Claude**. La auditoría del 06-12 solo contiene el total 22.214, no el código de su rama empatada ni las claves. No puede inferirse que su conjunto sea un subconjunto del nuestro: |solo E01|−|solo Claude|=305; la diferencia simétrica puede exceder 305. Para identificar exactamente las órbitas, exportar desde Claude un CSV `claude.csv` con h1,…,h5 y ejecutar:

```sh
python comparar_claude.py claude.csv
```

Se emiten `solo_E01.csv` y `solo_Claude.csv`, duplicados detectados y diferencia neta. Se probó la utilidad con un subconjunto sintético que elimina las primeras 305 claves; obtuvo 305 y 0. No se guarda ese subconjunto ni se confunde con datos de Claude.

## Alcance SMT

T01–T13: mínimo empatado. U01–U12: mínimo único, solo nuevas obligaciones lineales. La disminución estricta de una medida entera no negativa prueba terminación; los guards son exhaustivos, y cada paso preserva el orden y las hipótesis del lema de transporte en su punto reducido. Recorte tiene reconstrucción explícita del máximo y desigualdad A′≥B′ verificada. En el único, se detiene el descenso de cuatro altas cuando k≤K, suficiente porque la región original ya enumera estos puntos y los rayos desde ellos. El transporte de tres altas cuando D=u+1 y k>K deja la hipótesis del rayo; el recorte de k fijo preserva esa hipótesis. U12 verifica que para k≥2S+6 las cuatro diferencias de J pertenecen a la banda invertida del pico. La preservación de la pendiente por posición y paridad se usa como premisa del lema 4.1, no como resultado SMT. No se certifican las cotas geométricas ni las inyecciones del umbral 13.

La adenda v5.1 es un texto de sustitución autocontenido para los pasajes de v5, no el PDF completo reeditado. Conserva v5 y sus otros resultados. No reivindicar originalidad ni validación humana. Estado científico: prueba candidata. Próxima acción: cotejo de conjuntos de u=2 por el coordinador; revisión de hipótesis analíticas pendiente según su orden.
