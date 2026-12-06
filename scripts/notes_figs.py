"""English figures for the DjentForge tech-notes pages, from the real V30 4x12 IR captures.

usage: python3 -I notes_figs.py <ir_dir> <out_dir>
Prints every number quoted on the pages.
"""
import sys, glob, os, wave
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ir_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
FS = 48000

def read24(path):
    w = wave.open(path)
    assert w.getsampwidth() == 3 and w.getnchannels() == 1 and w.getframerate() == FS
    b = np.frombuffer(w.readframes(w.getnframes()), dtype=np.uint8).reshape(-1, 3)
    v = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16))
    v = np.where(v >= 1 << 23, v - (1 << 24), v)
    return v.astype(np.float64) / (1 << 23)

# fixed order -> fixed labels (no brand names on the page)
order = [("57 3", "Capture A"), ("BETA 57", "Capture B"), ("421", "Capture C"), ("017 TUBE", "Capture D")]
files = sorted(glob.glob(os.path.join(ir_dir, "*.wav")))
irs = []
for key, label in order:
    f = [x for x in files if key in os.path.basename(x).upper()]
    assert len(f) == 1, (key, f)
    irs.append((label, read24(f[0])))

BG, FG, MU, GRID = "#0b0b0e", "#f4f4f6", "#8b8b96", "#24242a"
COLS = ["#5b9bf8", "#f0a040", "#3cc48a", "#b58cf5"]
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": "#3a3a42", "axes.labelcolor": MU, "xtick.color": MU, "ytick.color": MU,
    "text.color": FG, "font.size": 11, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "legend.frameon": False, "font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"],
})

# ---------- figure 1: decay ----------
win = int(0.005 * FS)
fig, ax = plt.subplots(figsize=(10, 4.4), dpi=150)
for (label, h), c in zip(irs, COLS):
    pk = np.max(np.abs(h))
    n = len(h) // win
    rms = np.sqrt(np.mean(h[: n * win].reshape(n, win) ** 2, axis=1))
    db = 20 * np.log10(np.maximum(rms / pk, 1e-9))
    t = (np.arange(n) + 0.5) * win / FS * 1000
    ax.plot(t, db, color=c, lw=2, label=label)
    e = np.cumsum(h ** 2); e /= e[-1]
    t9999 = np.searchsorted(e, 0.9999) / FS * 1000
    over = np.nonzero(np.abs(h) > pk * 10 ** (-80 / 20))[0]
    old_len = (over[-1] + 1) / FS * 1000
    floor = np.median(db[-20:])
    print(f"{label}: 99.99% energy within {t9999:.1f} ms; old single-sample -80 dB rule keeps {old_len:.0f} ms; "
          f"noise floor (5 ms RMS, last 100 ms) {floor:.1f} dB re peak")
ax.axhline(-80, color=MU, lw=1.2, ls="--")
ax.text(497, -78, "old trim rule: keep everything up to the last single sample above −80 dB",
        ha="right", va="bottom", color=MU, fontsize=10)
ax.set_xlim(0, 500); ax.set_ylim(-110, 0)
ax.set_xlabel("time (ms)"); ax.set_ylabel("5 ms RMS (dB re peak)")
ax.legend(loc="upper right", ncol=4, fontsize=10, labelcolor=FG)
fig.tight_layout(); fig.savefig(os.path.join(out_dir, "ir-decay.png")); plt.close(fig)

# ---------- figure 2: real IR + minimum-phase twin, 50 / 50 ----------
label, h = irs[0]
N = 1 << 16
H = np.fft.fft(h, N)
logmag = np.log(np.maximum(np.abs(H), 1e-12))
cep = np.fft.ifft(logmag).real
fold = np.zeros(N); fold[0] = cep[0]; fold[1:N // 2] = 2 * cep[1:N // 2]; fold[N // 2] = cep[N // 2]
hmin = np.fft.ifft(np.exp(np.fft.fft(fold))).real[: len(h)]

f = np.fft.rfftfreq(N, 1 / FS)
def mag(x):
    return np.abs(np.fft.rfft(x, N))
def smooth_db(m, frac=6):
    # 1/frac-octave power smoothing, on a log grid 200 Hz..12 kHz
    grid = np.geomspace(200, 12000, 400)
    out = []
    for fc in grid:
        lo, hi = fc * 2 ** (-0.5 / frac), fc * 2 ** (0.5 / frac)
        sel = (f >= lo) & (f < hi)
        out.append(10 * np.log10(np.mean(m[sel] ** 2)))
    return grid, np.array(out)

def loss_db(a, b):
    # worst 1/6-octave dip of the 50/50 sum below the mean of the two magnitudes, 500 Hz-12 kHz
    g, s = smooth_db(mag(0.5 * a + 0.5 * b))
    _, ma = smooth_db(mag(a)); _, mb = smooth_db(mag(b))
    ref = 20 * np.log10(0.5 * (10 ** (ma / 20) + 10 ** (mb / 20)))
    sel = g >= 500
    d = s[sel] - ref[sel]
    return d.min(), g[sel][np.argmin(d)]

worst0, at0 = loss_db(h, hmin)
best = None
for pol in (1, -1):
    for d in range(0, 49):  # 0..1 ms at 48 kHz
        cand = pol * np.concatenate([np.zeros(d), hmin])[: len(h)]
        w, at = loss_db(h, cand)
        if best is None or w > best[0]:
            best = (w, at, d, pol)
w1, at1, d1, pol1 = best
print(f"min-phase twin of {label}, 50/50: worst dip {worst0:.1f} dB at {at0:.0f} Hz; "
      f"best shift {d1} samples ({d1 / FS * 1000:.3f} ms), polarity {pol1:+d}: worst dip {w1:.1f} dB at {at1:.0f} Hz")

ref_g, ref_db = smooth_db(mag(h))
k1 = np.argmin(np.abs(ref_g - 1000))
norm = ref_db[k1]
hmin_al = pol1 * np.concatenate([np.zeros(d1), hmin])[: len(h)]
fig, ax = plt.subplots(figsize=(10, 4.4), dpi=150)
for x, c, lab, lw in ((h, COLS[2], "real IR alone", 5), (hmin, COLS[0], "minimum-phase twin alone (same magnitude, so it sits on the green line)", 1.6),
                      (0.5 * h + 0.5 * hmin, "#ff5a5a", "50 / 50 sum, no alignment", 2.4),
                      (0.5 * h + 0.5 * hmin_al, FG, f"50 / 50 sum, twin shifted {d1 / FS * 1000:.3f} ms" + (", inverted" if pol1 < 0 else ""), 2)):
    g, s = smooth_db(mag(x))
    ax.semilogx(g, s - norm, color=c, lw=lw, label=lab)
ax.set_xlim(200, 12000); ax.set_ylim(-45, 12)
ax.set_xticks([200, 500, 1000, 2000, 5000, 10000]); ax.set_xticklabels(["200", "500", "1k", "2k", "5k", "10k"])
ax.minorticks_off()
ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("dB re 1 kHz (1/6-octave)")
ax.legend(loc="lower left", fontsize=10, labelcolor=FG)
fig.tight_layout(); fig.savefig(os.path.join(out_dir, "ir-blend-demo.png")); plt.close(fig)
print("wrote", out_dir)
