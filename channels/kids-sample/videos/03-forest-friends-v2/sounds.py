"""Cut the real animal recordings used in the song from the downloaded originals.
Usage: python3 sounds.py <folder with the originals>   -> song/assets/real/*.wav
Sources and licences are listed in exports/UPLOAD-NOTES.md."""
import subprocess, sys, pathlib
import numpy as np, wave
SR = 44100
OUT = pathlib.Path(__file__).resolve().parent / "song/assets/real"
# name: (file, low cut, high cut, [(start, end), ...] joined in order, gap between pieces, peak)
CUTS = {
    "wolf": ("wolf1.mp3", 200, 3000, [(64.0, 66.9)], 0, .4),
    "fox": ("fox.mp3", 300, 9000, [(.5, 1.4), (4.1, 4.8)], .1, .75),
    "squirrel": ("squirrel.mp3", 800, 10000, [(2.1, 4.1)], 0, .7),
    "frog": ("frog.mp3", 1200, 6000, [(6.6, 7.1), (8.7, 9.2), (22.3, 22.8)], .12, .7),
    "bird": ("bird.mp3", 1500, 9000, [(17.5, 19.4)], 0, .5),
    "owl": ("owl.ogg", 120, 2500, [(8.45, 10.1)], 0, .65),
    "forest": ("dawn.mp3", 400, 10000, [(5, 60)], 0, .10),
}


def load(path, lo, hi):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-af", f"highpass=f={lo},lowpass=f={hi}",
                          "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16) / 32768


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (f, lo, hi, parts, gap, peak) in CUTS.items():
        x = load(pathlib.Path(sys.argv[1]) / f, lo, hi)
        out = []
        for a, b in parts:
            p = x[int(a * SR):int(b * SR)].copy()
            n = int(SR * (2 if name == "forest" else .5 if name == "wolf" else .06)); m = int(SR * .04)
            p[:m] *= np.linspace(0, 1, m); p[-n:] *= np.linspace(1, 0, n)
            out += [p, np.zeros(int(gap * SR))]
        y = np.concatenate(out); y = y / np.abs(y).max() * peak
        with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())
        print(name, round(len(y) / SR, 2), "s")
