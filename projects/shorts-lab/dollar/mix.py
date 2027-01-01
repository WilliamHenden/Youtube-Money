"""Sound for "one dollar a day": voice, the gentle tune from the penny Short, coins and steps. Usage: mix.py OUT.wav (free)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["mix", "dollar1-q", sys.argv[1]]; __file__ = os.path.join(HERE, "../daft/mix.py")
src = open(__file__).read(); exec(src[:src.index("m = load(")])
rnd = np.random.default_rng(3); L = tm["lines"]; st = [l["start"] - .1 for l in L]; st[0] = 0; TR = json.load(open(os.path.join(HERE, "track.json")))["year"]
m = load(P + "/audio/wonder-penny.mp3"); thr = np.abs(m).max(1) > db(-38); m = m[np.argmax(thr): len(m) - np.argmax(thr[::-1])]; m = np.concatenate([m, m])[:N]; f = int(.25 * SR); m[-f:] *= np.linspace(1, .25, f)[:, None]
hit = C["d_half"] + .05; g_ = np.ones(N, np.float32); g_[int((hit - .5) * SR):int((C["d_keep"] - .05) * SR)] = 0; g_ = np.convolve(g_, np.ones(4800) / 4800, "same")      # silence from the crash until he carries on
env = np.sqrt(np.convolve(np.abs(v).max(1) ** 2, np.ones(5760) / 5760, "same")); env = np.concatenate([env, np.zeros(max(0, N - len(env)))])[:N]; mix += (m * (g_ * (1 - .42 * np.clip(env / .06, 0, 1)))[:, None] * db(-16.5)).astype(np.float32)
co = load(P + "/audio/coins.mp3")
def pour(t0, t1, d, o=0): x = np.concatenate([co[int(o * SR):int(4.6 * SR)]] * 3)[:int((t1 - t0) * SR)].copy(); f = int(.12 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]; put(x, t0, d)
put(S("tone-ding-mid"), C["d_dollar"], -12); pour(st[1], C["d_in"] + .45, -11)
for k in range(16): put(S("click-tap-firm"), st[1] + .08 * 1.3 * k, -20, 1.2)
last = int(TR[0]); tl = 0      # a step and a clink for each year he reaches
for i, y in enumerate(TR):
    t = i / 24
    if int(y) != last and t > st[2] and t < st[7]:
        if t - tl > .07: put(S("impact-light-firm"), t, -17, 1 + .012 * (int(y) - 1977)); put(S("impact-light-hard"), t, -22, 1.5 + .012 * (int(y) - 1977)); tl = t
        last = int(y)
put(S("pop-medium-bubble"), C["d_nine"] + .15, -11, .8); put(S("sting-bright-short"), C["d_hund"] + .05, -12)
put(S("whoosh-medium-medium"), hit - .55, -7, .9); put(S("boom-hit-medium"), hit, -2); put(S("impact-heavy-soft"), hit, -3); pour(hit - .1, hit + .9, -10, 1.5); put(S("pop-medium-in"), hit + .45, -12)
pour(C["d_div"] - .5, C["d_div"] + .8, -17, 1); put(S("riser-2s-soft"), C["d_eight"] - 1.3, -9); put(S("shimmer-medium-bright"), C["d_eight"] + .8, -6); put(S("impact-heavy-soft"), C["d_eight"] + .8, -8)
put(S("whoosh-slow-soft"), st[7], -7); put(S("impact-medium-firm"), C["d_more"] - .1, -6); put(S("whoosh-medium-soft"), st[8] + .5, -11); put(S("tone-ding-mid"), st[8] + 1.0, -12)
mix /= max(1, np.abs(mix).max() / .98)
raw = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000", out], stdin=subprocess.PIPE); raw.communicate(mix.astype(np.float32).tobytes())
