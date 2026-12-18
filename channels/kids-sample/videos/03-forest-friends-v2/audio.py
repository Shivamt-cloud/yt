"""Original backing track for "Forest Friends": marimba tune, bass, soft chords and shaker
in G major, plus a bird chirp. Everything is synthesized here.

make_music(out_dir, bpm, bars) writes music.wav (exactly `bars` bars long, plus a fade)
and chirp.wav. Lines of the song start on bar downbeats, so the voice sits on the beat.
"""
import pathlib, wave
import numpy as np

SR = 44100
hz = lambda n: 440 * 2 ** ((n - 69) / 12)


def save(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def tone(freq, dur, decay=4.0, harm=(1, .35, .12)):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-decay * t) * np.minimum(1, t / .004)
    return env * sum(a * np.sin(2 * np.pi * freq * (i + 1) * t) for i, a in enumerate(harm)) / sum(harm)


def marimba(freq, dur=1.0):
    return tone(freq, dur, decay=5.5, harm=(1, 0, 0, .28))


# 8-bar tune (MIDI note, beats); chords follow G - C - D - G
TUNE = [(67, 1), (71, 1), (74, 1), (71, 1),
        (72, 1), (76, 1), (74, 2),
        (74, 1), (72, 1), (71, 1), (69, 1),
        (71, 1), (69, 1), (67, 2),
        (74, 1), (74, 1), (76, 1), (74, 1),
        (72, 1), (72, 1), (76, 2),
        (74, 1), (72, 1), (69, 1), (71, 1),
        (67, 3), (None, 1)]
ROOTS = [43, 48, 50, 43]                      # G2, C3, D3, G2
TRIADS = {43: (55, 59, 62), 48: (55, 60, 64), 50: (54, 57, 62)}


def make_music(out_dir, bpm, bars, soft_bars=(), rest_bars=()):
    """soft_bars: tune quieter (under the facts); rest_bars: no tune (under the real animal sounds)."""
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    beat = 60 / bpm
    total = bars * 4 * beat
    mus = np.zeros(int(SR * (total + 4)))

    def put(x, t, gain):
        s = int(t * SR); e = min(len(mus), s + len(x))
        mus[s:e] += gain * x[:e - s]

    tune_beats = sum(b for _, b in TUNE)       # 32 beats = 8 bars
    last_bar = bars - 1
    for bar in range(bars):
        t0 = bar * 4 * beat
        root = ROOTS[bar % 4] if bar < last_bar else 43
        # bass: root on 1, fifth on 3
        put(tone(hz(root), 1.0, decay=3, harm=(1, .25)), t0, .45)
        put(tone(hz(root + 7), 1.0, decay=3, harm=(1, .25)), t0 + 2 * beat, .35)
        # soft chord on 1 and 3
        for k in (0, 2):
            for n in TRIADS[root]:
                put(tone(hz(n), 1.3, decay=2.2, harm=(1, .1)), t0 + k * beat, .09)
        # hand claps on 2 and 4 while we sing
        if bar not in soft_bars and bar not in rest_bars and 0 < bar < last_bar:
            for k in (1, 3):
                nz = np.random.default_rng(900 + bar * 4 + k).normal(0, 1, int(SR * .09))
                nz = np.convolve(nz, np.ones(6) / 6, "same") * np.exp(-np.arange(len(nz)) / SR * 45)
                put(nz, t0 + k * beat, .22)
        # shaker on the off-beats
        for k in range(4):
            nz = np.random.default_rng(bar * 4 + k).normal(0, 1, int(SR * .06))
            put(nz * np.exp(-np.arange(len(nz)) / SR * 70), t0 + (k + .5) * beat, .05)
    # tune repeats over the bars (rest on the final bar: one long G chord)
    pos = 0.0
    while pos < last_bar * 4 * beat - .01:
        for n, b in TUNE:
            if pos >= last_bar * 4 * beat - .01:
                break
            bar = int(pos / (4 * beat) + 1e-6)
            g = 0 if bar in rest_bars else .45 if bar in soft_bars else 1
            if n is not None and g:
                put(marimba(hz(n)), pos, .5 * g)
                put(marimba(hz(n + 12)), pos, .12 * g)   # sparkle an octave up
            pos += b * beat
    for n in (67, 71, 74, 79):
        put(marimba(hz(n), 2.5), last_bar * 4 * beat, .35)

    mus = mus[:int(SR * (total + 1.5))]
    fade = int(SR * 2.0)
    mus[-fade:] *= np.linspace(1, 0, fade)
    save(out / "music.wav", mus / np.abs(mus).max() * .22)

    # bird chirp: three quick rising whistles
    t = np.arange(int(SR * .12)) / SR
    one = np.sin(2 * np.pi * np.cumsum(2600 + 2200 * t / .12) / SR) * np.sin(np.pi * t / .12)
    ch = np.zeros(int(SR * .6))
    for i in range(3):
        s = int(i * .17 * SR); ch[s:s + len(one)] += one
    save(out / "chirp.wav", ch * .25)
    return total
