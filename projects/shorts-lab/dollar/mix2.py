"""Sound for draft 2 of "one dollar a day": voice, the gentle penny tune, a sound for every move. Usage: mix2.py OUT.wav (free)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["mix", "dollar2-q", sys.argv[1]]; __file__ = os.path.join(HERE, "../daft/mix.py")
src = open(__file__).read(); exec(src[:src.index("m = load(")])
K = json.loads(open(os.path.join(HERE, "track2.js")).read()[len("window.TRACK2 = "):].rstrip(";\n")); st = K["S"]; MO = K["money"]; HIT, TEND, TR = K["HIT"], K["TEND"], K["TR"]
m = load(P + "/audio/wonder-penny.mp3"); thr = np.abs(m).max(1) > db(-38); m = m[np.argmax(thr): len(m) - np.argmax(thr[::-1])]; m = np.concatenate([m, m])[:N]; f = int(.25 * SR); m[-f:] *= np.linspace(1, .25, f)[:, None]
g_ = np.ones(N, np.float32); g_[int((C["e_08"] - .1) * SR):int((C["e_keep"] - .05) * SR)] = 0; g_ = np.convolve(g_, np.ones(4800) / 4800, "same")      # the tune stops for 2008 and comes back when he carries on
env = np.sqrt(np.convolve(np.abs(v).max(1) ** 2, np.ones(5760) / 5760, "same")); env = np.concatenate([env, np.zeros(max(0, N - len(env)))])[:N]; mix += (m * (g_ * (1 - .42 * np.clip(env / .06, 0, 1)))[:, None] * db(-16.5)).astype(np.float32)
co = load(P + "/audio/coins.mp3")
def pour(t0, t1, d, o=0): x = np.concatenate([co[int(o * SR):int(4.6 * SR)]] * 3)[:int((t1 - t0) * SR)].copy(); f = int(.12 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]; put(x, t0, d)
step = lambda t, r=1.0, d=-19: put(S("click-tap-firm"), t, d, r)
put(S("tone-ding-mid"), .22, -15, 1.3); put(S("tone-ding-mid"), C["e_dollar"], -12)                       # the toss, and the catch
for k in range(6): step(C["e_in"] + k * .165, 1.1 + .1 * (k % 2))
put(S("pop-medium-in"), C["e_fifty"] - .08, -9); put(S("pop-medium-bubble"), C["e_fifty"] + .05, -9, .75)  # posted, gulp
put(S("pop-medium-in"), C["e_fifty"] + .24, -10, 1.3); put(S("whoosh-medium-soft"), C["e_dollar"] + .1, -15, 1.4)      # his beard shoots out; the coin spins
TS = [0, .62, 1.10, 1.50, 1.84, 2.17, 2.50, 2.83]
for n in range(7):
    mid = st[1] + (TS[n] + TS[n + 1]) / 2; put(S("pop-medium-in"), mid, -13, 1 + .05 * n); pour(mid, mid + .22, -15, .3 * n)
    for j in range(3): step(st[1] + TS[n] + j * .13, 1.2, -22)
put(S("whoosh-medium-soft"), st[2] + .05, -12); put(S("pop-medium-bubble"), C["e_nine"] - .02, -8, .8)
last, tl = int(MO[round(st[3] * 24)] // 9000), 0                                                              # a knock for every floor
for i, mo in enumerate(MO):
    t = i / 24; k = int(mo // 9000)
    if k > last and st[3] <= t < TEND:
        if t - tl > .06: put(S("impact-light-firm"), t, -14, 1 + .012 * k); put(S("impact-light-hard"), t, -20, 1.4 + .012 * k); tl = t
        last = k
put(S("sting-bright-short"), C["e_hund"] + .02, -11); pour(C["e_hund"], C["e_hund"] + .8, -14)
put(S("whoosh-slow-soft"), C["e_08"] - .2, -9, .7); put(S("whoosh-medium-medium"), HIT - .45, -8, .9); put(S("boom-hit-medium"), HIT, -2); put(S("impact-heavy-soft"), HIT + .05, -3)
for k, t in enumerate((.35, .47, .58, .70, .86)): put(S("impact-heavy-soft"), HIT + t, -7 - k, .9 + .12 * k)
put(S("pop-medium-in"), HIT + .1, -13, .8); put(S("whoosh-medium-soft"), C["e_keep"] - .1, -14)
for k in range(5): put(S("impact-medium-firm"), C["e_div"] - .95 + .36 * (k + .3), -15, 1.3); pour(C["e_div"] - .95 + .36 * k, C["e_div"] - .95 + .36 * k + .3, -16, .5 * k)
put(S("riser-2s-soft"), TEND - 2.0, -9); put(S("shimmer-medium-bright"), TEND, -6); put(S("impact-heavy-soft"), TEND, -8); pour(TEND, TEND + 1.0, -13)
put(S("whoosh-slow-soft"), st[7], -7); put(S("pop-medium-in"), st[7] + .75, -12); put(S("impact-medium-firm"), C["e_more"] + .2, -7); put(S("whoosh-medium-medium"), TR - .05, -9, 1.2); put(S("pop-medium-bubble"), TR + .46, -11, .8)
mix /= max(1, np.abs(mix).max() / .98)
raw = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000", out], stdin=subprocess.PIPE); raw.communicate(mix.astype(np.float32).tobytes())
