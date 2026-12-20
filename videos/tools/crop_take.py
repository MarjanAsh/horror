"""Crop a TTS take to the part that actually reads the script.

Gemini sometimes adds babble before (or after) the scripted lines. This finds, with faster-whisper
word timestamps, where the first scripted words start and where the last ones end, and writes the
cropped take. Verify the result with split4.py afterwards.

Usage: python3 crop_take.py TAKE.wav LINES.json OUT.wav
"""
import json, sys, subprocess, difflib, re
import numpy as np
from faster_whisper import WhisperModel

take, lines_path, out = sys.argv[1:4]
lines = json.load(open(lines_path))
norm = lambda s: re.sub(r"[^\w]", "", s)
first = norm(lines[0][0])[:24]
last = norm(lines[-1][0])[-24:]

raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", take, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"])
a = np.frombuffer(raw, np.int16).astype("float32") / 32768
m = WhisperModel("small", device="cpu", compute_type="int8")
# transcribe in overlapping 30 s windows: on one long pass whisper can skip half a minute of speech
words, step, win, total = [], 25.0, 30.0, len(a) / 16000
t = 0.0
while t < total:
    seg = a[int(t * 16000):int(min(total, t + win) * 16000)]
    segs, _ = m.transcribe(seg, language="ur", word_timestamps=True, vad_filter=False)
    keep_to = t + step if t + win < total else total + 1
    words += [(t + w.start, t + w.end, norm(w.word)) for s in segs for w in s.words
              if norm(w.word) and t + w.start < keep_to]
    if t + win >= total:
        break
    t += step

def best(target, from_start):
    """index of the word where a window of words best matches target"""
    sc = []
    for i in range(len(words)):
        if from_start:
            txt = "".join(w[2] for w in words[i:i + 12])[:len(target)]
        else:
            txt = "".join(w[2] for w in words[max(0, i - 11):i + 1])[-len(target):]
        sc.append(difflib.SequenceMatcher(None, txt, target).ratio())
    i = int(np.argmax(sc))
    return i, sc[i]

i0, r0 = best(first, True)
i1, r1 = best(last, False)
t0 = max(0.0, words[i0][0] - 0.25)
t1 = min(len(a) / 16000, words[i1][1] + 0.4)
print(f"start {t0:.2f} (match {r0:.2f})  end {t1:.2f} (match {r1:.2f})  of {len(a) / 16000:.2f}s")
if i1 <= i0:
    sys.exit("end before start: no clean script region")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", take,
                "-c:a", "pcm_s16le", out], check=True)
