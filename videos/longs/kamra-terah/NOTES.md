# Long video #3: "Kamra Number Terah" (original story, about 8–9 min of narration)

Status: script done (`lines.json`, 108 lines, 5,297 Urdu characters). Original story for YouTube
(no "real story" claim). At over 8 min it is long enough for mid-roll ads.

Story: Areeba from Multan moves into room 13 of an old Lahore girls' hostel. Her roommate Sidra studies
with her every night but never eats, is never seen by day, and the room smells of smoke. The warden
Bilqees says room 13 has had one bed for ten years. Ten years ago a fire broke out while the gate was
locked and Bilqees, then the assistant warden, had the key; Sidra died waking the others. On the night
before exams the gate is locked again and a real fire starts. Sidra leads the girls out through an old
back door. Bilqees confesses. Sidra leaves a note ("ab main so sakti hoon") and her tasbeeh.
Cliffhanger: years later the new girl in room 13 says her roommate's name is Areeba ("Lekin main
to... zinda hoon. Hoon na?").

Sections: hook (0-2), arrival (3-13), the odd roommate (14-26), the register (27-36), the old fire
(37-61), the truth (62-66), the second fire (67-84), confession and peace (85-95), cliffhanger (96-107).

Voice: same as every video (Leda, default `tools/style4.py` STYLE), banked with `tools/bank_long.py`
in about 10-line chunks. Process like Parts 2–5 (no pitch shifting, natural pauses). Ghost lines
(Sidra's whisper, soft echo): 48, 66, 76, 93.
Images: brief in `image_brief.md`.

Log:
- Dec 23 2026: script written. Banked c00-09 (47.0 s, 93%, 172 Hz). The TTS quota ran out after that;
  still to make: 10-19 … 100-107.
- Image batch K1 done and verified: k01–k09 (two beds hook, hostel gate, warden's keys, room 13 door, the
  window bed, Sidra smiles, studying together, empty plate in the mess, power cut) for lines 0–26.
  Next batches: register + old fire (27–61), truth + second fire (62–84), confession + cliffhanger (85–107).
- Dec 24 2026: banked c10-19 (49.7 s, 95%, 171 Hz), c30-39 (45.6 s, 91%, 210 Hz), c40-49 (53.1 s, 94%, 215 Hz),
  c50-59 (55.3 s, 91%, 183 Hz), c70-79 (41.8 s, 94%, 212 Hz), c80-89 (48.8 s, 95%, 185 Hz). c10-19 and
  c40-49 were marked REJECT only for pace (11.1 s/100 chars, limit 11.0); both match the script, so they
  were kept by hand. c20-29 and c60-69 went off-script (0%), so redo them; 90-99 and 100-107 are not made
  yet. If spare quota allows, re-voice c30, c40 and c70 (210–215 Hz, at the top of the series range).
  Image batch K2 (k10–k18) failed on codex ("model not supported with a ChatGPT account", a Codex
  setting on the VPS); resubmit with a new key once codex works.
- Dec 25 2026: banked c20-29 (47.3 s, 89%, 204 Hz), c60-69 (40.5 s, 96%, 218 Hz), c90-99 (42.4 s, 92%, 210 Hz).
  c100-107 failed twice (68%, then 0%) before the quota ran out: it is the ONLY chunk still missing.
  Pitch check: c60-69 (218 Hz) is a little above the series range (180–217 Hz). Re-voice it and c30/c40/c70
  (210–215 Hz) if spare quota allows; the film is otherwise buildable once c100-107 is in.
  Codex images: K2 retried, failed again with the same model error; still blocked.
- Dec 25 2026 (later): c100-107 banked (32.5 s, 90%). NARRATION COMPLETE (all 11 chunks).
- Dec 28 2026: re-voiced high chunks, kept only the lower takes: c60-69 218->200 Hz, c40-49 215->204, c70-79 212->189. c100-107 (215), c30-39 (210) and c90-99 (210) keep their old takes (new takes rejected); the old high takes are backed up in voice_hi/. Codex create mode is still failing (model error).
