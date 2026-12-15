# Video #4 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 4"

Continues `../video3-ill` (Part 3 ends on "Teesra taweez kis ne rakha?"). Same look, same voice.

- **Final:** `video4-taweez-part4-illustrated.mp4` (1080×1920, 30 fps, ~1:06).
- **Story (19 lines, `lines.json`):** Maulvi sahab goes quiet at the black thread: it is a *wapsi*
  (return) taweez, and all the magic turns back on the one whose name is inside. Sana opens it: the
  only name is hers. Nobody else was in the house… except Faraz's mother, who came "to give dua" the
  day before. At Faraz's house the door is open and his mother sits on the floor crying: "Haan, maine
  rakha tha. Mera ek hi beta hai." The baba told her the magic will take one life: Faraz, or Sana.
  Asked where the baba is now, she points with a shaking hand to the graveyard. That night at 3:13
  the phone rings with no number on the screen, and a heavy voice says "Qabristan aa jao… akeli."
  Ends on "Kya Sana jayegi? Comment karo… FINAL PART".
- **Pictures:** 8 new illustrations (`r01`–`r08`) plus reused Part 1–3 shots.
- **Voice:** the approved Leda voice, one `gemini-3.8-flash-tts` take with the same style sentence.
  Line medians 169–217 Hz. Line 17 (the voice on the phone) is pitched down and echoed
  (`GHOST = {17}`, rubberband pitch 0.78 in `audio/voices_leda.py`).
- **End card:** "KYA SANA JAYEGI?" with the button "COMMENT • PART 5".
- **Rebuild:** `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render -o render-raw.mp4`,
  then mux `assets/audio/mix.wav` into it with ffmpeg (see `../video1-ill/README.md`).
- **Upload copy:** `../upload-copy.md` (PART 4).
