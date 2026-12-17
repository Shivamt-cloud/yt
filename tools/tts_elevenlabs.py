"""Voiceover with ElevenLabs: per-scene MP3s plus word timings (same output as tts.py).

Usage:
  python3 tts_elevenlabs.py --list-voices
  python3 tts_elevenlabs.py <script.json> <long|short> <out_dir> <voice_id> [model_id]

API key: set ELEVENLABS_API_KEY, or save the key on its own line in
~/.config/elevenlabs/api_key (create that file yourself; never paste the key into chat).
Monetized YouTube use needs a paid ElevenLabs plan (Starter or higher); the free plan is
non-commercial with attribution.

Writes <out_dir>/<id>.mp3 and <out_dir>/timings.json:
  [{"id", "file", "duration", "words": [{"w", "start", "end"}]}]
"""
import base64, json, os, pathlib, subprocess, sys
import requests

API = "https://api.elevenlabs.io"
KEY_FILE = pathlib.Path.home() / ".config/elevenlabs/api_key"


def api_key():
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key and KEY_FILE.exists():
        key = KEY_FILE.read_text().strip()
    if not key:
        sys.exit(f"No ElevenLabs API key. Set ELEVENLABS_API_KEY or put the key in {KEY_FILE}")
    return key


def words_from_alignment(al):
    """Turn character-level timings into word timings."""
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, ws, we = [], "", None, None
    for ch, s, e in zip(chars, st, en):
        if ch.isspace():
            if cur:
                words.append({"w": cur, "start": round(ws, 3), "end": round(we, 3)})
            cur, ws = "", None
            continue
        if ws is None:
            ws = s
        cur, we = cur + ch, e
    if cur:
        words.append({"w": cur, "start": round(ws, 3), "end": round(we, 3)})
    return words


def duration(path):
    err = subprocess.run(["ffmpeg", "-i", str(path)], capture_output=True, text=True).stderr
    h, m, s = err.split("Duration: ")[1].split(",")[0].split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def list_voices():
    r = requests.get(f"{API}/v1/voices", headers={"xi-api-key": api_key()}, timeout=60)
    r.raise_for_status()
    for v in r.json().get("voices", []):
        labels = v.get("labels") or {}
        print(f"{v['voice_id']}  {v['name']:24s} {labels.get('accent', ''):12s} {labels.get('gender', ''):8s} {labels.get('age', '')}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--list-voices":
        return list_voices()
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    script_path, key, out_dir, voice_id = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]), sys.argv[4]
    model = sys.argv[5] if len(sys.argv) > 5 else "eleven_multilingual_v2"
    out_dir.mkdir(parents=True, exist_ok=True)
    headers = {"xi-api-key": api_key(), "Content-Type": "application/json"}
    scenes, res = json.load(open(script_path))[key], []
    prev = None
    for sc in scenes:
        body = {"text": sc["text"], "model_id": model,
                "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.0, "use_speaker_boost": True}}
        if prev:
            body["previous_text"] = prev  # keeps intonation consistent across scenes
        r = requests.post(f"{API}/v1/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128",
                          headers=headers, json=body, timeout=180)
        if r.status_code != 200:
            sys.exit(f"ElevenLabs error {r.status_code} on scene {sc['id']}: {r.text[:300]}")
        data = r.json()
        path = out_dir / f"{sc['id']}.mp3"
        path.write_bytes(base64.b64decode(data["audio_base64"]))
        al = data.get("alignment") or data.get("normalized_alignment")
        res.append({"id": sc["id"], "file": path.name, "duration": round(duration(path), 3), "words": words_from_alignment(al)})
        print(f"{sc['id']:12s} {res[-1]['duration']:6.2f}s  {len(res[-1]['words'])} words")
        prev = sc["text"]
    json.dump(res, open(out_dir / "timings.json", "w"), indent=1)
    print("total", round(sum(r["duration"] for r in res), 2))


if __name__ == "__main__":
    main()
