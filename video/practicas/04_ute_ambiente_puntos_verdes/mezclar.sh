#!/usr/bin/env bash
# Práctica 04: voz (Piper) + música sintetizada + ducking + loudnorm (-14 LUFS, TP objetivo -2.0 para que el AAC final quede <= -1.5) + mux.
# Requiere: video.mp4 renderizado (npm i && npm run render), piper-tts, numpy, soundfile, ffmpeg.
# Los intermedios van a build/ (ignorado por git).
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p build; cd build
V=es_AR-daniela-high
for f in $V.onnx $V.onnx.json; do [ -f $f ] || curl -sSfL -o $f "https://huggingface.co/rhasspy/piper-voices/resolve/main/es/es_AR/daniela/high/$f"; done
# Línea 3 al 112 % de duración: a velocidad normal "doce y catorce" quedaba en 0,5 s y no se entendía.
LS=(1 1 1.12 1 1)
i=1; while IFS= read -r l; do echo "$l" | python -m piper -m $V.onnx --length-scale ${LS[$((i-1))]} -f v$i.wav; i=$((i+1)); done < ../lines.txt
python ../musica.py
ffmpeg -loglevel error -y -i v1.wav -i v2.wav -i v3.wav -i v4.wav -i v5.wav -filter_complex "[0]adelay=400:all=1[a];[1]adelay=4900:all=1[b];[2]adelay=11400:all=1[c];[3]adelay=15900:all=1[d];[4]adelay=20900:all=1[e];[a][b][c][d][e]amix=inputs=5:normalize=0,aresample=44100,apad=whole_dur=27.5[v]" -map "[v]" -ac 1 voz.wav
SC="sidechaincompress=threshold=0.05:ratio=3:attack=15:release=350:makeup=1"
ffmpeg -loglevel error -y -i musica.wav -i voz.wav -filter_complex "[1]aformat=channel_layouts=stereo,asplit=2[vsc][vmix];[0][vsc]$SC[duck];[duck][vmix]amix=inputs=2:normalize=0:weights='0.55 1'[m]" -map "[m]" -ar 44100 premix.wav
J=$(ffmpeg -hide_banner -i premix.wav -af loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
MI=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(':'.join(f'{k}={d[v]}' for k,v in [('measured_I','input_i'),('measured_TP','input_tp'),('measured_LRA','input_lra'),('measured_thresh','input_thresh'),('offset','target_offset')]))")
ffmpeg -loglevel error -y -i premix.wav -af "loudnorm=I=-14:TP=-2.0:LRA=11:$MI:linear=true,aresample=48000" mezcla.wav
ffmpeg -loglevel error -y -i ../video.mp4 -i mezcla.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest ../final.mp4
ffmpeg -hide_banner -nostats -i ../final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A20 Summary | grep -E "I:|Peak:"
