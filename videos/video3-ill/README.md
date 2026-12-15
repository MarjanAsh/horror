# Video #3 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 3"

Continues `../video2-ill` (Part 2 ends on "Doosra taweez ab kis ke paas hai?"). Same look, same voice.

- **Final:** `video3-taweez-part3-illustrated.mp4` (1080×1920, 30 fps, ~1:32).
- **Story (20 lines, `lines.json`):** Maulvi sahab says: find the second taweez, or after her voice
  it will take her life too. That night they go to the baba's hideout outside the city, next to an old
  graveyard. The baba is gone: only dead ashes and Faraz's chappal, and a wall of twenty photos of
  Sana with the eyes cut out. Sana's own voice calls "Sanaaa…" from the dark. Faraz sits in the
  corner with the second taweez, the red thread now up to his neck; he opens pure white eyes and says
  in Sana's voice "Tumne mujhe jalaya tha… ab main tumhe nahi chhodungi." Maulvi sahab recites, the
  taweez falls, and this time it is not burnt but let go in flowing river water. Faraz faints, and
  in the morning asks forgiveness in front of everyone. Sana sleeps in peace for the first time in
  three weeks… but the next morning Ammi lifts the pillow: a THIRD taweez, with a BLACK thread.
  Ends on "Teesra taweez kis ne rakha? Comment karo… PART 4".
- **Pictures:** 10 new illustrations (`q01`–`q10`) plus reused Part 1 and Part 2 shots. Faraz has
  no glasses in this part (his glasses were left in his empty room in Part 2).
- **Voice:** the approved voice from Part 1 v5 and Part 2: ONE `gemini-3.8-flash-tts` take, voice
  "Leda", the same half-whispered expressive style sentence ("never drop into a pure whisper…").
  Line medians are 184–230 Hz. Lines 6 ("Sanaaa…") and 10 (the possessed line in her own voice) get a
  soft echo (`GHOST = {6, 10}` in `audio/voices_leda.py`).
- **Editing, mix, caption sync, rebuild:** same pipeline as Part 1 and 2 (see `../video1-ill/README.md`).
  `schedule.json` has an extra `stings` list (JAAN, TEESRA, KAALA) that `audio/mix.py` plays.
  Rebuild: `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render -o render-raw.mp4`,
  then mux `assets/audio/mix.wav` into it with ffmpeg.
