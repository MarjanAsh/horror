# Video #5 (illustrated) — "Usne Mohabbat Ka Taweez Karwaya… Part 5 (FINAL)"

Continues `../video4-ill` (Part 4 ends on "Qabristan aa jao… akeli. Kya Sana jayegi?"). Same look, same voice.

- **Final:** `video5-taweez-part5-illustrated.mp4` (1080×1920, 30 fps, ~1:30).
- **Story (20 lines, `lines.json`):** Sana goes, but not alone: Maulvi sahab hides behind the graves.
  On an old grave a fire burns; the Baba sits beside it holding her photo: "magic never goes back, it
  takes a life". He brings the photo to the flames. Faraz walks in barefoot and offers his own life:
  "the love was mine, the force was mine". Maulvi sahab prays aloud, the fire turns blue, and the
  Baba's own taweez wrap around his neck. The wind puts the fire out; only ash is left. Faraz is
  alive; he and his mother leave the city. Sana marries and sleeps in peace. Closing line (ties back
  to Part 1): "zabardasti ki mohabbat… kisi ki jaan bhi le sakti hai". Sting: last night at 3:13 the
  phone rang again. End card: "KAHANI KHATAM… YA BAAKI?" / "COMMENT KARO".
- **Pictures:** 11 new illustrations (`t01`–`t11`, plus two closer variants `t07b`, `t08b`) and
  `s13_clock`. Faraz has no glasses, as in Part 3.
- **Voice:** one `gemini-3.8-flash-tts` take, voice Leda, same style sentence. 96% of the script
  characters matched, every caption word matched, line medians 158–199 Hz. No echo lines.
- **Rebuild:** `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render -o render-raw.mp4`,
  then mux `assets/audio/mix.wav` into it with ffmpeg (see `../video1-ill/README.md`).
- **Upload copy:** `../upload-copy.md` (PART 5).
