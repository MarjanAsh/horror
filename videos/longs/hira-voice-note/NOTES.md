# Long video #1 — "Uska Aakhri Voice Note" (original story, ~8 min narration)

Status: script done (`lines.json`, 76 lines: hook, 5 chapters). Narration pending.

Voice rules (learned Dec 15 2026):
- Same voice as the Shorts: gemini-3.8-flash-tts, voice Leda, the Part 2–3 STYLE sentence
  (`style4.py`), one take per chunk.
- A 20-line chunk (1,014 characters) came back 11 minutes long: the model followed the script for
  ~60 s, then made up its own story and looped. So use chunks of about 10 lines (~500 characters,
  ~1 min) and check every take with whisper + the script before keeping it (keep only if the
  aligned characters are 85%+ of the chunk and the length is close to 6–7 s per 100 characters).
- Chunks to make: 0-9, 10-19, 20-29, 30-39, 40-49, 50-59, 60-69, 70-75 (8 takes ≈ 1 day's free quota).
- Ghost lines (Mehwish's voice notes/call, soft echo): 10, 15, 42, 52, 74.

Log:
- Dec 16 2026, 11:41 PKT run: no chunk made. Yesterday's free quota (10/day) was already used up by
  Part 4 and the failed 20-line test; it resets about 1 PM PKT. Chunks done so far: none.
- Dec 16 2026, 1:07 PM PKT: quota reset; 1 request used for the Part 5 Short. The other ~9 are kept
  for the user today; whatever is still unused is banked here by the Dec 17 11:41 PKT run (before
  the 1 PM reset).
- Dec 16 2026: landscape images h01–h05 done (`images/`, brief in `image_brief.md`) for lines 0–23.
  Next image batches: Saima's house (24–30), Nasreen aunty / roof (31–55), confession and ending (56–75).
- Dec 17 2026, 11:41 PKT run (`tools/bank_long.py`): only 3 requests were left before the 1 PM reset.
  KEPT `voice/c00-09.wav` (47.2 s, 91% match) and `voice/c20-29.wav` (47.4 s, 96% match).
  Chunk 10-19 came back 41.6 s but only 84% matched (just under 85%) → rejected, redo.
  Still to make: 10-19, 30-39, 40-49, 50-59, 60-69, 70-75 (6 takes).
- Dec 17 2026: landscape image batch L2 (h06–h11: Saima's house, Nasreen's mehndi welcome, roof stairs)
  done and verified for lines 24–36. Next batch: roof scene with Nasreen (37–55), then confession and ending (56–75).
- Dec 18 2026, 11:41 PKT run: only 1 request was left before the reset. Chunk 10-19 failed again
  (81 s, 0% match: the model went off-script). Next run: split it into 10-14 and 15-19 (it holds the
  two ghost lines 10 and 15). Still to make: 10-14, 15-19, 30-39, 40-49, 50-59, 60-69, 70-75.
- Dec 18 2026: landscape batch L3 done and verified: h12–h18 (still rooftop + red bangle, the call,
  Nasreen with lantern, parapet edge, lantern out + faint Mehwish, Ahmed's torch, Nasreen pulled up)
  for lines 37–55. Next batch: confession and ending (56–75).
