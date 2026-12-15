# Video #2 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 2"

Continues `../video1-ill` (Part 1 ends on "Sanaaa…" at 3:13 AM). Same look, same voice.

- **Final:** `video2-taweez-part2-illustrated.mp4` (1080×1920, 30 fps, ~1:11).
- **Story (18 lines, `lines.json`):** the voice comes from her own almirah; inside is her missing
  dupatta wrapped in the red thread. Maulvi sahab says two taweez were made: one was in her pillow
  (burnt in Part 1), the second one Faraz kept. When the first one burnt, what was locked inside it
  got free and now stays with her. Ammi goes to Faraz's house for the second taweez; Faraz's mother
  opens the door crying: Faraz has not come home since last night. At 3:13 AM someone calls
  "Sanaaa…" again, but this time it is not Faraz's voice: it is her own. Ends on
  "Doosra taweez ab kis ke paas hai? Comment karo… PART 3".
- **Pictures:** 9 new illustrations (`p01`–`p09`: almirah, hand on the door, dupatta with red
  thread, Maulvi sahab, the two taweez, Faraz's mother at the door, Faraz's empty room, the mirror,
  Sana covering her mouth) plus 11 reused Part 1 shots. Same style and character brief as Part 1,
  with Maulvi sahab and Faraz's mother added.
- **Voice:** the approved Part 1 v5 voice: ONE `gemini-3.8-flash-tts` take, voice "Leda", the same
  half-whispered expressive style sentence plus "never drop into a pure whisper: keep the same
  half-whispered voice on every line" (an earlier take without it fell into a flat whisper on the
  last lines). Every line's median pitch is 186–233 Hz. The "Sanaaa…" call (line 14) is the same
  voice with a soft echo, because in this part it is her own voice. Lines: `audio/voice_src/`
  (raw take in `raw/`).
- **Editing, mix, caption sync, rebuild:** same pipeline as Part 1 (see `../video1-ill/README.md`).
  Red keyword in captions now has a thicker black outline so it stays readable on red/skin areas.
  Rebuild: `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render -o render-raw.mp4`,
  then mux `assets/audio/mix.wav` into it with ffmpeg.
