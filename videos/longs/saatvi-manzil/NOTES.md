# Long video #5: "Saatvi Manzil" (original story, about 7–8 min of narration)

Status: script done (`lines.json`, 95 lines). Narration complete (voice/, 10 chunks). Original story for YouTube (no "real story" claim).
Themes match the channel: a child ghost, a buried truth, a poor woman's courage, justice, a cliffhanger.

Story: Nargis, a widow with two children, takes a night cleaning job at "Noor Heights", a new six-floor
plaza in Gulberg. The old watchman Raheem Baba warns her never to take the lift alone, and a woman in an old
chaadar waits at the gate every night. At 3 AM the lift goes up on its own to a floor "7" that has no button,
and comes back with a child's muddy footprints and a small blue plastic chappal. The woman at the gate,
Zubaida, knows the chappal: it belongs to her son Basheer (12), a labourer on the building who vanished three
years ago ("bhaag gaya hoga"). Nargis rides the lift to the 7th floor: a half-built, demolished storey of bare
rebar and wind. Basheer tells her he fell from there; Seth sahab saw it, tore down the illegal 7th floor so the
plan would pass, and buried him under the basement floor. Raheem Baba admits what he saw that night (no
ambulance, only the Seth's car and a cement mixer all night). Nargis finds the newer patch of floor and
"Basheer" scratched on the basement wall; a reporter finds old plans and photos with seven floors. The police
dig up the floor and the second blue chappal. The Seth is jailed, Basheer is buried in his village, and
Zubaida no longer has to stand at the gate. Cliffhanger: a year later the plaza reopens under a new name and
Raheem Baba calls: the lift went up on its own again, to 8, and the new plan has only seven floors.

Sections: hook (0-2), the job and the warning (3-14), the lift and the chappal (15-30), Zubaida (31-42),
the seventh floor (43-60), the proof (61-75), justice and peace (76-85), cliffhanger (86-94).

Voice: same as every video (Leda, default `tools/style4.py` STYLE), banked with `tools/bank_long.py`
in about 10-line chunks; process like Parts 2–5. Ghost lines (Basheer, soft echo): 51, 54, 55, 56, 57, 58, 83.
Images: brief in `image_brief.md`.

Log:
- Jan 1 2027: script written (95 lines, 4,791 Urdu characters). Narration could not start: the TTS quota was already used up (HTTP 429 on the first chunk); it resets at 08:00 UTC. Images: codex create still blocked (not retried today).
- Jan 1 2027 (after the 08:00 UTC reset): 8 requests used, 2 kept spare for a Short. Banked c10-19 (49.4 s, 93%, 199 Hz), c20-29 (47.9 s, 96%, 195 Hz), c40-49 (49.6 s, 96%, 216 Hz: above the series range, re-voice), c50-59 (40.5 s, 93%, 201 Hz), c60-69 (55.8 s, 93%, 187 Hz), c70-79 (57.2 s, 94%, 198 Hz). Rejected: c00-09 (84%) and c30-39 (84%, too slow). Still to make: 0-9, 30-39, 80-89, 90-94, and re-voice 40-49 (5 requests).
- Jan 2 2027 (last 2 requests of the Jan 1 window): banked c90-94 (15.9 s, 85%, 205 Hz) and c80-89 (the take read the chunk cleanly, then improvised and repeated it; cropped to the clean first 48.95 s, 96%, 178 Hz). Still to make: 0-9, 30-39, and re-voice 40-49 (3 requests).
- Jan 2 2027 (after the 08:00 UTC reset, 3 requests): banked c00-09 (52.8 s, 97%, 191 Hz), c30-39 (50.2 s, 95%, 206 Hz), and re-voiced c40-49 (42.3 s, 97%, 192 Hz; the old 216 Hz take is in voice_hi/). NARRATION COMPLETE: all 10 chunks, about 7.7 min. Images still pending.
