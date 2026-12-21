# Herramientas, skills y conectores

Niveles: **A** probado acá · **B** fuente primaria · **C** afirmación del creador · **D** dudoso o no verificable. Verificado el 2026-12-21.

## Motores de video por código

| Herramienta | Qué hace | Licencia / costo | Instalación | Estado | Fuentes |
|---|---|---|---|---|---|
| **HyperFrames** (HeyGen) | HTML + CSS + GSAP → MP4 determinista. Skills para Claude Code | Apache 2.0, gratis | `npx skills add heygen-com/hyperframes` · CLI `npx hyperframes init/render`. Requiere Node ≥ 22.19 + FFmpeg | **A**: render 1080×1920, 30 fps, 6 s en 9 s ([práctica 01](../practicas/01_subtitulo_palabra_clave_hyperframes/)). Ojo: la plantilla carga GSAP desde jsDelivr, que está bloqueado acá → instalar `gsap` por npm | videos 05, 08 |
| **Remotion** | Video con React. Skills oficiales | **Licencia propia**: gratis para personas, empresas de ≤ 3 empleados y organizaciones sin fines de lucro; empresas más grandes necesitan licencia paga | `npx remotion skills add` | B | video 06 |
| **Lemo-Opuscar** | Biblioteca de 99 estilos de film en código (STYLE.md + demo) | Código MIT; **STYLE.md y prompts CC BY-NC 4.0**; los videos que producís son tuyos, incluso comerciales | `claude plugin marketplace add lemomo-ai/lemo-opuscar` → `claude plugin install lemo-opuscar@lemolab` | **A** como guía: se siguió el `STYLE.md` de Pictogram Motion con HyperFrames ([práctica 02](../practicas/02_pictogram_motion_desigualdad_emisiones/)). El repo se clona sin problema (257 MB). Su `setup.sh` no se ejecutó: es código de terceros y el entorno lo bloqueó | video 08 |
| deenukhan/animation-styles | 39 estilos de animación con Remotion | MIT (Remotion aparte) | skill | B (468 ★) | relacionado con video 03 |

## Descubrimiento de skills

| Herramienta | Licencia | Instalación | Estado |
|---|---|---|---|
| **find-skills / `npx skills`** (Vercel) | MIT | `npx skills add vercel-labs/skills --skill find-skills` | B. Ordena por popularidad: revisar cada skill antes de instalar |

## Audio, transcripción y análisis

| Herramienta | Uso | Licencia | Estado |
|---|---|---|---|
| **faster-whisper** | Transcripción local | MIT | **A**: modelo `small`, transcribió los 6 reels. Requiere un parche: con PyAV 19 hay que quitar `metadata_errors` en `faster_whisper/audio.py` (lo hace `setup_entorno_video.sh`) |
| **WhisperX** | Marcas de tiempo por palabra (subtítulos sincronizados) | BSD-2 | B |
| **MediaPipe** | Detección de cara (que el texto no la tape) | Apache 2.0 | B |
| **PySceneDetect** | Detección de cortes | BSD-3 | B |
| **DeepFilterNet** | Limpieza de ruido de voz | MIT o Apache 2.0 | B |
| **Piper TTS** (voz `es_AR-daniela-high`) | Narración local, sin servicios en línea | Código MIT; datos de la voz OpenSLR 61, CC BY-SA 4.0 (dar crédito) | **A** (práctica 03); calidad de pronunciación a revisar |
| **FFmpeg** | Corte, *ducking* (sidechaincompress), normalización (loudnorm), exportación | LGPL/GPL | **A**: ducking, loudnorm en dos pasadas y medición con ebur128 (práctica 03) |

## Conectores disponibles en esta cuenta (claude.ai)

| Conector | Uso para video | Estado |
|---|---|---|
| Google Drive | Bajar videos de referencia | **A** hasta 10 MB por archivo; más grandes, no |
| Canva | Diseño, assets, importar motion | disponible |
| AI Producer (OpusClip) | Edición asistida de video propio: subtítulos, encuadre, b-roll | disponible, sin probar; es un servicio externo con créditos |

## Red del entorno (hosts habilitados para video)

`huggingface.co`, `cdn-lfs.huggingface.co`, `cdn-lfs.hf.co`, `cas-bridge.xethub.hf.co`, `us.aws.cdn.hf.co`, `cas-server.xethub.hf.co` (modelos Whisper) y `www.instagram.com`, que no sirve: Instagram responde 429 a servidores en la nube. `www-cdn.oxfam.org` (verificación de datos). `cdn.jsdelivr.net` **no** está habilitado.

## Pagos o cerrados (no recomendados)

| Nombre | Por qué |
|---|---|
| "Máquina de reels animados" (video 01) | Pago único, sin nombre ni fuente pública. Lo mismo se logra con Lemo-Opuscar o HyperFrames |
| Skills de luciano.chattas (video 07) | No publicadas |
| Imitaciones de Zack D. Films | Usan Veo 3.1 vía MuAPI (pago) e imitan a un creador real |
