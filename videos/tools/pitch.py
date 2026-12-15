import sys, parselmouth, numpy as np
for f in sys.argv[1:]:
    s = parselmouth.Sound(f)
    p = s.to_pitch(time_step=0.01, pitch_floor=75, pitch_ceiling=500)
    f0 = p.selected_array['frequency']
    inten = s.to_intensity(time_step=0.01).values[0]
    n = min(len(f0), len(inten)); f0=f0[:n]; inten=inten[:n]
    speech = inten > inten.max()-30
    v = f0[speech & (f0>0)]
    vf = len(v)/max(1,speech.sum())
    sp = np.abs(np.fft.rfft(s.values[0][:int(s.sampling_frequency*min(s.duration,8))]))
    fr = np.fft.rfftfreq(int(s.sampling_frequency*min(s.duration,8)), 1/s.sampling_frequency)
    cen = (sp*fr).sum()/sp.sum()
    print(f"{f.split('/')[-1]:10s} dur {s.duration:5.2f}  voiced {vf:4.0%}  F0 med {np.median(v) if len(v) else 0:5.0f}Hz  p10-p90 {np.percentile(v,10) if len(v) else 0:4.0f}-{np.percentile(v,90) if len(v) else 0:4.0f}  centroid {cen:5.0f}Hz")
