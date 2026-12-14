# Video #1 — "Usne Mohabbat Ka Taweez Karwaya… Part 1"

- **Final (v3):** `video1-usne-mohabbat-ka-taweez-part1-v3.mp4` (1080×1920, 30 fps, ~1:18)
- **v1 (slow):** `video1-usne-mohabbat-ka-taweez-part1.mp4` (~1:59), kept for comparison
- **Script:** `lines.json` (Urdu for the voice, Roman Urdu for captions; `*word*` = red highlight)
- **Voice:** Gemini TTS (narrator "Leda", ghost "Charon"), trimmed in `audio/voice/`.
  One voice per character for the whole video: every narrator (Sana) line comes from the same
  Leda take set (`audio/voice_slow/`), sped up the same amount (atempo 1.35), long pauses cut and
  each line matched to −19 LUFS. The ghost/Faraz call (line 7) is its own male voice.
- **Fonts:** Poppins only (simple, no decorative display font).
- **Editing style (v2):** hard cuts between wide shots and face/object close-ups, slow push inside each
  shot, white/red flashes, big red pop words, a 1-2-3 counter and a time stamp top-left.
  All of it is driven by the `EXTRA` table in `build.py` (shots, pops, flashes, stamp per scene).
- **Rebuild:** `python3 build.py && python3 audio/mix.py && npx hyperframes render`
- Scenes are in `compositions/` (hook, gali, baba, clock, voice, takiya, aag, cheekh, andar, cta, captions).
