"""Synthesize the five locked anchor SFX plus a wind-ambience loop as 16-bit mono WAV.
Pure standard library, fully offline, no licensing. Run: python -I tools/make_sfx.py
  click.wav     - soft typewriter key tick            (every ordinary button)
  turn.wav      - page turn / dust gust               (Continue into a story slide)
  decide.wav    - three slow clock ticks              (arriving at a decision)
  gameover.wav  - radio cut, falling tone, low thud   (game over)
  reveal.wav    - warm rising chord                   (review / reveal)
  wind.wav      - 24 s seamless wind loop             (background ambience)
"""
import math, os, random, struct, wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "assets", "sfx")
os.makedirs(OUT, exist_ok=True)
SR = 22050
random.seed(1935)

def write(name, samples):
    path = os.path.join(OUT, name)
    peak = max(1e-9, max(abs(s) for s in samples))
    g = 0.89 / peak
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s * g)) * 32767)) for s in samples))
    print(name, len(samples) / SR, "s", os.path.getsize(path) // 1024, "KB")

def env(i, n, a=0.005, r=0.3):
    """attack/release envelope in seconds"""
    t = i / SR; T = n / SR
    e = 1.0
    if t < a: e = t / a
    if t > T - r: e = min(e, max(0.0, (T - t) / r))
    return e

def lowpass(xs, cutoff):
    rc = 1.0 / (2 * math.pi * cutoff); dt = 1.0 / SR; a = dt / (rc + dt)
    y = 0.0; out = []
    for x in xs:
        y += a * (x - y); out.append(y)
    return out

def highpass(xs, cutoff):
    lp = lowpass(xs, cutoff)
    return [x - l for x, l in zip(xs, lp)]

# 1. click — typewriter key: short noise burst + 1.8 kHz ping, 90 ms
n = int(0.09 * SR)
noise = [random.uniform(-1, 1) for _ in range(n)]
noise = highpass(noise, 1200)
click = [(noise[i] * 0.7 + 0.5 * math.sin(2 * math.pi * 1800 * i / SR)) * math.exp(-i / (SR * 0.012)) for i in range(n)]
write("click.wav", click)

# 2. turn — dust gust / page turn: band-limited noise with a swell, 650 ms
n = int(0.65 * SR)
noise = lowpass([random.uniform(-1, 1) for _ in range(n)], 2600)
noise = highpass(noise, 300)
turn = []
for i in range(n):
    t = i / n
    sw = math.sin(math.pi * t) ** 1.6          # swell up then down
    turn.append(noise[i] * sw)
write("turn.wav", turn)

# 3. decide — three slow wooden clock ticks, 1.5 s
n = int(1.5 * SR)
decide = [0.0] * n
for k in range(3):
    start = int(k * 0.5 * SR)
    for i in range(int(0.06 * SR)):
        j = start + i
        if j >= n: break
        decide[j] += (math.sin(2 * math.pi * 620 * i / SR) * 0.7 + math.sin(2 * math.pi * 1240 * i / SR) * 0.25
                      + random.uniform(-0.25, 0.25)) * math.exp(-i / (SR * 0.009))
write("decide.wav", decide)

# 4. gameover — radio static cut, falling tone, low thud, 1.6 s
n = int(1.6 * SR)
go = []
static = highpass([random.uniform(-1, 1) for _ in range(int(0.12 * SR))], 800)
for i in range(n):
    t = i / SR
    s = 0.0
    if i < len(static):                           # static burst that cuts off
        s += static[i] * 0.5 * (1 - i / len(static))
    if 0.10 < t < 1.0:                             # falling tone 440 -> 110 Hz
        u = (t - 0.10) / 0.9
        f = 440 * (0.25 ** u)
        ph = 2 * math.pi * (440 * 0.9 / math.log(0.25)) * ((0.25 ** u) - 1)
        s += 0.45 * math.sin(ph) * (1 - u) ** 0.7
    if t > 0.95:                                   # low thud
        v = t - 0.95
        s += 0.9 * math.sin(2 * math.pi * 55 * v) * math.exp(-v / 0.18)
    go.append(s)
write("gameover.wav", go)

# 5. reveal — warm rising chord (D minor -> F major feel), 2.2 s
n = int(2.2 * SR)
notes = [(146.83, 0.0), (174.61, 0.25), (220.0, 0.5), (293.66, 0.75), (349.23, 1.0)]
rev = []
for i in range(n):
    t = i / SR; s = 0.0
    for f, on in notes:
        if t >= on:
            u = t - on
            a = min(1.0, u / 0.12) * math.exp(-u / 1.1)
            s += a * (math.sin(2 * math.pi * f * t) + 0.35 * math.sin(2 * math.pi * 2 * f * t) + 0.12 * math.sin(2 * math.pi * 3 * f * t))
    rev.append(s * env(i, n, 0.01, 0.6))
write("reveal.wav", rev)

# 6. wind — 24 s seamless loop: brown noise, slow gust modulation, crossfaded ends
n = int(24 * SR)
b = 0.0; brown = []
for _ in range(n):
    b += random.uniform(-1, 1) * 0.02
    b *= 0.998
    brown.append(b)
brown = lowpass(brown, 900)
brown = highpass(brown, 60)
wind = []
for i in range(n):
    t = i / SR
    gust = 0.55 + 0.25 * math.sin(2 * math.pi * t / 24) + 0.2 * math.sin(2 * math.pi * t / 7.3 + 1.0) + 0.1 * math.sin(2 * math.pi * t / 2.9)
    wind.append(brown[i] * gust)
xf = int(1.5 * SR)
for i in range(xf):                               # crossfade tail into head so the loop is seamless
    a = i / xf
    wind[i] = wind[i] * a + wind[n - xf + i] * (1 - a)
wind = wind[: n - xf]
write("wind.wav", wind)
