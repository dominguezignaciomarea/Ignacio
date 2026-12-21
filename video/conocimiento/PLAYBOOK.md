# PLAYBOOK: producir un video corto propio

Versión 1 (2026-12-21). Sale de 6 de los 8 videos de referencia y de 2 prácticas con nivel A. Versión 1.1 (2026-12-21): se suman los aprendizajes de la práctica 04, el primer video UTE AMBIENTE. Solo incluye pasos con nivel A o B. Se amplía cuando se procesen los videos 02 y 04 y las prácticas de audio.

## 0. Preparar el entorno (sesión nueva)
`bash video/setup_entorno_video.sh`: instala la transcripción, el modelo Whisper y prueba un render con HyperFrames.

## 1. Idea y dato
- Un video = una idea. Si hay un dato, que tenga **fuente primaria verificada** y que la fuente aparezca en pantalla **con el año de los datos**. Leer la metodología: qué mide exactamente el número (en la práctica 03, "emisiones" eran "emisiones por consumo individual", el 64 % del total) y ajustar el texto a eso.
- Si la fuente registra el descargo de la parte criticada (por ejemplo, las notas del organismo auditado en un informe de auditoría), mostrarlo en una línea. Es más justo y protege la credibilidad (práctica 04).
- Escribir el gancho del primer segundo: pregunta ("¿Quién emite?"), dato que sorprenda o promesa concreta. Nunca exagerar lo que el video no cumple.

## 2. Estilo
- Elegir **un** estilo y mantenerlo en toda la serie. Para comparar opciones, aplicar el método "mismo sujeto, estilo variable" (ficha 03).
- Fuentes de estilo: el `STYLE.md` de Lemo-Opuscar (99 estilos; CC BY-NC, solo como guía) o un estilo propio de UTE AMBIENTE derivado de `UTE_AMBIENTE_guia_de_estilo.md`.
- **UTE AMBIENTE en 9:16:** el sistema del carrusel 4:5 llevado a vertical. Fondo negro, títulos en Red Hat Display Black en mayúsculas alineados a la derecha, cuerpo en Poppins, Verde Hoja / Azul Cielo / Arena, papel rasgado, 5 puntos de paginación y logo sobre Arena al cierre. Plantilla: `video/practicas/04_ute_ambiente_puntos_verdes/`. El logo tiene letras oscuras: nunca va directo sobre negro.
- Paleta con contraste medido (≥ 4,5:1 para texto chico, ≥ 3:1 para títulos grandes).

## 3. Guion y tiempos
- Tempo fijo (por ejemplo 120 BPM, beat = 0,5 s). Cada corte y cada acción clave cae en un beat.
- Un concepto por plano. Cada número o texto que hay que leer queda ≥ 1,6 s.
- Con narración: grabar la voz primero; las escenas siguen las marcas de tiempo por palabra (fichas 01 y 06).

## 4. Construcción (motor: HyperFrames)
- `npx hyperframes init <nombre> --resolution portrait --non-interactive --skip-skills`.
- **GSAP y tipografías por npm** (`gsap`, `@fontsource/*`): jsDelivr y Google Fonts no están habilitados en el entorno.
- Subtítulos: palabra por palabra, una palabra clave resaltada por frase (práctica 01).
- Texto: entra subiendo desde una máscara. Nada de disolvencias ni temblores salvo que el estilo los pida.
- **Zonas seguras de Reels (estimación, nivel C):** el texto clave va entre y≈150 y y≈1200. Abajo (≈ los últimos 300 px) y a la derecha en la mitad inferior quedan la leyenda y los íconos de la app. Los títulos alineados a la derecha deben terminar antes de y≈1200.
- Líneas de título: ajustar el tamaño en el navegador (achicar hasta que `scrollWidth` entre en la caja) en vez de adivinar cuánto mide cada palabra.
- `npx hyperframes lint`: 0 errores antes de renderizar. Evitar selectores con *template literals*.

## 5. Render y autorrevisión
- `npx hyperframes render --fps <24|30> -o out.mp4`.
- Extraer 4–8 fotogramas (`ffmpeg … select … tile`) y **mirarlos**: texto cortado, contraste, superposiciones, tiempos de lectura. Corregir y volver a renderizar.
- Verificar con `ffprobe`: 1080×1920 y la duración esperada.

## 6. Audio (nivel A, práctica 03)
1. **Voz primero.** Humana si es para publicar; si no, Piper local (`es_AR-daniela-high`, con crédito CC BY-SA). Una línea por plano.
   - **Inteligibilidad de la voz sintética:** transcribir cada línea por separado. Si Whisper no reconoce una palabra clave (en la práctica 04, "cerró casi" → "se evoca así"; "doce y catorce" duraba 0,5 s → "2014"), reescribir ("eliminó") o frenar esa línea con `--length-scale 1.12`. Escribir años y cifras en palabras para Piper.
2. **Marcas por palabra** (faster-whisper `word_timestamps=True`) → cada número o palabra clave aparece en la palabra que lo nombra. Los cortes de plano quedan en la grilla del beat.
3. **Música** en el tempo del video, con acentos en cada corte y medio beat o un beat de silencio antes del golpe final.
4. **Ducking:** `sidechaincompress=threshold=0.05:ratio=3:attack=15:release=350` → la música baja ~10 dB bajo la voz. Medirlo sobre la rama de música, no restando pistas.
5. **Normalizar** en dos pasadas: `loudnorm=I=-14:TP=-1.5` (con AAC el pico sube ~0,5 dB, por eso −1,5 para llegar a ≤ −1). En la práctica 04 la música es más densa: con TP −1,5 el AAC llegó a −1,1 dBFS. Con TP −2,0 quedó en −1,9. Medir siempre el archivo final.
6. **Verificar:** `ebur128=peak=true` (LUFS y pico) y el ataque de cada golpe por umbral (±15 ms). La voz limpia con DeepFilterNet queda en nivel B (no hizo falta con voz sintética).

## 7. Publicación
- Subtítulos siempre. Fuente del dato en pantalla y en el texto de la publicación.
- Llamado a la acción honesto: nada de "comentá X" para retener información que se puede dar en el texto.

## No hacer
- Copiar estilos, personajes o marcas de creadores reales.
- Publicar datos sin fuente o con fuente no verificada.
- Usar Remotion en una organización con fines de lucro de más de 3 empleados sin licencia.
- Ejecutar scripts de instalación de terceros sin revisarlos.
