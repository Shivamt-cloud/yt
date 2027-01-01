# snap.sh <name> <t1,t2,...>  Run inside a composition folder. Frames go to $SNAP_DIR/<name>, plus <name>.jpg (one sheet).
[ -n "$1" ] && [ -n "$2" ] && [ -n "$SNAP_DIR" ] || { echo "usage: SNAP_DIR=<folder> snap.sh <name> <times>"; exit 1; }
export PATH="$HOME/.local/bin:$PATH" HYPERFRAMES_FFMPEG_PATH="$(command -v ffmpeg || echo $HOME/.local/bin/ffmpeg)"
export HYPERFRAMES_FFPROBE_PATH="$(git rev-parse --show-toplevel)/tools/shim/ffprobe"
O="$SNAP_DIR/$1-$(date +%H%M%S)"; mkdir -p "$O"
hyperframes snapshot --at $2 --no-end -o "$O" > "$O.log" 2>&1 || tail -3 "$O.log"
ffmpeg -v error -y -pattern_type glob -i "$O/frame-*.png" -vf "scale=340:-1,tile=5x2" -frames:v 1 "$SNAP_DIR/$1.jpg" && echo "$SNAP_DIR/$1.jpg"
