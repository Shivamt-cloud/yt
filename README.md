# yt: our YouTube studio

Code-made explainer videos for our U.S. channels, built with Claude Code, [HyperFrames](https://hyperframes.heygen.com) and a few Python tools.

| Channel | Status |
|---|---|
| **The American Property Report** ([@americanpropertyreport](https://youtube.com/@americanpropertyreport)) | 2 long videos + 3 Shorts made; 30-day calendar in `channels/american-property-report/CONTENT-CALENDAR.md` |
| **Medicare channel** (name TBD) | Plan and 30-day calendar in `channels/medicare/CHANNEL-PLAN.md` |
| **Kids sample** | "Let's Count Balloons!" Short in `channels/kids-sample/` |

## How to work with Claude
Open this folder in Claude Code and say what you want ("let's start", "make this week's property video"). The **yt-studio** skill in `.claude/skills/yt-studio/` gives Claude the whole process: it reminds you of the calendar first, then researches, writes, voices, animates, renders, checks and packages each video.

## Layout
```
.claude/skills/yt-studio/   the skill (SKILL.md + references: pipeline, channels, upload kit, setup)
tools/                      shared code: page + captions, animated house, voices, render, kids audio, new_video.py
channels/<channel>/         plan/calendar + videos/<NN-slug>/ (script.json, build_*.py, HyperFrames projects, exports/)
```

## Quick commands
```bash
python3 tools/new_video.py american-property-report 03-wait-for-rates          # scaffold
python3 tools/tts.py channels/.../script.json long channels/.../long/assets/vo  # voice
python3 channels/.../build_long.py                                              # write index.html
(cd channels/.../long && hyperframes lint)                                      # check
tools/render.sh channels/.../long channels/.../exports/video.mp4                # render
```
New Mac? See `.claude/skills/yt-studio/references/setup.md`.

Rendered MP4s are not stored in git (see `.gitignore`); thumbnails, scripts, voice tracks and upload kits are.
