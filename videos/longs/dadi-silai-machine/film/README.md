# Long video #2: "Dadi Ki Silai Machine" (landscape 1920×1080, 6:06)

Original story (`lines.json`, 76 lines): at 3:03 a.m. Dadi's old sewing machine runs by itself and a
small red frock appears on Zoya's pillow, a little bigger every night. Jannat Bua tells the family secret
(a Baba's taweez, the first baby girl who died), Zoya finds the same taweez in her own pillow, the machine
wakes the house and the saas confesses. Dadi leaves a note in baby Amna's cradle. Cliffhanger: five years
later the machine runs again, with black thread.

- Voice: the channel's series voice (Leda, default half-whispered `tools/style4.py` STYLE), banked in eight
  chunks (`../voice/`), split per line with `tools/split4.py` (`audio/voice_src/`), processed exactly like
  Parts 2–5 by `audio/voices_leda.py` (natural pauses, no pitch shifting). Ghost lines 35 and 65 (Dadi)
  get the series' soft echo.
- Pictures: 34 landscape illustrations `assets/shots/s01…s34` (1536×1024), 114 shots with a slow push.
- `build.py` writes the compositions and `schedule.json`: a title card after line 4, time stamps
  ("RAAT 3:03", "TEES SAAL PEHLE", "PAANCH SAAL BAAD"…), flashes, captions (ghost lines in pale-blue
  italics) and the end card "KAALA FROCK KIS KI NISHANI HAI?".
- `audio/mix.py`: drone and dark bed (lifted through the taweez act, softened in the peaceful part),
  the sewing machine's "khat khat" (synthesized stitches + wheel whirr), fire crackle at the chulha and the
  burning taweez, ghost swells, heartbeats, stings, soft whooshes on cuts. Set to −15 LUFS.

Run: `python3 audio/voices_leda.py && python3 build.py && python3 audio/mix.py && npx hyperframes render -o render-raw.mp4`,
then mux (crf 21, maxrate 4M; audio through `alimiter=limit=0.70` so the AAC peak stays below 0 dBFS). QA: DECODE_OK, −15.3 LUFS, peak −0.5 dBFS, caption sync median 0.048 s (92% within 0.3 s). The mp4 is gitignored (over GitHub's limit); it is sent directly.

YouTube copy: `../YOUTUBE.md`.
