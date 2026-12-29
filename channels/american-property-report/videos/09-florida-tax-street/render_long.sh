#!/bin/bash
# Renders the four parts two at a time, joins them, then adds voice, music and effects. Usage: render_long.sh <ABSOLUTE out.mp4> [parts to redo, default "0 1 2 3"]
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; root="$(cd "$H" && git rev-parse --show-toplevel)"; shim="$root/tools/shim"
export PATH="$shim:$HOME/.local/bin:$PATH" HYPERFRAMES_FFPROBE_PATH="$shim/ffprobe" HYPERFRAMES_FFMPEG_PATH="$(command -v ffmpeg)"
r(){ cd "$H/part$1"; hyperframes render -c ./index.html -o "$H/part$1/.v.mp4" -w 3 -q delivery > .render.log 2>&1 || { tail -5 .render.log; return 1; }; }
parts=(${2:-0 1 2 3}); for ((i=0;i<${#parts[@]};i+=2)); do r "${parts[i]}" & p1=$!; p2=; if ((i+1<${#parts[@]})); then r "${parts[i+1]}" & p2=$!; fi; wait $p1; [ -z "$p2" ] || wait $p2; done
cd "$H"; for i in 0 1 2 3; do echo "file 'part$i/.v.mp4'"; done > .list.txt
python3 "$root/tools/sfx.py" long/assets/sfx "$(python3 -c "import json;print(json.load(open('long/audio.json'))['T'])")"
python3 - "$1" <<'P'
import json,subprocess,sys
a=json.load(open('long/audio.json'));inp=['-f','concat','-safe','0','-i','.list.txt'];f=[]
cl=[(f'long/assets/vo/{n}',t) for n,t in a['vo']]+[('long/assets/sfx/bed.wav',0)]+[(f'long/assets/sfx/{n}.wav',t) for n,t in a['fx']]
for i,(p,t) in enumerate(cl): inp+=['-i',p]; f.append(f'[{i+1}:a]aresample=48000,adelay={int(t*1000)}:all=1[a{i}]')
g=';'.join(f)+';'+''.join(f'[a{i}]' for i in range(len(cl)))+f'amix=inputs={len(cl)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,apad[o]'
open('.graph.txt','w').write(g)
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',g,'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',sys.argv[1]],check=True)
P
echo "done $1"
