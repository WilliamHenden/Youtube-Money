"""Sound for the Cash Machine Shorts: voice, caper music that stops dead for the machine's line, effects. Usage: mix.py OUT.wav (free: every sound is already made)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["mix", "wish1-q", sys.argv[1]]; __file__ = os.path.join(HERE, "../daft/mix.py")
src = open(__file__).read(); exec(src[:src.index("m = load(")])
import scipy.signal as sg
rnd = np.random.default_rng(3); L = tm["lines"]; st = [l["start"] - .1 for l in L]; st[0] = 0; crash = C["w_two"] + .12
gags = [(crash + .92, st[3]), (L[5]["end"] + .03, st[6]), (L[8]["end"] + .03, st[9])]
# music
m = load(P + "/audio/caper-wish1.mp3"); thr = np.abs(m).max(1) > db(-38); m = m[np.argmax(thr):]; m = np.concatenate([m, m])[:N]; g_ = np.ones(N, np.float32)
for a, b in gags: i, j = int((a - .02) * SR), int((b - .02) * SR); g_[i:j] = 0
g_[int(C["w_prob"] * SR + .35 * SR):int((C["w_illegal"] - .02) * SR)] = 0
g_ = np.convolve(g_, np.ones(480) / 480, "same"); env = np.sqrt(np.convolve(np.abs(v).max(1) ** 2, np.ones(5760) / 5760, "same")); env = np.concatenate([env, np.zeros(max(0, N - len(env)))])[:N]
mix += (m * (g_ * (1 - .42 * np.clip(env / .06, 0, 1)))[:, None] * db(-16.5)).astype(np.float32)
# the machine's voice: James through a tin speaker
r = load(P + "/audio/be-specific-raw.wav")[:, 0]; on = np.flatnonzero(np.abs(r) > .02); r = r[max(0, on[0] - 480):on[-1] + 2400]
r = r[np.arange(0, len(r) - 1, .90).astype(int)]; t_ = np.arange(len(r)) / SR; b_, a_ = sg.butter(3, [260, 4200], "band", fs=SR); r = sg.lfilter(b_, a_, r); r = np.tanh(3 * (.72 * r + .5 * r * np.sin(2 * np.pi * 74 * t_)) / np.abs(r).max()) * .5
d = int(.011 * SR); r = np.concatenate([r, np.zeros(d * 6)]); r = r + .35 * np.roll(r, d) + .2 * np.roll(r, 2 * d); BE = np.stack([r, r], 1).astype(np.float32); BE *= db(-5) / np.abs(BE).max()
for a, b in gags: put(BE, a + .16, 0); put(S("zip-in-medium"), a + .03, -9); put(S("tone-ding-mid"), a, -13)
# a clang for the cage, noise for the money
def clang(f0=190, dur=1.3): t = np.arange(int(dur * SR)) / SR; x = sum(k * np.sin(2 * np.pi * f0 * h * t + h) * np.exp(-t * (3 + h * 1.1)) for h, k in ((1, 1), (2.76, .8), (5.4, .6), (8.9, .4), (13.3, .25))); x[:200] += rnd.normal(0, 1, 200); x = x / np.abs(x).max(); return np.stack([x, x], 1).astype(np.float32)
def flutter(t0, t1, d, lo=1200, hi=6000):
    n = int((t1 - t0) * SR); x = rnd.normal(0, 1, n); b1, a1 = sg.butter(2, [lo, hi], "band", fs=SR); x = sg.lfilter(b1, a1, x); e = np.repeat(rnd.uniform(.15, 1, n // 1500 + 2), 1500)[:n]; e = np.convolve(e, np.ones(900) / 900, "same"); x *= e; f = int(.12 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); x /= np.abs(x).max(); put(np.stack([x, np.roll(x, 90)], 1).astype(np.float32), t0, d)
co = load(P + "/audio/coins.mp3")
def pour(t0, t1, d, o=0): x = np.concatenate([co[int(o * SR):int(4.6 * SR)]] * 3)[:int((t1 - t0) * SR)].copy(); f = int(.1 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]; put(x, t0, d)
for k in range(9): put(S("click-tap-firm"), st[1] + .25 + k * .13, -12, 1.25 + .03 * k)
put(S("tone-ding-mid"), st[1] + 1.45, -7); cut = C["w_bn"] + .95; put(S("whoosh-medium-medium"), cut - .05, -7); flutter(cut, st[2], -15)
for k in range(30): put(S("impact-light-firm"), st[2] + .7 + k * (crash - st[2] - .9) / 30 + rnd.uniform(-.03, .03), -21, rnd.uniform(.8, 1.1))
flutter(st[2] + .3, crash, -23, 600, 3000); put(S("whoosh-medium-soft"), st[2], -10)
put(S("impact-medium-firm"), crash - .02, -4, 1.1); put(S("boom-hit-medium"), crash + .42, -2); put(S("impact-heavy-soft"), crash + .45, -2); flutter(crash + .1, crash + .92, -13, 300, 3500)
put(S("pop-medium-bubble"), C["w_small"] - .1, -8, 1.3); z = st[4] + .15 + .6
for k, dt in enumerate((0, .52, .95, 1.25)): put(S("impact-light-hard"), z + dt, -9 - 4 * k, 1.5); put(S("tone-ding-mid"), z + dt, -13 - 5 * k, 1.5)
tb = C["w_bdimes"] - .75; put(S("boom-hit-soft"), tb, -5); pour(tb, st[5], -6); hit = C["w_eiffel"] + .12; pour(st[5], hit, -11, 1)
put(S("boom-hit-medium"), hit + .12, -3); put(S("impact-heavy-soft"), hit + .12, -4); put(S("zip-in-medium"), hit + .2, -6, .8); put(S("whoosh-medium-medium"), hit + .22, -6)
put(S("pop-medium-in"), st[6] + .1, -10); hk = C["w_hk"] - .12; put(S("shimmer-medium-bright"), hk, -7); put(S("whoosh-medium-soft"), hk - .1, -8); put(S("sting-bright-short"), hk + .05, -11)
tp = C["w_prob"] - .05
for k in range(8): x = st[7] + (k + .5) * math.pi / 9 if False else st[7] + (k + .0) * 3.14159 / 9; (put(S("impact-light-firm"), x, -15, 1.1 + .15 * (k % 2)) if x < tp else None)
put(S("pop-medium-bubble"), tp + .45, -11, .8); cg = C["w_illegal"] - .02; put(S("whoosh-medium-medium"), cg - .32, -8, 1.2); put(clang(), cg, -6); put(S("impact-heavy-soft"), cg, -4); put(clang(240, .6), cg + .19, -17)
for k in range(5): put(S("impact-light-firm"), st[9] + .1 + k * .24, -17, .9)
mix /= max(1, np.abs(mix).max() / .98)
raw = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000", out], stdin=subprocess.PIPE); raw.communicate(mix.astype(np.float32).tobytes())
