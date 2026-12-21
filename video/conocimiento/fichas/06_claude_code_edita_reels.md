# 06 — "Este reel lo editó entero Claude Code"

- **Archivo Drive:** "Este Reel no lo he editado yo- lo ha editado entero Claude Code 🤯…" (`13MAF3zg28p_kamLJUM8ga-hkaCsG-H-8`)
- **Duración / formato:** 56,8 s · 720×1280
- **Idioma:** español (España)
- **Formato del reel:** cara a cámara + overlays + lista de herramientas + embudo "comentá EDITAR"

## Qué promete
Que con 4 videos de referencia Claude Code aprende tu estilo (subtítulos, palabras clave grandes, zooms) y edita igual que vos, con 6 herramientas gratuitas que instala solo. **C**: las herramientas existen (B); "edita igual que yo" no está demostrado.

## Transcripción clave
- 00:00 "Le pasé cuatro vídeos míos de referencia y ha estudiado mi estilo, los subtítulos, las palabras clave en grande, los zooms…"
- 00:18–00:37 Las herramientas y su función (abajo).
- 00:48 "Al final hace una prueba para ver que todo funciona…"

## Lo que se ve en pantalla
- Panel "Claude Code · editando este reel 24%" con pistas TEXTO / ZOOM / SONIDO.
- Tarjetas numeradas 01/06 a 06/06: **REMOTION** "monta el video con código" (`$ npx remotion skills add`, `<Subtitulos animados />`); **WHISPERX** "sabe cuándo decís cada palabra" (marcas de tiempo por palabra: "en 27,06 s · qué 27,18 s · momento 27,36 s"); **MEDIAPIPE** "detecta tu cara" (recuadro + "✓ CARA"); **PYSCENEDETECT** "encuentra los cortes"; **DEEPFILTERNET** "limpia el ruido de la voz" (onda RUIDO); **FFMPEG** "baja la música y exporta" (onda MÚSICA atenuada bajo VOZ = *ducking*).
- Terminal: "Instala mi kit de edición de Reels…" → ✓ Remotion + skills, ✓ WhisperX, ✓ MediaPipe, ✓ PySceneDetect, ✓ DeepFilterNet, ✓ ffmpeg, ✓ Prueba final.

## Técnicas enseñadas
| Técnica | Explicación | Evidencia | Transferible / coyuntural |
|---|---|---|---|
| Subtítulos con tiempo por palabra | WhisperX alinea cada palabra con el audio → animación sincronizada | B (README WhisperX) | transferible |
| Texto que no tapa la cara | MediaPipe detecta la cara; los textos se ubican fuera de ese recuadro | B | transferible |
| Detección de cortes | PySceneDetect encuentra cambios de plano para ritmo y zooms | B | transferible |
| Limpieza de voz | DeepFilterNet suprime ruido | B | transferible |
| *Ducking* + volumen final | ffmpeg baja la música cuando hay voz (sidechaincompress) y normaliza el volumen (loudnorm) | B (filtros de ffmpeg documentados) | transferible |
| Aprender el estilo de referencias | Analizar videos propios para extraer reglas de edición | C | transferible (es lo que hace este protocolo) |
| Prueba final automática | Verificar la instalación antes de editar | buena práctica | transferible |

## Herramientas
| Nombre | Fuente primaria | Costo / licencia | Evidencia |
|---|---|---|---|
| Remotion + skills | github.com/remotion-dev/remotion (80,7 k ★), remotion-dev/skills | **Gratis solo para personas, empresas de hasta 3 empleados y organizaciones sin fines de lucro**; empresas más grandes pagan | B (LICENSE.md leído) |
| WhisperX | github.com/m-bain/whisperX (27 k ★) | BSD-2 | B |
| MediaPipe | github.com/google-ai-edge/mediapipe (38 k ★) | Apache 2.0 | B |
| PySceneDetect | github.com/Breakthrough/PySceneDetect (5,9 k ★) | BSD-3 | B |
| DeepFilterNet | github.com/Rikorose/DeepFilterNet (5,3 k ★) | MIT o Apache 2.0, a elección (README) | B |
| FFmpeg | ffmpeg.org | LGPL/GPL | **A** (instalado y usado acá) |

## Análisis del propio video como pieza
- **Gancho:** rótulo enorme "CLAUDE CODE" en naranja detrás de la persona.
- **Subtítulos:** una palabra blanca, bold, centrada a la altura del pecho.
- **Overlays:** tarjetas crema con título condensado mayúscula + número "0X/06" + subtítulo naranja. Coherencia de sistema.
- **Ritmo:** ~5 s por herramienta.

## Lo que no muestra / críticas
- "Todas gratis" omite la licencia de Remotion para empresas.
- El prompt de instalación y la "lista completa" se piden por mensaje privado.
- No muestra cuánto se corrigió a mano ni cuántas iteraciones hicieron falta.

## Práctica realizada
Pendiente: tubería WhisperX (o faster-whisper con marcas por palabra) → subtítulos → HyperFrames; y *ducking* con ffmpeg.

## Para aplicar en nuestros videos
1. Armar nuestro "kit" con las mismas piezas y una prueba final (ver `video/setup_entorno_video.sh`).
2. Para UTE AMBIENTE: revisar si califica para la licencia gratuita de Remotion (sin fines de lucro), o usar HyperFrames.
