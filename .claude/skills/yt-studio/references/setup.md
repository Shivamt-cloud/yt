# Setting up a Mac for this repo

Works without Homebrew. Needs Python 3.13 from python.org and Node.js 22+.

```bash
# Python tools: voice, transcription, ffmpeg binary, downloads, numbers
python3 -m pip install edge-tts openai-whisper imageio-ffmpeg yt-dlp numpy requests certifi

# ffmpeg on PATH (from the imageio-ffmpeg wheel)
mkdir -p ~/.local/bin
ln -sf "$(python3 -c 'import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())')" ~/.local/bin/ffmpeg

# HyperFrames (npm's global folder isn't writable, so install under ~/.local)
npm install -g --prefix ~/.local hyperframes@0.9.107

# Make sure ~/.local/bin is on PATH (add to ~/.zshrc)
export PATH="$HOME/.local/bin:$PATH"

# If Python downloads fail with SSL certificate errors (python.org Python):
ln -sf "$(python3 -c 'import certifi;print(certifi.where())')" \
  /Library/Frameworks/Python.framework/Versions/3.13/etc/openssl/cert.pem
```

There is no `ffprobe` in this ffmpeg build. `tools/render.sh` puts `tools/shim/ffprobe` (a small Python stand-in) on PATH while rendering, so nothing else is needed.

## Optional
- **ElevenLabs voice:** paid plan (Starter or higher; free plan is non-commercial). Save the key yourself, never in chat or in this repo:
  ```bash
  mkdir -p ~/.config/elevenlabs && read -s "k?Paste ElevenLabs API key: " && echo "$k" > ~/.config/elevenlabs/api_key && chmod 600 ~/.config/elevenlabs/api_key
  ```
  Then `python3 tools/tts_elevenlabs.py --list-voices`.
- **Style plugins** (in Claude Code): `lemo-opuscar@lemolab` and `anidoodle@alexgreensh-anidoodle`.

## Check
```bash
ffmpeg -version | head -1; hyperframes --version; python3 -c "import edge_tts, whisper; print('ok')"
```
