# Eureka 01 · Dictamen favorable de Kimi sobre nueve partes v1

**Recibido:** 4 de diciembre de 2026. **Fuente:** dictamen de Kimi compartido por el usuario en su conversación privada. Se archiva el texto íntegro más abajo. Es una revisión por IA, no un informe de arbitraje humano ni una evaluación de prioridad.

**Objeto:** unimodalidad por rangos del ideal principal de `(a,1,b,1,c,1,d,1,e)` bajo el orden de subpalabras generalizadas, para las cinco partes altas enteras ≥2, sin cota de tamaño o déficit y admitiendo empates. La prueba es asistida por ordenador; no se extiende a todas las composiciones de nueve partes.

- [Demostración v1](../docs/historial/MANUSCRITO_EXTENSO_candidata_2026-12-04.md).
- [Contenido del ZIP de auditoría v1](../codigo/01_certificado_original_2026-12-04), SHA-256 del ZIP original `13e520fe703e02a510fc781ecbe1cf0ff1b2997b2d26dbbcee75629f44151ea8`.
- **Estado:** revisión favorable de los tres puntos nuevos, sobre las premisas públicas citadas y el antecedente revisado de siete partes. No se altera ninguno de los archivos de la v1.

---

## Dictamen de los tres puntos nuevos

**Los tres son válidos. No he encontrado ninguna omisión ni un contraejemplo.**

### 1. Margen de medio punto en el umbral 13: **válido**

Para cuatro altas, con \(v=u-1\), la cota final es:

\[
-2v+10+13{,}5=-2v+23{,}5.
\]

En \(u=13\), \(v=12\), queda exactamente \(-\tfrac12\), y después decrece.

En la rama más ajustada de cinco altas, \(y<s\):

- Margen ideal doble en \(v=12\):
  \[
  v^2+v-\frac34=155{,}25.
  \]
- Error de traslación y discretización: \(53{,}5\).
- Resto:
  \[
  \frac{23u+106}{4}=\frac{405}{4}=101{,}25.
  \]

Por tanto:

\[
155{,}25-53{,}5-101{,}25=\boxed{0{,}5}.
\]

La cota completa es \(-v^2+\frac{19}{4}v+\frac{173}{2}\), estrictamente negativa y decreciente desde \(v=12\). Las demás ramas quedan con márgenes mayores. La franja baja también supera sus pérdidas en \(u=13\); no aparece allí una excepción oculta.

### 2. Reducción a representantes: **válida**

La cobertura cierra en todos los bordes:

- \(k<0\) queda resuelto por los signos exteriores.
- El recorte a déficit fijo conserva exactamente las diferencias y mantiene \(A'\ge B'\) y las cuatro altas por encima de \(u\).
- El traslado de cuatro altas termina con \(D=u+1\) o con \(k\le K\).
- Cuando todavía \(k>K\), el recorte simultáneo de tres altas termina con \(G\) acotado o \(C\le D+2\); ambos casos implican \(k\le K\).
- El recorte final conserva la parte constante y también la pendiente del rayo: mantiene posiciones, paridad y \(j-N/2\).
- El caso de mínimo empatado se enumera por separado mediante la reducción de tres grandes.

La enumeración del código reproduce exactamente esas ramas. La cota \(9u+41\) da máximo **149** para \(u=12\); los representantes empatados quedan por debajo. El uso de una sola órbita por inversión tampoco omite casos.

### 3. Comprobación de signos: **válida**

El verificador examina las **cuatro diferencias centrales completas**. En los casos estáticos detecta todo negativo seguido de un positivo.

En cada rayo:

- Calcula intervalos enteros exactos donde \(d_i+ts_i<0\) y donde una diferencia posterior es estrictamente positiva.
- Una intersección no vacía produciría una inversión; una intersección vacía para todos los pares certifica **todo entero \(t\ge0\)**.
- Omitir pares inicialmente ordenados es correcto porque las pendientes son estrictamente decrecientes: ese orden no puede invertirse posteriormente.
- Los suelos y techos tratan correctamente los valores estrictos y los ceros. Contrasté además las fórmulas de intervalo de forma exhaustiva en enteros pequeños, sin discrepancias.

La ejecución completa reprodujo las once filas: **78.833.501 representantes**, **70.374.339 rayos** y **315.479.816 evaluaciones registradas**. El contraste independiente de rayos también pasó.

**Conclusión:** los tres puntos nuevos quedan cerrados. Con las premisas públicas citadas y la base de siete partes previamente validada, la candidata de nueve partes no presenta un hueco en la reducción, el umbral 13 o el certificado de signos.
