# Video #1 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 1"

Same story as `../video1`, re-made in a reel-style illustrated look.

- **Final:** `video1-taweez-part1-illustrated-v4.mp4` (1080×1920, 30 fps, 1:10), a new full whisper
  voice-over. `-v3` (mixed Leda takes), `-v2` (edge-tts voice) and the first `illustrated.mp4` are older tries.
- **Pictures:** 20 full-frame illustrations in `assets/shots/` (made with ChatGPT image generation
  through the VPS bridge; one shared style + character brief so Sana, Faraz, Baba and Ammi stay
  the same in every picture).
- **Editing:** hard cut every ~1.5–2.5 s between wide shots and close-ups of the same pictures,
  slow push inside each shot, flashes on the scares, big red pop words, 1-2-3 counter, small
  time stamp top-left, small handle bottom-right, simple Poppins captions with a red keyword.
  Everything is in the `SHOTS`, `FLASHES`, `POPS`, `STAMPS` tables at the top of `build.py`.
- **Voice (v4):** the whole narration is ONE Gemini TTS take (`gemini-2.5-flash-preview-tts`, voice
  "Leda", style: a scared young Pakistani woman whispering her own story, soft and breathy, steady
  pace, same pitch throughout), so the voice cannot change between lines. It was cut into lines at
  the quietest point between them (`../video1/audio/voice_whisper/`, raw take in `raw/`). The ghost
  call is a new "Charon" whisper take with a soft echo. No speed or pitch change: `audio/voices_leda.py`
  only trims each line and sets one loudness (TEMPO 1.0, PITCH empty, pauses kept).
- **Mix:** `audio/mix.py` sets the mix to about −16 LUFS with a peak limiter. The final mp4 has
  `assets/audio/mix.wav` muxed in directly after rendering (the renderer lowered the level ~1.7 dB):
  `ffmpeg -i render.mp4 -i assets/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k out.mp4`.
- **Caption sync:** `audio/voices_leda.py` transcribes each finished line with faster-whisper and
  lines the recognised words up with the script, writing `words.json`; `build.py` starts each
  caption chunk, pop word, counter number and key cut on its spoken word.
- **Rebuild:** `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render`
