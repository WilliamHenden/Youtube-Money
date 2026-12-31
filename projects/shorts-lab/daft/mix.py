"""Mixes one lab Short: voice, music (ducked under the voice), effects. Usage: mix.py rome|penny OUT.wav   (free: all sounds are already made). BUILD=penny-axell mixes another voice's take"""
import sys, json, os, subprocess, numpy as np
R = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(R, ".."); SFX = os.path.join(P, "../../pipeline/audio/library/sfx"); SR = 48000
def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
name, out = sys.argv[1:3]; B = os.path.join(P, "build", os.environ.get("BUILD", name)); tm = json.load(open(B + "/timings.json")); C = tm["cues"]; N = int(tm["duration"] * SR)
db = lambda d: 10 ** (d / 20)
mix = np.zeros((N, 2), np.float32); v = load(B + "/narration.wav")[:N]; mix[:len(v)] += v
def put(x, t, d=0, rate=1.0, loop=True):
    if rate != 1: idx = np.arange(0, len(x) - 1, rate); x = x[idx.astype(int)]
    i = int(t * SR); y = x * db(d)
    if i < 0: y, i = y[-i:], 0
    k = min(len(y), N - i); mix[i:i + k] += y[:k]
    if loop and k < len(y): mix[:min(len(y) - k, N)] += y[k:k + N]      # a tail that runs past the end carries on at the start: the loop has no seam
S = lambda n: load(f"{SFX}/{n}.wav")
m = load(P + "/audio/" + {"rome": "daft-rome.mp3", "penny": "wonder-penny.mp3"}[name])
thr = np.abs(m).max(1) > db(-38); m = m[np.argmax(thr): len(m) - np.argmax(thr[::-1])]           # trim silence, then make the end meet the start
if len(m) >= N: m = m[:N]
else: m = np.concatenate([m, m])[:N]
f = int(.25 * SR); m[-f:] *= np.linspace(1, .25, f)[:, None]; m[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))[:, None]
env = np.abs(v).max(1); w = int(.12 * SR); env = np.sqrt(np.convolve(env ** 2, np.ones(w) / w, "same")); env = np.concatenate([env, np.zeros(max(0, N - len(env)))])[:N]
duck = 1 - .45 * np.clip(env / .06, 0, 1); lvl = {"rome": -15, "penny": -19}[name]; mix += m * duck[:, None].astype(np.float32) * db(lvl)
if name == "rome":
    G = []
    for fn in ("grunts.mp3", "grunts-2.mp3"):
        gr = load(P + "/audio/" + fn); gr *= db(-6) / max(1e-4, np.abs(gr).max()); e = np.abs(gr).max(1); w = int(.05 * SR); e = np.convolve(e, np.ones(w) / w, "same"); on = e > .02; ed = np.flatnonzero(np.diff(np.concatenate([[0], on.astype(int), [0]])))
        G += [gr[max(0, a - 1200):b + 2400] for a, b in ed.reshape(-1, 2) if .12 * SR < b - a < 1.3 * SR]
    print(len(G), "grunts", [round(len(x) / SR, 2) for x in G])
    q = lambda k, t, d=-7, r=1.0: put(G[k % len(G)], t, d, r)
    put(S("impact-medium-firm"), C["r_auction"] + .1, -5); q(0, C["r_auction"] + .75, -8)
    put(S("impact-medium-soft"), C["r_killed"], -5); q(1, C["r_killed"] + .05, -3, .8); q(2, C["r_worth"] + .35, -8, 1.25)
    q(3, C["r_shout"] + 1.5, -9, 1.1); put(S("pop-medium-bubble"), C["r_twenty"] - .1, -8); q(4, C["r_twenty"] + 1.0, -3, .85)
    put(S("whoosh-medium-medium"), tm["lines"][4]["start"] + .2, -8); q(5, tm["lines"][4]["start"] + .55, -4, 1.3); put(S("impact-light-firm"), C["r_twofive"], -7)
    for k in range(9): put(S("pop-small-in"), C["r_fingers"] - .3 + k * .08, -17, 1 + k * .07)
    put(S("impact-heavy-soft"), C["r_enough"], -4); put(S("pop-medium-in"), C["r_robe"] - .05, -11); put(S("pop-medium-bubble"), C["r_palace"] - .05, -11); put(S("shimmer-medium-bright"), C["r_whole"], -11)
    for k in range(4): put(S("impact-light-hard"), C["r_liked"] - .2 + k * .32, -14, .9 + .1 * k)
    q(1, C["r_liked"] + .9, -8, .75)
    for k in range(9): put(S("impact-medium-soft"), C["r_army"] - .4 + k * .27, -15, .8)
    for k in range(14): put(S("click-tap-firm"), tm["lines"][7]["start"] + k * .095, -17)
    put(S("impact-heavy-soft"), C["r_dead"], -5); q(2, C["r_dead"] + .7, -9, .7); put(S("impact-medium-firm"), C["r_again"] - .28, -6)
else:
    co = load(P + "/audio/coins.mp3"); st = [l["start"] - .1 for l in tm["lines"]]
    put(S("tone-ding-mid"), C["p_penny"], -8); put(S("impact-light-hard"), C["p_penny"], -12)
    def pour(t0, t1, d, o=0):
        x = np.concatenate([co[int(o * SR):int(4.6 * SR)]] * 3)[:int((t1 - t0) * SR)].copy(); f = int(.18 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]; put(x, t0, d)
    pour(st[1], st[3], -13); pour(st[3], C["p_heap"] + 1.6, -15, 1.0); put(S("impact-heavy-soft"), C["p_heap"] + .5, -9); put(S("impact-medium-soft"), C["p_eiffel"], -8); put(S("whoosh-slow-soft"), st[4] - .1, -14)
    for k in range(34): put(S("click-tap-firm"), st[6] + .2 + k * .19, -19, 1 + .004 * k)
    for k in range(6): put(S("impact-light-hard"), st[5] + .2 + k * .5, -21, 1.3)
    put(S("whoosh-slow-soft"), C["p_one"] - .5, -13)
mix /= max(1, np.abs(mix).max() / .98)
raw = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000", out], stdin=subprocess.PIPE); raw.communicate(mix.astype(np.float32).tobytes())
