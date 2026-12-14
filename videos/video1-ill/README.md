# Video #1 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 1"

Same story as `../video1`, re-made in a reel-style illustrated look.

- **Final:** `video1-taweez-part1-illustrated-v2.mp4` (1080×1920, 30 fps, ~1:13).
  The older `video1-taweez-part1-illustrated.mp4` (~1:19) has the first voice.
- **Pictures:** 20 full-frame illustrations in `assets/shots/` (made with ChatGPT image generation
  through the VPS bridge; one shared style + character brief so Sana, Faraz, Baba and Ammi stay
  the same in every picture).
- **Editing:** hard cut every ~1.5–2.5 s between wide shots and close-ups of the same pictures,
  slow push inside each shot, flashes on the scares, big red pop words, 1-2-3 counter, small
  time stamp top-left, small handle bottom-right, simple Poppins captions with a red keyword.
  Everything is in the `SHOTS`, `FLASHES`, `POPS`, `STAMPS` tables at the top of `build.py`.
- **Voice (v2):** every Sana line is one neural voice (Microsoft edge-tts `ur-PK-UzmaNeural`,
  rate +8%, pitch +0), made on the VPS. There is no speed or pitch change afterwards, so the pitch
  stays the same in every line and there is no crackle. Each line is only trimmed and set to the
  same loudness (`audio/voices.py`). The ghost call is `ur-PK-AsadNeural`, slow and low, with an
  echo.
- **Caption sync:** edge-tts gives the time of every word. `audio/voices.py` writes them to
  `words.json`, and `build.py` starts each caption chunk, pop word, counter number and key cut on
  its exact spoken word.
- **Rebuild:** `python3 audio/voices.py <edge-tts folder> && python3 build.py && python3 audio/mix.py && npx hyperframes render`
