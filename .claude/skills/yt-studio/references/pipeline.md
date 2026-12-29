# Pipeline: how a video is built

## HyperFrames basics (v0.9.107)
- A project folder holds `index.html`, `hyperframes.json`, `meta.json`, `package.json` and `assets/`.
- Root element: `<div id="root" data-composition-id="main" data-start="0" data-duration="TOTAL" data-width data-height>`.
- Timed elements: `class="clip"` with `data-start` and `data-duration` (seconds).
- Animation: one paused GSAP timeline registered as `window.__timelines["main"]`. `tools/common.py: page()` writes all of this for you.
- Every `<audio>` needs an `id` (lint error otherwise).
- Lint warnings about "nested_structure_needs_subcomposition" are fine to ignore.

## tools/common.py
- `GAP = 0.35`: silence between scenes. Scenes start at 0.3 s.
- `load(timings.json)` → `(scenes, TOTAL)`; adds `start` to each scene and `abs`/`absend` to each word.
- `kw(scene, "token", n=1)` → absolute time of the nth word containing the token (lowercase, punctuation removed; "lock-in" → "lockin", "eighty-nine" → "eightynine").
- `captions(scenes, max_words, top_px, font_px)` → word-highlight captions; chunks break on pauses > 0.16 s.
- `page(w, h, total, body, js, css)` → full HTML with brand palette (navy #0A1F44, red #D7263D, gold #FFC857, green #3DDC97, mute #9FB3D1), Montserrat/Inter, moving grid, flag stripe.
- JS helpers inside the page: `count(sel, from, to, t, dur[, fmt])`, `pop(sel, t)`, `fade(sel, t)`, `grow(sel, t, width)`, `usd(v)`.
- CSS classes: `.h` headline, `.money` gold numbers, `.tag` red label, `.card` glass card, `.brand`, `.cap` captions.

## tools/house.py (the animated house)
`svg(prefix, w, h)` (viewBox 760×600) and GSAP line builders: `build(p, t)` (house builds itself), `freeze(p, t)`, `lock(p, t)`, `buyer(p, t)`, `crack(p, [t...])`, `sign(p, t, cut_t)` (FOR SALE sign + PRICE CUT sticker), `melt(p, t)`, `snow(n, w, h, start, end, id)`.

## Layout zones (avoid overlaps)
- **Landscape 1920×1080:** visual on one side, text on the other; captions at top ≈ 930, 52–56 px.
- **Portrait 1080×1920:** brand at 130; visual 230–850; scene text 920–1400; captions at 1440, 70 px, 3 words max.
- Big stamps: put them in a centered `.c` wrapper with `display:inline-block`, or they run off the edge.
- Inline styles: `inset:auto` must come before `left`/`top`.
- GSAP rotation on SVG parts needs `svgOrigin` or `transformOrigin`.

## Rendering
- `tools/render.sh <project> <out.mp4>` points HyperFrames at `tools/shim/ffprobe` (a Python stand-in, since our ffmpeg build has no ffprobe) through `HYPERFRAMES_FFPROBE_PATH`, renders `render-silent.html` (audio tags removed), then mixes audio: `adelay` per clip → `amix normalize=0` → `loudnorm I=-14 TP=-1.5` → `apad` + `-shortest` (keeps the end card).
- Long video ≈ 3–5 min to render, Short ≈ 1–2 min.

## QA commands
```bash
ffmpeg -i out.mp4 2>&1 | grep -E "Duration|Video:|Audio:"
ffmpeg -i out.mp4 -af volumedetect -vn -f null - 2>&1 | grep -E "mean_vol|max_vol"
ffmpeg -y -ss 30 -t 10 -i out.mp4 -vn -ac 1 -ar 16000 /tmp/x.wav   # then whisper base on it
ffmpeg -y -ss 20 -i out.mp4 -frames:v 1 frame.jpg
```

## Thumbnails
One-frame HyperFrames projects (see `channels/american-property-report/videos/02-frozen-market-2027/build_thumbs.py`). Snapshot at 0.5 s and convert the PNG to JPG with `ffmpeg -q:v 2`. Long: 1920×1080, 3–5 huge words + one number + the visual. Short cover: 1080×1920.

## Long "Why" videos (8 to 10 minutes, one place, one story)
Start from `videos/07-florida-condo/`. `tools/film.py` holds the scene engine (`Film`, `shot`, `add`, `rows`, `lines`, `count`), `tools/shorts.py` the one for Shorts. Break the film into 4 parts at scene starts that have no transition, then run `render_long.sh <ABSOLUTE out.mp4>`. Give each video its own idea (07: an elevator going down, one cost per floor), not the same layout with new numbers.
Put every number in `mathcheck.py` and assert it in the builder. When a refused or paywalled page is the only source for a fact, leave the fact out.
Voice through the ElevenLabs connector (since Dec 29, 2026; about 0.5 credit per letter, 8 minutes ≈ 3,700 credits): `creative_generate_speech`, model `eleven_v4`. **Property channel voice: the owner's own clone, "My News Voice"** (find its id with `voices_list_mine`); start every take with `[strong General American accent] [warm, confident storyteller]` and repeat the accent tag every 2 to 3 scenes; speed 1.0. Never commit its audio (public repo): add the video's `assets/vo/*.mp3` to .gitignore. Ryan `GQQpeRnV5mCWTgxKhGo5` is the backup; `generations_count` 1.
1. Send the script text in script order, blank line between scenes, at most about 2,000 letters a take. Download each take.
2. Short takes come back with word times (drop the words of the [tags]). Long ones don't: `tools/voice_times.py <mp3> <text.txt> <out.words.json>`.
3. `tools/voice_cut.py <script.json> <key> <vo folder> <speed> <takes.json>` cuts them into scenes and writes `timings.json` (speed 1.05 long, 1.08 Short). Then build as usual.
When a word appears more than once in a scene, pass its number to `k()` ("not", 2), or the text shows too early.

Pictures: 190 ElevenLabs credits each, 433 when recomposing an existing picture. Check `account_get_usage` first.

## Kids videos
`tools/kids_audio.py <out_dir> <seconds>` makes an original music-box loop plus pop/sparkle/boing effects. Voice: edge-tts `en-US-AnaNeural`, rate -8%, GAP 0.7. See `channels/kids-sample/lets-count-balloons/build.py`.

## Pitfalls we hit
- edge-tts word events have no punctuation, so captions break on pauses.
- `-shortest` without `apad` cut off the end card.
- Python SSL errors on this Mac: link certifi's bundle to the python.org `etc/openssl/cert.pem` (see setup.md).
- Don't promise a posting schedule in the outro ("weekly") unless the user commits to it.
