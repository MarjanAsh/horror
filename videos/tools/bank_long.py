"""Bank narration for a long video in ~10-line chunks with the approved Leda voice.
usage: python3 bank_long.py STORY_DIR CHUNKS (e.g. 0-9,10-19)
Each take is checked with whisper against its lines; kept (voice/cAA-BB.wav) only if 85%+ of the
characters match and the length is sane; a take padded with babble is cropped (crop_take.py) first. Stops at the first quota error (HTTP 429)."""
import json, os, subprocess, sys, re, wave, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
story, chunks = sys.argv[1], sys.argv[2].split(",")
L = json.load(open(os.path.join(story, "lines.json")))
vdir = os.path.join(story, "voice"); os.makedirs(vdir, exist_ok=True)
tmp = tempfile.mkdtemp(dir=os.environ.get("TMPDIR_BANK", None))
for ch in chunks:
    a, b = map(int, ch.split("-"))
    out = os.path.join(vdir, f"c{a:02d}-{b:02d}.wav")
    if os.path.exists(out):
        print(ch, "already banked"); continue
    sub = os.path.join(tmp, f"lines_{a}.json"); json.dump(L[a:b + 1], open(sub, "w"), ensure_ascii=False)
    take = os.path.join(tmp, f"take_{a}.wav")
    r = subprocess.run([sys.executable, os.path.join(HERE, "style4.py"), "gemini-3.8-flash-tts", "Leda", "plain", take,
                        ",".join(str(i) for i in range(b - a + 1)), sub], capture_output=True, text=True)
    print(ch, r.stdout.strip()[-200:], r.stderr.strip()[-200:])
    if "HTTP 429" in r.stdout:
        print("QUOTA USED UP"); break
    if r.returncode != 0 or not os.path.exists(take):
        continue
    dur = wave.open(take).getnframes() / wave.open(take).getframerate()
    chars = sum(len(l[0]) for l in L[a:b + 1])
    s = subprocess.run([sys.executable, os.path.join(HERE, "split4.py"), take, os.path.join(tmp, f"split_{a}"), sub],
                       capture_output=True, text=True).stdout
    m = re.search(r"matched chars (\d+) of (\d+)", s)
    pct = int(m.group(1)) / int(m.group(2)) if m else 0
    sane = 4.0 <= dur / chars * 100 <= 11.0
    if pct >= .80 and not sane and dur / chars * 100 > 11.0:
        # Gemini often adds babble before/after the script: keep only the scripted part and re-check
        crop = os.path.join(tmp, f"crop_{a}.wav")
        subprocess.run([sys.executable, os.path.join(HERE, "crop_take.py"), take, sub, crop], capture_output=True)
        if os.path.exists(crop):
            s = subprocess.run([sys.executable, os.path.join(HERE, "split4.py"), crop, os.path.join(tmp, f"csplit_{a}"), sub],
                               capture_output=True, text=True).stdout
            m = re.search(r"matched chars (\d+) of (\d+)", s)
            pct = int(m.group(1)) / int(m.group(2)) if m else 0
            dur = wave.open(crop).getnframes() / wave.open(crop).getframerate()
            sane = 4.0 <= dur / chars * 100 <= 11.0
            take = crop
            print(f"  cropped to the scripted part: {dur:.1f}s")
    print(f"  {ch}: {dur:.1f}s for {chars} chars ({dur / chars * 100:.1f}s/100), match {pct:.0%}", "KEEP" if pct >= .85 and sane else "REJECT")
    if pct >= .85 and sane:
        os.replace(take, out)
