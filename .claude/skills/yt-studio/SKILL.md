---
name: yt-studio
description: Our YouTube studio. Plans, scripts, voices, animates, renders and packages videos for our channels (The American Property Report, the Medicare channel, the kids sample) with HyperFrames and our tools/ scripts. Use for any request to make, change or plan a video, Short, thumbnail, upload kit or content calendar for these channels, or when the user starts a work session ("let's start", "what's next", "make this week's video").
---

# yt-studio

Everything lives in this repo:

| Path | What |
|---|---|
| `channels/<channel>/` | Channel plan or calendar, plus `videos/<NN-slug>/` for each video |
| `channels/<channel>/videos/<NN-slug>/` | `script.json`, `build_*.py`, one HyperFrames project per output (`long/`, `short/`, `thumb-*/`), and `exports/` (thumbnails, upload kit; MP4s stay local, git ignores them) |
| `tools/` | Shared code: `common.py` (page, captions, helpers), `house.py` (animated house), `tts.py` (edge-tts), `tts_elevenlabs.py`, `render.sh`, `kids_audio.py`, `sfx.py` (effects and quiet music bed), `new_video.py`, `shim/ffprobe` |
| `.claude/skills/yt-studio/references/` | `pipeline.md` (how a video is built, step by step), `channels.md` (brand and rules per channel), `upload-kit.md` (template), `setup.md` (installing the tools on a new Mac) |

## 1. Start of every work session: remind the plan first
Before anything else:
1. Read `channels/american-property-report/CONTENT-CALENDAR.md` and `channels/medicare/CHANNEL-PLAN.md`.
2. Compare with today's date. Tell the user, in a few lines per channel: what posts this week (ET **and** IST; IST = ET + 10h30m), anything overdue, and the next item to make.
3. Ask which to start. Then follow the plan.

## 2. Make a video (summary; full detail in references/pipeline.md)
1. **Research.** Current numbers from primary sources only (NAR, Freddie Mac, FHFA, Realtor.com, CMS, Medicare.gov, SSA). Note source and date for each number; they go in the description. Do the math yourself and check it.
2. **Scaffold.** `python3 tools/new_video.py <channel> <NN-slug>` makes the folder, `script.json` and project folders.
3. **Script** (`script.json`): `{"long": [{"id","text"}...], "short": [...]}`. One scene per idea. Write numbers as words the way they should be spoken ("seven point two", "twenty twenty-seven"). First line is the hook with the most surprising number. Long ≈ 2.5–3.5 min; Shorts 25–45 s.
4. **Voice.** `python3 tools/tts.py <script.json> <key> <project>/assets/vo [voice] [rate]` (edge-tts, free; `en-US-AndrewNeural` for property). If the user has ElevenLabs set up (`~/.config/elevenlabs/api_key`), use `tools/tts_elevenlabs.py ... <voice_id>` instead. Both write `timings.json` with word times. Best option when the ElevenLabs connector is on: see "Voice through the ElevenLabs connector" in references/pipeline.md.
5. **Build.** Copy the closest existing `build_*.py` as a start, then design new visuals for this topic. Never just swap numbers in an old video. Scenes are timed from word times with `kw(scene, "word")`.
6. **Check.** `hyperframes lint` (0 errors), then `hyperframes snapshot --at t1,t2,... --no-end -o <scratch>` and look at the contact sheet. Fix overlaps, text off the edge, wrong timing. Repeat.
7. **Render.** `tools/render.sh <project> <out.mp4>` (silent render, then ffmpeg mixes the `<audio>` tags at their start times, loudness -14 LUFS).
8. **QA.** Duration and streams with `ffmpeg -i`; loudness (`volumedetect`: mean ≈ -15 dB, max ≈ -1.5 dB); Whisper spot check of a mid-video slice to confirm voice and visuals line up; look at a late frame.
9. **Package.** Thumbnails (2 for long video A/B test, 1 Short cover) as one-frame HyperFrames projects → JPG in `exports/`. Upload kit from `references/upload-kit.md`.
10. **Update the plan.** Mark the item ✅ in the channel calendar. Commit and push.

## 3. Rules that keep the channels monetizable
- Original research, a clear opinion and new visuals in every video. No templated near-duplicates.
- Human voice is best; ElevenLabs (paid plan only) is next; edge-tts is the fallback. Never clone a real person's voice.
- Sources and a "for education only" line in every description.
- Medicare: "not affiliated with the U.S. government or Medicare" disclaimer; official sources only; no plan selling or lead collection.
- Kids: mark "Made for kids"; original characters, music and art only.
- Don't make anything that copies a specific existing show, game, brand or person.
- Never upload or publish for the user; give them the files and the upload kit.

## 4. Other style engines (installed plugins)
For a different look, the user has the **lemo-opuscar** (99 film styles) and **anidoodle** (32 drawn styles, music in code) plugins. Their films are ours to monetize; don't copy their style guides into this repo (licence).
