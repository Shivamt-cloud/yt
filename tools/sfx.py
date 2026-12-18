"""Original sound effects and a quiet music bed for the property channel, all synthesized.
Usage: python3 tools/sfx.py <out_dir> <seconds>   -> whoosh, thud, ding, tick .wav and bed.wav
Levels are baked in, because render.sh mixes every <audio> tag at full volume."""
import pathlib, sys, wave
import numpy as np
SR = 44100
hz = lambda n: 440 * 2 ** ((n - 69) / 12)


def save(p, x, peak):
    x = x / np.abs(x).max() * peak
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())


def smooth(x, n):
    return np.convolve(x, np.ones(n) / n, "same")


def bed(sec, bpm=92):
    """Soft electric-piano chords (Am7 - Fmaj7 - C - G), round bass, light kick and hat."""
    beat = 60 / bpm; out = np.zeros(int(SR * (sec + 3)))
    def put(x, t, g):
        s = int(t * SR); e = min(len(out), s + len(x))
        if e > s: out[s:e] += g * x[:e - s]
    def key(f, d):
        t = np.arange(int(SR * d)) / SR
        return (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t) * np.exp(-3 * t)) * np.exp(-1.3 * t) * np.minimum(1, t / .02)
    chords = [(45, (57, 60, 64, 67)), (41, (57, 60, 64, 65)), (48, (55, 60, 64, 67)), (43, (55, 59, 62, 67))]
    rng = np.random.default_rng(3); bar = 0
    while bar * 4 * beat < sec:
        r, ch = chords[bar % 4]; t0 = bar * 4 * beat
        for k in (0, 2.5):
            for i, n in enumerate(ch): put(key(hz(n), 2.4), t0 + k * beat + i * .012, .13)
        for k in (0, 1.5, 2, 3.5): put(key(hz(r), .7), t0 + k * beat, .34)
        for k in (0, 2):
            t = np.arange(int(SR * .22)) / SR
            put(np.sin(2 * np.pi * (48 * t + 5 * (1 - np.exp(-28 * t)))) * np.exp(-16 * t), t0 + k * beat, .55)
        for k in range(8):
            n = rng.normal(0, 1, int(SR * .04)); n = (n - smooth(n, 5)) * np.exp(-np.arange(len(n)) / SR * 110)
            put(n, t0 + k * beat / 2, .035 if k % 2 else .02)
        bar += 1
    out = out[:int(SR * sec)]; n = int(SR * 1.5); out[-n:] *= np.linspace(1, 0, n)
    return out


if __name__ == "__main__":
    d = pathlib.Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True); rng = np.random.default_rng(1)
    t = np.arange(int(SR * .55)) / SR; n = smooth(rng.normal(0, 1, len(t)), 14)
    save(d / "whoosh.wav", n * np.sin(np.pi * t / .55) ** 2, .16)
    t = np.arange(int(SR * .5)) / SR
    save(d / "thud.wav", np.sin(2 * np.pi * (52 * t + 4 * (1 - np.exp(-30 * t)))) * np.exp(-9 * t) + .15 * smooth(rng.normal(0, 1, len(t)), 8) * np.exp(-40 * t), .42)
    t = np.arange(int(SR * 1.2)) / SR
    save(d / "ding.wav", sum(a * np.sin(2 * np.pi * f * t) * np.exp(-k * t) for f, a, k in ((1318.5, 1, 4), (1975.5, .6, 5), (2637, .3, 8))), .16)
    t = np.arange(int(SR * .05)) / SR
    save(d / "tick.wav", np.sin(2 * np.pi * 1700 * t) * np.exp(-90 * t), .12)
    save(d / "bed.wav", bed(float(sys.argv[2])), .13)
