"""Generate per-scene voiceover MP3s and word timings with edge-tts.

Usage: python3 tts.py <script.json> <long|short> <out_dir> [voice] [rate]
Writes <out_dir>/<id>.mp3 and <out_dir>/timings.json:
  [{"id", "file", "duration", "words": [{"w", "start", "end"}]}]
"""
import asyncio, json, subprocess, sys, pathlib
import edge_tts

script_path, key, out_dir = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
voice = sys.argv[4] if len(sys.argv) > 4 else "en-US-AndrewNeural"
rate = sys.argv[5] if len(sys.argv) > 5 else "+0%"
out_dir.mkdir(parents=True, exist_ok=True)
scenes = json.load(open(script_path))[key]


def duration(path):
    # ffmpeg prints "Duration: HH:MM:SS.xx" on stderr; no ffprobe needed.
    err = subprocess.run(["ffmpeg", "-i", str(path)], capture_output=True, text=True).stderr
    h, m, s = err.split("Duration: ")[1].split(",")[0].split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


async def one(scene):
    path = out_dir / f"{scene['id']}.mp3"
    words = []
    com = edge_tts.Communicate(scene["text"], voice, rate=rate, boundary="WordBoundary")
    with open(path, "wb") as f:
        async for chunk in com.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                st = chunk["offset"] / 1e7
                words.append({"w": chunk["text"], "start": round(st, 3),
                              "end": round(st + chunk["duration"] / 1e7, 3)})
    return {"id": scene["id"], "file": path.name, "duration": round(duration(path), 3), "words": words}


async def main():
    sem = asyncio.Semaphore(3)  # a few lines at once; the free service sometimes drops a connection, so retry

    async def safe(s):
        for k in range(5):
            try:
                async with sem:
                    return await one(s)
            except Exception as e:
                if k == 4:
                    raise
                print("retry", s["id"], type(e).__name__)
                await asyncio.sleep(2 * (k + 1))
    res = await asyncio.gather(*(safe(s) for s in scenes))
    json.dump(res, open(out_dir / "timings.json", "w"), indent=1)
    for r in res:
        print(f"{r['id']:12s} {r['duration']:6.2f}s  {len(r['words'])} words")
    print("total", round(sum(r["duration"] for r in res), 2))

asyncio.run(main())
