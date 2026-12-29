"""Word times for a long reading that came without them: Whisper hears it, then we line that up with our script.

Usage: python3 voice_times.py <audio.mp3> <text.txt> <out.words.json>   (text.txt = exactly what was read)
Words Whisper writes as digits ("$400,000") share the time of the gap between their neighbours, by length.
"""
import difflib, json, re, sys, whisper
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
want = [w for w in open(sys.argv[2]).read().split() if norm(w)]
seg = whisper.load_model("base.en").transcribe(sys.argv[1], word_timestamps=True, fp16=False)["segments"]
got = [w for s in seg for w in s["words"] if norm(w["word"])]
t = [None] * len(want)
for a, b, n in difflib.SequenceMatcher(None, [norm(w) for w in want], [norm(g["word"]) for g in got], autojunk=False).get_matching_blocks():
    for i in range(n): t[a + i] = (got[b + i]["start"], got[b + i]["end"])
hit = sum(x is not None for x in t); i = 0
while i < len(t):
    if t[i] is None:
        j = i
        while j < len(t) and t[j] is None: j += 1
        lo = t[i - 1][1] if i else 0; hi = t[j][0] if j < len(t) else got[-1]["end"]
        inside = [g for g in got if g["start"] >= lo - .01 and g["end"] <= hi + .01]
        if inside: lo, hi = inside[0]["start"], inside[-1]["end"]
        n = [len(norm(w)) for w in want[i:j]]; c = lo
        for m, w in enumerate(n): d = (hi - lo) * w / sum(n); t[i + m] = (c, c + d); c += d
        i = j
    else: i += 1
json.dump([{"text": w, "start": round(a, 3), "end": round(b, 3)} for w, (a, b) in zip(want, t)], open(sys.argv[3], "w"))
print(sys.argv[1].split("/")[-1], f"{hit}/{len(want)} words matched", "backwards:", sum(t[i + 1][0] < t[i][0] - .01 for i in range(len(t) - 1)))
