"""Figures for the overdrive notes (EN / KO / JA), computed from the formulas in DjentForge's
Source/DSP/Overdrive.h and Biquad.h (same coefficients, same clipper).

usage: python3 -I od_figs.py <out_dir>
Prints every number quoted on the pages.
"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_dir = sys.argv[1]
os.makedirs(out_dir, exist_ok=True)
FS = 192000.0

# ---------- the pedal, as in Overdrive.h ----------
def peak(fs, f, q, gdb):
    A = 10 ** (gdb / 40); w = 2 * np.pi * f / fs; c = np.cos(w); a = np.sin(w) / (2 * q)
    return norm(1 + a * A, -2 * c, 1 - a * A, 1 + a / A, -2 * c, 1 - a / A)

def hshelf(fs, f, gdb, slope):
    A = 10 ** (gdb / 40); w = 2 * np.pi * f / fs; c = np.cos(w); s = np.sin(w)
    a = s / 2 * np.sqrt((A + 1 / A) * (1 / slope - 1) + 2); sa = 2 * np.sqrt(A) * a
    return norm(A * ((A + 1) + (A - 1) * c + sa), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - sa),
                (A + 1) - (A - 1) * c + sa, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - sa)

def lp1(fs, f):
    k = np.tan(np.pi * f / fs); return norm(k, k, 0, 1 + k, k - 1, 0)

def hp1(fs, f):
    k = np.tan(np.pi * f / fs); return norm(1, -1, 0, 1 + k, k - 1, 0)

def norm(b0, b1, b2, a0, a1, a2):
    return np.array([b0, b1, b2]) / a0, np.array([1, a1 / a0, a2 / a0])

def mag(f, hz):
    b, a = f; z = np.exp(-1j * 2 * np.pi * np.asarray(hz) / FS)
    return np.abs((b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z))

def run(f, x):
    b, a = f; y = np.zeros_like(x); x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(x):
        o = b[0] * v + b[1] * x1 + b[2] * x2 - a[1] * y1 - a[2] * y2
        x2, x1, y2, y1 = x1, v, y1, o; y[i] = o
    return y

def soft(u):
    u = np.clip(u, -3, 3); return u * (27 + u * u) / (27 + 9 * u * u)

def clip(u, neg=1.4):
    return np.where(u >= 0, soft(u), neg * soft(u / neg))

def drive_gain(d):
    return 10 ** ((6 + 3.4 * d) / 20)

def pedal(x, drive=5.0, tone=6.0, tight=320.0, bite=5.0, neg=1.4, clean=True):
    g = drive_gain(drive)
    u = run(peak(FS, 2300, 0.8, bite * 1.2), run(hp1(FS, tight), x))
    u = run(lp1(FS, 9000), u * g)
    y = (x if clean else 0) + clip(u, neg)
    y = run(lp1(FS, 1200 * 10 ** (tone / 10)), y)
    y = run(hshelf(FS, 2500, (tone - 5) * 0.8, 0.7), y)
    return y

for d in (0, 5, 10):
    print(f"Drive {d}: branch gain {6 + 3.4 * d:.0f} dB ({drive_gain(d):.1f}x)")

# harmonics of a 220 Hz sine at a typical DI level (kRef = 0.065 peak)
def harmonics(**kw):
    n = int(FS * 0.5); t = np.arange(n) / FS
    x = 0.065 * np.sin(2 * np.pi * 220 * t)
    y = pedal(x, **kw)[n // 2:]
    w = np.hanning(len(y)); sp = np.abs(np.fft.rfft(y * w)); fr = np.fft.rfftfreq(len(y), 1 / FS)
    h = [sp[np.argmin(np.abs(fr - 220 * k))] for k in range(1, 6)]
    return [20 * np.log10(v / h[0]) for v in h]

asym = harmonics(); sym = harmonics(neg=1.0)
print("asymmetric (as shipped) H2..H5 re H1 dB:", [f"{v:.1f}" for v in asym[1:]])
print("symmetric  (neg knee 1) H2..H5 re H1 dB:", [f"{v:.1f}" for v in sym[1:]])

hz = np.logspace(np.log10(40), np.log10(16000), 500)
for b in (0, 5, 10):
    br = mag(hp1(FS, 320), hz) * mag(peak(FS, 2300, 0.8, b * 1.2), hz) * mag(lp1(FS, 9000), hz)
    i100 = np.argmin(np.abs(hz - 100)); i2k = np.argmin(np.abs(hz - 2300))
    print(f"Bite {b}: branch at 100 Hz {20*np.log10(br[i100]):.1f} dB, at 2.3 kHz {20*np.log10(br[i2k]):.1f} dB (re drive gain)")

# ---------- figures ----------
BG, FG, MU, GRID = "#0b0b0e", "#f4f4f6", "#8b8b96", "#24242a"
COLS = ["#5b9bf8", "#f0a040", "#3cc48a", "#b58cf5"]
FONTS = {"en": ["Helvetica Neue", "Arial"], "ko": ["Apple SD Gothic Neo"], "ja": ["Hiragino Sans", "Hiragino Kaku Gothic ProN"]}
T = {
    "en": dict(c_x="input level (guitar DI, linear)", c_y="output (before Tone and Level)",
               c_a="DjentForge Overdrive: clean signal + clipped branch", c_b="clipping only (typical distortion)",
               b_x="frequency (Hz)", b_y="what the clipper receives (dB, re Drive gain)", b_l="Bite {}"),
    "ko": dict(c_x="입력 레벨 (기타 DI, 선형)", c_y="출력 (Tone·Level 전)",
               c_a="DjentForge 오버드라이브: 원음 + 클리핑된 신호", c_b="클리핑만 (일반적인 디스토션)",
               b_x="주파수 (Hz)", b_y="클리퍼로 들어가는 신호 (dB, Drive 게인 기준)", b_l="Bite {}"),
    "ja": dict(c_x="入力レベル（ギターDI、リニア）", c_y="出力（Tone・Level前）",
               c_a="DjentForge オーバードライブ：原音＋クリップした信号", c_b="クリップのみ（一般的なディストーション）",
               b_x="周波数（Hz）", b_y="クリッパーに入る信号（dB、Driveゲイン基準）", b_l="Bite {}"),
}

g5 = drive_gain(5)
xs = np.linspace(-0.3, 0.3, 801)
for lang, t in T.items():
    plt.rcParams.update({
        "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
        "axes.edgecolor": "#3a3a42", "axes.labelcolor": MU, "xtick.color": MU, "ytick.color": MU,
        "text.color": FG, "font.size": 11, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
        "legend.frameon": False, "font.family": FONTS[lang] + ["DejaVu Sans"], "axes.unicode_minus": False,
    })
    fig, ax = plt.subplots(figsize=(10, 4.4), dpi=150)
    ax.plot(xs, xs + clip(g5 * xs), color=COLS[0], lw=2.2, label=t["c_a"])
    ax.plot(xs, clip(g5 * xs), color=COLS[1], lw=2, ls="--", label=t["c_b"])
    ax.axhline(0, color="#3a3a42", lw=1); ax.axvline(0, color="#3a3a42", lw=1)
    ax.set_xlabel(t["c_x"]); ax.set_ylabel(t["c_y"]); ax.legend(loc="upper left")
    ax.set_xlim(-0.3, 0.3)
    fig.tight_layout(); fig.savefig(os.path.join(out_dir, f"od-curve-{lang}.png")); plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 4.4), dpi=150)
    for b, c in zip((0, 5, 10), COLS):
        br = mag(hp1(FS, 320), hz) * mag(peak(FS, 2300, 0.8, b * 1.2), hz) * mag(lp1(FS, 9000), hz)
        ax.semilogx(hz, 20 * np.log10(br), color=c, lw=2.2, label=t["b_l"].format(b))
    ax.set_xlim(40, 16000); ax.set_ylim(-20, 14)
    ax.set_xticks([50, 100, 200, 500, 1000, 2000, 5000, 10000])
    ax.set_xticklabels(["50", "100", "200", "500", "1k", "2k", "5k", "10k"])
    ax.set_xlabel(t["b_x"]); ax.set_ylabel(t["b_y"]); ax.legend(loc="upper left")
    fig.tight_layout(); fig.savefig(os.path.join(out_dir, f"od-branch-{lang}.png")); plt.close(fig)
print("figures written to", out_dir)
