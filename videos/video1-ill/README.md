# Video #1 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 1"

Same story as `../video1`, re-made in a reel-style illustrated look.

- **Final:** `video1-taweez-part1-illustrated-v5.mp4` (1080×1920, 30 fps, 1:16): the same Leda voice,
  half-whispered and with expression (questions rise, reveals drop, fear trembles), styled after the
  two reference reels. Older tries: `-v4` (flat full whisper), `-v3` (mixed Leda takes), `-v2` (edge-tts),
  `illustrated.mp4` (first voice).
- **Pictures:** 20 full-frame illustrations in `assets/shots/` (made with ChatGPT image generation
  through the VPS bridge; one shared style + character brief so Sana, Faraz, Baba and Ammi stay
  the same in every picture).
- **Editing:** hard cut every ~1.5–2.5 s between wide shots and close-ups of the same pictures,
  slow push inside each shot, flashes on the scares, big red pop words, 1-2-3 counter, small
  time stamp top-left, small handle bottom-right, simple Poppins captions with a red keyword.
  Everything is in the `SHOTS`, `FLASHES`, `POPS`, `STAMPS` tables at the top of `build.py`.
- **Voice (v5):** the whole narration is ONE Gemini TTS take (`gemini-3.8-flash-tts`, voice "Leda"),
  so the voice and base pitch cannot change between lines (every line's median is 198–231 Hz).
  The style prompt asks for a young Pakistani woman telling her own horror story close to the mic in a
  hushed, breathy, half-whispered voice that still carries intonation: questions rise, reveals drop
  low and slow after a tiny pause, scared moments tremble, creepy moments slow down. It sits close to
  the reference reels (voiced ~63% vs 64%, pitch range ~181–256 Hz vs 143–258 Hz). A full whisper (v4)
  has no pitch, so it could not carry expression. Lines are in `../video1/audio/voice_expr/` (raw take in
  `raw/`). The ghost call is the "Charon" whisper from v4 with a soft echo. No speed or pitch processing:
  `audio/voices_leda.py` (SRC = voice_expr) only trims each line and sets one loudness.
  Do not put per-line notes that quote the script into the TTS prompt: the 3.8 model then reads the
  notes aloud. A single style sentence before the transcript works.
- **Mix:** `audio/mix.py` sets the mix to about −16 LUFS with a peak limiter. The final mp4 has
  `assets/audio/mix.wav` muxed in directly after rendering (the renderer lowered the level ~1.7 dB):
  `ffmpeg -i render.mp4 -i assets/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k out.mp4`.
- **Caption sync:** `audio/voices_leda.py` transcribes each finished line with faster-whisper and
  lines the recognised words up with the script, writing `words.json`; `build.py` starts each
  caption chunk, pop word, counter number and key cut on its spoken word.
- **Rebuild:** `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render`
