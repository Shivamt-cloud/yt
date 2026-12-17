#!/bin/bash
# Render a HyperFrames project without ffprobe: render visuals silently, then
# mix the scene voiceovers in with ffmpeg at the same start times the page uses.
# Usage: render.sh <project_dir> <output.mp4>
set -euo pipefail
shim="$(cd "$(dirname "$0")" && pwd)/shim"
export PATH="$shim:$PATH"
# Point HyperFrames straight at our tools (its PATH search can miss the ffprobe stand-in).
export HYPERFRAMES_FFPROBE_PATH="$shim/ffprobe"
export HYPERFRAMES_FFMPEG_PATH="$(command -v ffmpeg)"
proj="$(cd "$1" && pwd)"; out="$2"
cd "$proj"
grep -v '<audio ' index.html > render-silent.html
hyperframes render -c ./render-silent.html -o "$proj/.silent.mp4" -w 4 -q delivery > "$proj/.render.log" 2>&1 || { tail -20 "$proj/.render.log"; exit 1; }

# Build the ffmpeg audio graph from the <audio> tags' src and data-start.
args=(); filt=""; n=0
while IFS='|' read -r src start; do
  args+=(-i "$src")
  ms=$(python3 -c "print(int(round($start*1000)))")
  filt+="[$((n+1)):a]adelay=${ms}|${ms}[a$n];"
  n=$((n+1))
done < <(python3 -c "
import re
for m in re.finditer(r'<audio[^>]*src=\"([^\"]+)\"[^>]*data-start=\"([\d.]+)\"', open('index.html').read()):
    print(m.group(1)+'|'+m.group(2))")
mix=""; for i in $(seq 0 $((n-1))); do mix+="[a$i]"; done
filt+="${mix}amix=inputs=$n:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,apad[aout]"

ffmpeg -loglevel error -y -i "$proj/.silent.mp4" "${args[@]}" -filter_complex "$filt" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$out"
rm -f render-silent.html "$proj/.silent.mp4"
echo "done: $out"
