# Video #1 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 1"

Same story and voice as `../video1`, re-made in a reel-style illustrated look.

- **Final:** `video1-taweez-part1-illustrated.mp4` (1080×1920, 30 fps, ~1:19)
- **Pictures:** 20 full-frame illustrations in `assets/shots/` (made with ChatGPT image generation
  through the VPS bridge; one shared style + character brief so Sana, Faraz, Baba and Ammi stay
  the same in every picture).
- **Editing:** hard cut every ~1.5–2.5 s between wide shots and close-ups of the same pictures,
  slow push inside each shot, flashes on the scares, big red pop words, 1-2-3 counter, small
  time stamp top-left, small handle bottom-right, simple Poppins captions with a red keyword.
  Everything is in the `SHOTS`, `FLASHES`, `POPS`, `STAMPS` tables at the top of `build.py`.
- **Voice:** one narrator voice (Gemini "Leda") for every Sana line, same speed and level;
  the ghost call is its own voice. Lines in `audio/voice/`, durations in `timing.json`.
- **Rebuild:** `python3 build.py && python3 audio/mix.py && npx hyperframes render`
