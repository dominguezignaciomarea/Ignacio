#!/usr/bin/env bash
# Prepara el entorno para producir y analizar video. Idempotente.
# Uso: bash video/setup_entorno_video.sh
set -euo pipefail
export HF_HUB_DISABLE_XET=1   # la red del entorno no admite todos los hosts de Xet

pip install -q faster-whisper Pillow imagehash yt-dlp
# faster-whisper 1.2.x pasa metadata_errors a av.open(), que PyAV >= 15 ya no acepta
F=$(python -c "import faster_whisper,os;print(os.path.join(os.path.dirname(faster_whisper.__file__),'audio.py'))")
sed -i 's/av.open(input_file, mode="r", metadata_errors="ignore")/av.open(input_file, mode="r")/' "$F"

# Modelo Whisper multilingüe (≈ 480 MB, queda en ~/.cache/huggingface)
python -c "from faster_whisper import WhisperModel; WhisperModel('small', device='cpu', compute_type='int8')"

# Prueba final: HyperFrames renderiza la práctica 01
D=$(mktemp -d); cp -r "$(dirname "$0")/practicas/01_subtitulo_palabra_clave_hyperframes/." "$D"/
(cd "$D" && npm i -s gsap@3.15.0 >/dev/null && npx --yes hyperframes@0.10.58 render -o "$D/prueba.mp4" >/dev/null)
ffprobe -v error -show_entries stream=width,height -of csv=p=0 "$D/prueba.mp4" && echo "OK: entorno de video listo"
