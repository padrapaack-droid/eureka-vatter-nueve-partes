# Cómo verificar la edición 0.1.0

Los bloques de comandos parten de la raíz del repositorio. Para preservar las huellas, usa una copia de trabajo cuando un programa regenere resultados. Los comandos suponen GNU/Linux y Bash. En macOS se puede sustituir `sha256sum` por `shasum -a 256` en las comprobaciones manuales.

## 1. Integridad y cotejo de resultados guardados

Esta comprobación requiere Python 3 con las aserciones activadas. Tarda segundos y lee las once filas ya calculadas.

```bash
(
  set -eu
  sha256sum -c MANIFIESTO_SHA256.txt
  for d in codigo/* revisiones/*_codigo
  do
    (cd "$d" && sha256sum -c SHA256SUMS*)
  done
  cd codigo/04_segunda_reproduccion_completa_2026-12-11
  python3 -E verify_results.py execution_rows.jsonl
)
```

Se esperan 11 filas con 6.597.178 representantes de déficit bajo, 70.374.339 rayos y 1.861.984 órbitas con mínimo empatado. El subtotal del mínimo único es 76.971.517. El total es 78.833.501.

El script `verify_results.py` coteja los recuentos con la tabla de referencia. Los campos de cero inversiones que imprime son constantes. El control de signos se realiza en el ejecutable C del apartado 3, que debe terminar con éxito. Un archivo de recuentos por sí solo no acredita los signos.

## 2. Controles de Claude

El siguiente bloque requiere Python 3. El barrido corto limita las cinco alturas a 8. Cambia 8 por 10 para comparar con las 29.889 clases de `barrido_H10.txt`.

```bash
(
  set -eu
  cd revisiones/comprobaciones_coordinador_Claude
  python3 aff.py 11 3
  python3 tied2.py
  python3 unimodal_barrido.py 8
)
```

## 3. Ejecución nueva del certificado para u de 2 a 12

Este bloque ejecuta la segunda implementación, escrita en C11. Los tiempos dependen del equipo. Una interrupción o un error de signo impide pasar al cotejo final. Los archivos temporales se guardan fuera del repositorio.

```bash
(
  set -eu
  cd codigo/04_segunda_reproduccion_completa_2026-12-11
  work=$(mktemp -d)
  echo "$work"
  cc -O3 -std=c11 -o "$work/replica_sigma" replica_sigma.c
  "$work/replica_sigma" 2 12 > "$work/new_run.jsonl"
  python3 -E verify_results.py "$work/new_run.jsonl"
)
```

Los once mínimos deben coincidir con `results.csv` en los recuentos y el programa debe terminar sin inversiones de signo.

## 4. Evidencias complementarias

- [Certificado original](codigo/01_certificado_original_2026-12-04/) del 4 de diciembre, con `verificar.js` para Node.js y su salida `replay.json`.
- [Reimplementación independiente](codigo/02_reimplementacion_independiente_2026-12-05/) en C para u de 2 a 6 y controles de cobertura.
- [Mínimo empatado y cobertura](codigo/03_cobertura_smt_y_minimo_empatado_2026-12-06/) con instrucciones para C11, Python 3 y Z3. Las 25 negaciones de obligaciones lineales dieron UNSAT. El único SAT es el control negativo deliberado NC01. Las identidades polinómicas quedan fuera del alcance de esa prueba.
- [Revisión E09 de v5](revisiones/arbitraje_E09_v5_2026-12-10_codigo/). En una copia de esa carpeta, ejecuta en orden `python3 franja.py`, `python3 geometria.py` y `python3 extremos.py`.
- [Revisión E09 de afinidad](revisiones/arbitraje_E09_afinidad_2026-12-11_codigo/). En una copia de esa carpeta, ejecuta `sh repetir.sh`. Requiere g++ con C++17, Python 3, SymPy y sha256sum.

La comprobación de los cálculos finitos deja abierta la revisión de los argumentos escritos, de las hipótesis externas y del encaje de cada reducción. El [estado de la demostración](ESTADO.md) identifica esas dependencias. La conciliación histórica de la diferencia neta de 305 en u = 2 permanece abierta. El recuento vigente es de 22.519 órbitas. El ejemplo con redondeo hacia abajo pierde 342 y no identifica el conjunto histórico.

## 5. Procedencia de esta edición

Claude reunió el paquete de partida el 11 de diciembre de 2026. Su ZIP original tiene SHA-256 `fc18398019a61604213efbabcc021661cbae2644d849eaec41fa7982aa332709`. Los hashes citados en las revisiones históricas identifican los originales previos a esta edición.

La edición para GitHub retira los enlaces e identificadores de la carpeta privada de los textos, del generador documental y de las notas PDF v6 y v6.1. Las referencias con copias disponibles se enlazan localmente cuando es posible. Se han ajustado el desglose de representantes, el alcance de las comprobaciones, la atribución y los metadatos de cita. Los programas de cálculo, las fórmulas y los resultados numéricos se conservan. `create_v61.py` documenta cómo se compuso la nota en su entorno original y remite a rutas históricas. No se necesita para verificar el certificado.

Los seis manifiestos internos y el manifiesto raíz corresponden a los archivos distribuidos en esta edición. `.gitattributes` evita que Git transforme los finales de línea. El manifiesto raíz cubre todos los archivos salvo él mismo.
