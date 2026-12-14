# Video #1 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 1"

Same story as `../video1`, re-made in a reel-style illustrated look.

- **Final:** `video1-taweez-part1-illustrated-v3.mp4` (1080×1920, 30 fps, 1:17), the original
  Gemini "Leda" whisper voice. `-v2.mp4` (edge-tts voice) and the first `illustrated.mp4` are older tries.
- **Pictures:** 20 full-frame illustrations in `assets/shots/` (made with ChatGPT image generation
  through the VPS bridge; one shared style + character brief so Sana, Faraz, Baba and Ammi stay
  the same in every picture).
- **Editing:** hard cut every ~1.5–2.5 s between wide shots and close-ups of the same pictures,
  slow push inside each shot, flashes on the scares, big red pop words, 1-2-3 counter, small
  time stamp top-left, small handle bottom-right, simple Poppins captions with a red keyword.
  Everything is in the `SHOTS`, `FLASHES`, `POPS`, `STAMPS` tables at the top of `build.py`.
- **Voice (v3):** the original Gemini "Leda" whisper takes from `../video1/audio/voice_slow`
  (ghost call: "Charon"), rebuilt by `audio/voices_leda.py`: long pauses shortened with
  crossfades, one Rubber Band speed-up (×1.35) for every line instead of atempo, and lines 11, 12
  and 14, which came out higher than the rest, brought down to the same pitch (~182 Hz).
  Lines 1 and 8 are still the original takes with a deep, raspy voice (~85 Hz): shifting them up
  an octave made the words unclear, so they need a new Gemini take.
- **Caption sync:** `audio/voices_leda.py` transcribes each finished line with faster-whisper and
  lines the recognised words up with the script, writing `words.json`; `build.py` starts each
  caption chunk, pop word, counter number and key cut on its spoken word.
- **Rebuild:** `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render`
