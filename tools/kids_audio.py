"""Original background melody (music box + soft bass) and sound effects, synthesized.
Usage: python3 kids_audio.py <out_dir> <music_seconds>"""
import sys, pathlib, wave
import numpy as np

out, secs = pathlib.Path(sys.argv[1]), float(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
SR = 44100


def save(name, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(out / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def tone(freq, dur, decay=4.0, harm=(1, .35, .12)):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-decay * t) * np.minimum(1, t / .005)
    return env * sum(a * np.sin(2 * np.pi * freq * (i + 1) * t) for i, a in enumerate(harm)) / sum(harm)


hz = lambda n: 440 * 2 ** ((n - 69) / 12)  # MIDI -> Hz
BPM = 112
beat = 60 / BPM
# Cheerful C-major pentatonic tune, 8 bars of 4 beats (MIDI note, beats); None = rest
tune = [(72, 1), (76, 1), (79, 1), (76, 1), (74, 1), (76, .5), (74, .5), (72, 2),
        (72, 1), (74, 1), (76, 1), (79, 1), (81, 2), (79, 2),
        (79, 1), (81, 1), (79, 1), (76, 1), (74, 1), (76, 1), (72, 2),
        (74, 1), (76, .5), (74, .5), (72, 1), (67, 1), (72, 4)]
bass = [48, 48, 43, 43, 45, 45, 43, 48]  # one note per bar (C, G, A minor, ...)

loop_len = sum(b for _, b in tune) * beat
loop = np.zeros(int(SR * (loop_len + 2)))
pos = 0.0
for n, b in tune:
    s = int(pos * SR); x = tone(hz(n), 1.6, decay=3.2)
    loop[s:s + len(x)] += .55 * x[:len(loop) - s]
    pos += b * beat
for bar, n in enumerate(bass):
    for k in (0, 2):  # soft bass on beats 1 and 3
        s = int((bar * 4 + k) * beat * SR); x = tone(hz(n), 1.2, decay=2.5, harm=(1, .2))
        loop[s:s + len(x)] += .35 * x[:len(loop) - s]

n_total = int(SR * secs)
music = np.zeros(n_total + SR * 3)
step = int(loop_len * SR)
for s in range(0, n_total, step):
    seg = loop[:min(len(loop), len(music) - s)]
    music[s:s + len(seg)] += seg
music = music[:n_total]
fade = int(SR * 2.5)
music[-fade:] *= np.linspace(1, 0, fade)
music[:int(SR * .5)] *= np.linspace(0, 1, int(SR * .5))
save("music.wav", music / np.abs(music).max() * .16)   # quiet bed under the voice

# Pop: quick downward sine chirp + tiny noise burst
t = np.arange(int(SR * .18)) / SR
chirp = np.sin(2 * np.pi * (900 * t - 1800 * t ** 2)) * np.exp(-22 * t)
noise = np.random.default_rng(7).normal(0, 1, len(t)) * np.exp(-60 * t) * .3
save("pop.wav", (chirp + noise) * .5)

# Sparkle for the ending: rising arpeggio of bell tones
sp = np.zeros(int(SR * 1.6))
for i, n in enumerate([84, 88, 91, 96]):
    s = int(i * .11 * SR); x = tone(hz(n), 1.2, decay=4.5)
    sp[s:s + len(x)] += x[:len(sp) - s] * .4
save("sparkle.wav", sp)

# Boing for balloons arriving: pitch rising wobble
t = np.arange(int(SR * .35)) / SR
f = 300 + 500 * t / .35
save("boing.wav", np.sin(2 * np.pi * np.cumsum(f) / SR + 4 * np.sin(2 * np.pi * 18 * t)) * np.exp(-6 * t) * .35)
print("ok", round(loop_len, 2), "s loop")
