# Long video #1: "Uska Aakhri Voice Note" (landscape 1920×1080, 5:57)

Original story: Hira, seven days before her wedding to Ahmed, gets voice notes at 2:22 a.m. from the
number of Mehwish, Ahmed's first fiancée who "slipped" off his family's roof a year ago. The roof, the
red bangle and Nasreen aunty's confession; the ghost saves Hira and the truth comes out. Cliffhanger:
a new voice note ("ab meri ek dost ko tumhari zaroorat hai").

- Voice: the channel's series voice (Leda, default half-whispered `tools/style4.py` STYLE), banked in
  nine chunks (`../voice/`), split per line (`audio/voice_src/`), processed exactly like Parts 2–5
  (`audio/voices_leda.py`: natural pauses, no pitch shifting). Chunks c20-29 and c50-59 were re-voiced
  because they came out too high. Ghost lines 10, 15, 42, 52 and 74 get the series' soft echo.
  (`audio/voice_prefix/` holds an abandoned pitch-shift experiment; not used.)
- Pictures: 26 landscape illustrations `assets/shots/h01…h26` (1536×1024), 104 shots with a slow push.
- `build.py` writes the compositions and `schedule.json`. It includes a title card after the hook,
  voice-note cards on the ghost messages, time stamps, flashes, captions (ghost lines in pale-blue
  italics) and a subscribe end card.
- `audio/mix.py`: drone and dark bed (lifted on the rooftop act), phone buzzes at 2:22, ghost swells,
  heartbeats, stings, wind when the lantern goes out, soft whooshes on cuts. The mix is set to −15 LUFS.

Run: `python3 build.py && python3 audio/mix.py && npx hyperframes render -o render-raw.mp4`, then mux
(see the repo notes).

## YouTube copy

**Title:** Uska Aakhri Voice Note… Raat 2:22 Par 😱 | Horror Story in Urdu | Shaadi Se 7 Din Pehle

**Description:**
Shaadi se saat din pehle… raat theek 2:22 par Hira ke phone par ek voice note aaya. 📱
"Us ghar mein shaadi mat karna."
Awaaz us ladki ki thi jo ek saal pehle mar chuki thi… Ahmed ki pehli mangetar, Mehwish.
Chhat par kya hua tha? Laal choori kis ki thi? Aur woh aakhri voice note… kis ke liye tha? 👻

Poori kahani aakhir tak dekhiye… aur comment mein batayein: kya Hira dobara jayegi?

🔔 Aisi aur horror kahaniyon ke liye channel subscribe karein aur bell icon dabayein.

⚠️ Yeh kahani fictional hai. Is ka kisi asal shakhs ya waqiye se koi taluq nahi.

#horrorstory #urduhorror #horrorstoryinurdu #voicenote #pakistanihorror #hindihorrorstories

**Tags:** horror story in urdu, urdu horror story, hindi horror story, horror story, voice note horror,
raat 2:22, shaadi horror story, sasural horror story, chhat ka raaz, laal choori, pakistani horror story,
bhootiya kahani, darawni kahani, animated horror story, ishq ka taweez, ishqkataweez

**Pinned comment:** Agar aap Hira ki jagah hotin… kya aap 2:22 wala voice note play kartin? 😨👇
"HAAN" ya "NAHI" likho! Aur batao: kya Hira ko us ki dost ki madad karni chahiye? Part 2 chahiye to like karo ❤️

**Settings:** Not made for kids · Category: Film & Animation · Language: Urdu · add the video to the
playlist "Horror Kahaniyan (Full Stories)" · end screen: subscribe + latest Short.
