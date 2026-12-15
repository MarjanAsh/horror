# Tools for the @ishqkataweez videos

- `style4.py MODEL VOICE plain OUT.wav LINE_IDS [lines.json]` — one Gemini TTS take of the given lines
  (`gemini-3.8-flash-tts`, voice `Leda`, the approved half-whisper STYLE sentence). The proxy adds the key.
- `split4.py TAKE.wav OUTDIR lines.json` — splits a take into one wav per line (whisper alignment).
- `pitch.py FILES...` — pitch / voiced % per line, to check the voice stays the same.
- `syncwin.py VIDEO.mp4 compositions/captions.html` — caption sync check on a render.
- `fetch.py` (stdin: task JSON with `assets`) and `sheet.py OUT.jpg IMGS...` — download VPS images, contact sheet.
- `image_style_header.txt` — the art style + character brief used for every illustration prompt.
