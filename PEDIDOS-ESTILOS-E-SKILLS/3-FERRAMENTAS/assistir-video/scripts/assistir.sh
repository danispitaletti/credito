#!/usr/bin/env bash
# Uso: assistir.sh <link-ou-arquivo> [pasta-de-trabalho] [segundos-entre-frames]
# Baixa (se for link), transcreve com Whisper (faster-whisper) e extrai frames.
set -euo pipefail
SRC="$1"; WORK="${2:-$(mktemp -d /tmp/assistir-video.XXXXXX)}"; STEP="${3:-10}"
mkdir -p "$WORK/frames"

# 1) Ferramentas (instala o que faltar)
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
command -v yt-dlp >/dev/null || pip install -q --break-system-packages "yt-dlp[default]"
python3 -c "import faster_whisper" 2>/dev/null || pip install -q --break-system-packages faster-whisper

# 2) Vídeo
if [[ -f "$SRC" ]]; then VIDEO="$SRC"; else
  JS=""; command -v node >/dev/null && JS="--js-runtimes node"
  yt-dlp $JS -q --no-playlist -f "bv*[height<=720]+ba/b[height<=720]/b" \
    --merge-output-format mp4 --write-info-json -o "$WORK/video.%(ext)s" "$SRC"
  VIDEO="$(ls "$WORK"/video.* | grep -v '\.json$' | head -1)"
fi

# 3) Áudio + transcrição (idioma detectado automaticamente)
ffmpeg -loglevel error -y -i "$VIDEO" -vn -ac 1 -ar 16000 "$WORK/audio.wav"
python3 - "$WORK/audio.wav" "$WORK/transcricao.txt" <<'PY'
import sys, wave, numpy as np
from faster_whisper import WhisperModel
w = wave.open(sys.argv[1]); audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, info = m.transcribe(audio, vad_filter=True)
with open(sys.argv[2], "w") as f:
    f.write(f"# idioma: {info.language} ({info.language_probability:.0%})\n")
    for s in segs:
        f.write(f"[{int(s.start//60):02d}:{int(s.start%60):02d}] {s.text.strip()}\n")
PY

# 4) Frames: 1 a cada STEP segundos (o primeiro em ~1s), 768px de largura
ffmpeg -loglevel error -y -ss 1 -i "$VIDEO" -vf "fps=1/$STEP,scale=768:-2" -q:v 4 "$WORK/frames/f_%03d.jpg"

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO")
echo "PASTA=$WORK"
echo "DURACAO_S=${DUR%.*}"
echo "FRAMES=$(ls "$WORK/frames" | wc -l) (frame N ≈ segundo 1+(N-1)*$STEP)"
[[ -f "$WORK/video.info.json" ]] && python3 -c "import json,sys;d=json.load(open(sys.argv[1]));print('TITULO=',d.get('title'));print('AUTOR=',d.get('uploader'));print('LEGENDA=',(d.get('description') or '')[:3000])" "$WORK/video.info.json"
