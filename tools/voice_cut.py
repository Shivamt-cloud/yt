"""Cut one long ElevenLabs reading into the per-scene MP3s and word times our engines use.

Usage: python3 voice_cut.py <script.json> <key> <out_dir> <speed> <takes.json>
takes.json: [{"file": "a.mp3", "words": [{"text","start","end"}...]}, ...] in script order (one or more scenes per take).
Writes <out_dir>/<id>.mp3 and timings.json, same format as tts.py. Stops if the spoken words differ from the script.
"""
import json, pathlib, re, subprocess, sys
script, key, out, speed, takes = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
out.mkdir(parents=True, exist_ok=True); norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
scenes = json.load(open(script))[key]; todo = []; n = 0
def quiet(f):
    """Middle and edges of every pause in the take, so scenes are cut in real silence."""
    e = subprocess.run(["ffmpeg", "-i", f, "-af", "silencedetect=n=-38dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
    return list(zip(map(float, re.findall(r"silence_start: ([\d.-]+)", e)), map(float, re.findall(r"silence_end: ([\d.]+)", e))))
for t in json.load(open(takes)):
    Q = quiet(t["file"])
    w, i = [x for x in t["words"] if norm(x["text"])], 0
    while i < len(w):
        s = scenes[n]; want = [x for x in s["text"].split() if norm(x)]; got = w[i:i + len(want)]
        assert [norm(x) for x in want] == [norm(x["text"]) for x in got], f"{s['id']}: spoken words differ from the script"
        def gap(x, y):   # the longest pause around the join between two scenes
            c = [q for q in Q if q[1] > x - .5 and q[0] < y + .5]; assert c, f"no pause near {s['id']} at {x:.1f}s"
            return max(c, key=lambda q: q[1] - q[0])
        a = 0 if i == 0 else max(gap(w[i - 1]["end"], got[0]["start"])[1] - .1, 0)
        b = got[-1]["end"] + .25 if i + len(want) >= len(w) else gap(got[-1]["end"], w[i + len(want)]["start"])[0] + .15
        todo.append((s["id"], t["file"], a, b, got)); i += len(want); n += 1
assert n == len(scenes), "some scenes were not read"
def cut(x):
    i, f, a, b, got = x; d = (b - a) / speed
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{b-a:.3f}", "-i", f, "-af", f"atempo={speed},afade=t=in:d=0.02,afade=t=out:st={d-.06:.3f}:d=0.06", "-ar", "48000", "-b:a", "192k", str(out / f"{i}.mp3")], check=True)
    r = lambda v: round((v - a) / speed, 3)
    return {"id": i, "file": f"{i}.mp3", "duration": round(d, 3), "words": [{"w": g["text"], "start": max(0, r(g["start"])), "end": min(r(g["end"]), round(d, 3))} for g in got]}
from concurrent.futures import ThreadPoolExecutor
res = list(ThreadPoolExecutor(4).map(cut, todo)); json.dump(res, open(out / "timings.json", "w"), indent=1)
print({r["id"]: r["duration"] for r in res}, "total", round(sum(r["duration"] for r in res), 1))
