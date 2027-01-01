"""One dollar a day in the S&P 500 for fifty years: the little man walks along the graph itself, built from stacks of coins. Blender as a Python module, free.
Usage: python scene.py OUT_DIR WIDTH SAMPLES [first last step | seconds,seconds,...]   Heights are to scale, from series.json (figures.py)."""
import os, sys
DH = HERE = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault("BUILD", "dollar1-q"); __file__ = os.path.join(HERE, "..", "wish", "scene.py")
w_ = open(__file__).read(); exec(w_[:w_.index("# ---------- the machine ----------")])
SER = json.load(open(os.path.join(DH, "series.json"))); VAL = [SER["%d-12" % y][1] for y in range(1977, 2027)]; TOP = VAL[-1]; PEAK, TROUGH = SER["2007-10"][1], SER["2009-03"][1]
ZH = 24.0; hz = lambda v: v / TOP * ZH; SX = .5; cx = lambda k: .25 + k * SX
town.hide_render = True
GOLDC = mat("goldc", (1, .58, .06), .30, .85); REDC = mat("redc", (.90, .05, .03), .35, .5)
for m in (GOLDC, REDC):      # the edges of stacked coins
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; ge = nt.nodes.new("ShaderNodeNewGeometry"); wv = nt.nodes.new("ShaderNodeTexWave"); wv.bands_direction = "Z"; wv.inputs["Scale"].default_value = 5.2; bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .55; bp.inputs["Distance"].default_value = .03
    nt.links.new(ge.outputs["Position"], wv.inputs["Vector"]); nt.links.new(wv.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
_bk = mat("sea", (0, 0, 0), 1); _b = _bk.node_tree.nodes["Principled BSDF"]; _b.inputs["Emission Color"].default_value = (*TEAL, 1); _b.inputs["Emission Strength"].default_value = 1; _b.inputs["Specular IOR Level"].default_value = 0; BACK = _bk      # the sea matches the sky exactly, so there's no line between them
land = group("land"); prim("plane", land, BACK, (0, 0, -.62), (900, 900, 1), size=2); prim("cylinder", land, WOOD, (12.5, 2, -.31), (23.5, 23.5, .28), radius=1, depth=2, vertices=160, smooth=False, bevel=.06); prim("cylinder", land, FELT, (12.5, 2, -.03), (23.2, 23.2, .03), radius=1, depth=2, vertices=160, smooth=False)
def cottage(c, x, y, k, m, r_=MRED):
    box(c, m, (x, y, .8 * k), (.95 * k, .8 * k, .8 * k), bevel=.06); prim("cone", c, r_, (x, y, 2.05 * k), (1, .9, 1), rot=(0, 0, math.pi / 4), radius1=1.62 * k, radius2=.02, depth=.95 * k, vertices=4, smooth=False); box(c, WOOD, (x, y - .82 * k, .42 * k), (.2 * k, .03, .42 * k), bevel=.03)
    for sx in (-1, 1): box(c, GLASS, (x + .55 * k * sx, y - .81 * k, .95 * k), (.2 * k, .02, .22 * k), bevel=.02)
for i in range(17):
    x = -7.5 + i * 2.5; cottage(land, x, 5.6 + 1.3 * (i % 3), 1.05 + .12 * (i % 2), [PINKW, CREAMW, MYEL][i % 3], [NAVY, MRED][i % 2]); k = .75 + .1 * (i % 3); rod(land, WOOD, (x + 1.3, 4.3, 0), (x + 1.3, 4.3, .8 * k), .09 * k, 12); ball(land, LEAF, (x + 1.3, 4.3, 1.35 * k), (.62 * k, .62 * k, .78 * k))

stack = group("stack"); cyl = bpy.data.meshes.new("cyl")
import bmesh
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=36, radius1=.245, radius2=.245, depth=1); bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, .5)); bm.to_mesh(cyl); cyl.materials.append(GOLDC)
for p_ in cyl.polygons: p_.use_smooth = len(p_.vertices) == 4
COL = []
for k in range(50):
    parts = []
    for y in (-.5, 0, .5):
        o = bpy.data.objects.new("s", cyl); stack.objects.link(o); o.location = (cx(k), y, 0); c_ = coin(stack, (cx(k), y, 0), .245, (0, 0, q.uniform(0, 6)), low=False, m=GOLDC); c_.material_slots[1].link = "OBJECT"; c_.material_slots[1].material = GOLDC; parts.append((o, c_))
    COL.append(parts)
def set_col(k, h, red=False):
    for o, c_ in COL[k]:
        o.hide_render = c_.hide_render = h <= .004; o.scale = (1, 1, max(.005, h)); c_.location.z = h - .012
        m = REDC if red else GOLDC
        for s_ in (o.material_slots[0], c_.material_slots[0], c_.material_slots[1]): 
            s_.link = "OBJECT"; 
            if s_.material != m: s_.material = m
yrs = group("yrs")
for y in (1977, 1986, 1996, 2006, 2016, 2026): box(yrs, PAPER_, (cx(y - 1977), -1.12, .17), (.46, .04, .17), bevel=.03); label(yrs, str(y), NAVY, .29, (cx(y - 1977), -1.165, .17), (math.radians(90), 0, 0), .008)

# ---------- him ----------
hman = group("hman"); HM = man(hman, 1.35); HH = 1.35 / 1.7
def pose(P, loc, yaw=0, arms=(.1, .1), fwd=(0, 0), hr=(0, 0, 0), gaze=(0, 0), mouth=(1, 1), roll=0): set_man(P, loc, yaw, arms, fwd, hr, gaze, mouth); P["e"].rotation_euler = (0, roll, yaw)
_b = src.index("BEARDM = mat("); exec(src[_b:src.index("def frame(t):", _b)])      # the beard from the penny Short: it shows the years
desk = group("desk"); CAL = bpy.data.objects.new("cal", None); desk.objects.link(CAL); CAL.location = (.56, .25, 0); CAL.rotation_euler = (0, 0, -.22); CAL.scale = (1.02,) * 3
box(desk, PAPER_, (0, 0, .95), (.78, .10, .80), CAL, bevel=.05); box(desk, MRED, (0, -.02, 1.60), (.80, .11, .22), CAL, bevel=.05); box(desk, WOOD, (0, .18, .35), (.55, .25, .35), CAL, bevel=.04)
for sx in (-1, 1): prim("torus", desk, IRON, (.4 * sx, -.02, 1.84), (1, 1, 1), rot=(0, math.pi / 2, 0), major_radius=.10, minor_radius=.025).parent = CAL
label(desk, "JANUARY", PAPER_, .24, (0, -.15, 1.60), (math.radians(90), 0, 0), .01).parent = CAL; YT = []
for y in range(1977, 2027): t_ = label(desk, str(y), NAVY, .56, (0, -.115, 1.0), (math.radians(90), 0, 0), .012); t_.parent = CAL; YT.append(t_)
label(desk, "1", MRED, .42, (0, -.115, .50), (math.radians(90), 0, 0), .012).parent = CAL
hc = group("hc"); HC = coin(hc, r=.34, m=mat("plaing", (1, .56, .05), .25, .9)); HC.material_slots[1].link = "OBJECT"; HC.material_slots[1].material = MRED
pile = group("pile"); PR = bpy.data.objects.new("pr", None); pile.objects.link(PR); PR.location = (-.15, -1.25, 0); HEAPG = mat("heapg", (.75, .36, .03), .45, .85, bump=.8, bscale=50); c_, cs_ = heap_mesh(pile, .95, .62, 900, .06, seed=4, front=True)
for o in [c_] + cs_: o.parent = PR; o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = HEAPG if o == c_ else GOLDC
fly = group("fly"); FLY = [(coin(fly, r=.075, low=True, m=GOLDC), q.random(), [q.uniform(-9, 9) for _ in range(3)], q.gauss(0, .2), q.gauss(0, .12)) for _ in range(46)]
divs = group("divs"); DV = [(coin(divs, r=.09, low=True, m=GOLDC), q.uniform(0, .9), q.uniform(-.5, .5), [q.uniform(-7, 7) for _ in range(3)], k) for k in range(36)]
sign = group("sign"); SG = bpy.data.objects.new("sg", None); sign.objects.link(SG); rod(sign, WOOD, (0, 0, -3), (0, 0, 1.25), .05).parent = SG; box(sign, LEAF, (0, -.03, 1.25), (.44, .05, .20), SG, bevel=.04); label(sign, "EXIT", PAPER_, .28, (0, -.09, 1.25), (math.radians(90), 0, 0), .01).parent = SG
ALL = [town, land, stack, yrs, hman, desk, hc, pile, fly, divs, sign]
def only(*c):
    for x in ALL + [REDS]: x.hide_render = x not in c

spring_ = lambda u: 0 if u <= 0 else 1 - math.exp(-9 * u) * math.cos(16 * u)
REDS = group("reds"); RD = []
for k in range(44, 50):
    for y in (-.5, 0, .5): o = bpy.data.objects.new("r", cyl); REDS.objects.link(o); o.location = (cx(k), y, hz(VAL[43])); o.scale = (1.03, 1.03, hz(VAL[k] - VAL[43]) + .03); o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = REDC
# ---------- the walk: which year he has reached at each moment ----------
S3, S4, S5, S6, S7, S8, S9 = ST[2:9]; T08 = S5 + .95; THIT = C["d_half"] + .05
KEY = [(S3, 1977.5), (C["d_nine"] - .1, 1986.5), (S4, 1986.5), (C["d_hund"] + .05, 2006.5), (S5, 2006.6), (T08, 2008.5), (C["d_keep"] + .1, 2008.5), (S7, 2010.5), (C["d_eight"] + .8, 2026.5), (99, 2026.5)]
def year(t):
    for (a, x), (b, y) in zip(KEY, KEY[1:]):
        if t < b: k = max(0, (t - a) / (b - a)); return x + (y - x) * (k ** 1.35 if a == S7 else k)
    return 2026.5
def height(k, t, yr):
    """How tall stack k (0 = 1977) stands at time t. Each one rises just before he gets there."""
    f = HEAD[k] = ease((yr + 1.4 - (1977 + k)) / .9); h = hz(VAL[k])
    if k > 31: f *= ease((t - C["d_keep"] - .0) / .5)
    if k == 31:      # 2008: up to the October 2007 peak, down to the March 2009 low, then the year-end figure
        if t < THIT: d = max(0, t - (THIT - .55)) / .55; return f * lerp(hz(PEAK), hz(TROUGH), d * d)
        return lerp(hz(TROUGH), hz(VAL[k]), ease((yr - 2009) / 1.0))
    return f * h
HEAD = {}
def money(t):      # the figure for the counter at the top, used by overlay.js through track.json
    yr = year(t); k = int(yr) - 1977; fr = yr - int(yr)
    if t >= T08 and t < C["d_keep"] + .1: d = min(1, max(0, t - (THIT - .55)) / .55); return lerp(PEAK, TROUGH, d * d)
    if yr >= 2026.45: return TOP
    a = VAL[k - 1] if k else 0
    if T08 - .9 < t < T08: return lerp(VAL[29], PEAK, (t - T08 + .9) / .9)
    return lerp(VAL[max(0, k - 1)] if fr < .5 else VAL[k], VAL[k], min(1, fr * 2)) if fr < .5 else VAL[k]
def first(u):      # u = 0 is the first picture and the last one
    for i, o in enumerate(YT): o.hide_render = i != 0
    grow_beard(0); pose(HM, (-.72, -.55, 0), .42, (.5, 2.3), (0, -.45), (math.radians(-3), 0, -.06), (.35, .75), (1.7, .9)); HC.location = (-.36, -1.0, 1.72); HC.rotation_euler = (math.radians(86), 0, .12)
    look((lerp(-.10, -.03, u), lerp(-5.75, -5.35, u), 1.42), (-.02, 0, lerp(1.02, 1.05, u)), 38, (-.5, -.6, 1.2), 3.2)

def frame(t):
    v = math.floor(t * 12 + 1e-6) / 12; i = max(k for k, s in enumerate(ST) if t >= s - 1e-6); u = t - ST[i]; uv = max(0, v - ST[i]); sunlight(-34, 44, 3.6, sky=.62)
    if i in (0, 8):
        only(land, hman, desk, hc)
        if i == 0:
            first(ease(t / 5)); w1 = math.sin(v * 4) * min(1, v * 2); HM["head"].rotation_euler[2] += .07 * w1; HC.rotation_euler[2] += .5 * math.sin(t * 2.4); HC.location.z += .03 * math.sin(t * 4.8)
            look2 = ease((v - C["d_dollar"]) / .3) * ease((C["d_fifty"] - v) / .3)
            for sx, o in zip((-1, 1), HM["eyes"]): o.location[0] += .03 * look2
        else: first(0); k = ease(u / 1.0); HC.location.z += 2.2 * (1 - k); HC.rotation_euler[2] += 6 * (1 - k)
    elif i == 1:                                     # a coin a day, every day
        only(land, hman, desk, pile, fly); grow_beard(0); g = min(1, uv / (C["d_in"] + .35 - ST[1])); n = min(49, int(g * 50))
        for j, o in enumerate(YT): o.hide_render = j != n
        s_ = .12 + .88 * g ** .5; PR.scale = (s_, s_, s_ * .95); arm = .35 * math.sin(v * 24) * (g < 1); pose(HM, (-.98, -.55, 0), .75, (.35, .45), (-.3, -1.5 + arm), (math.radians(4), 0, 0), (.3, -.5), (1.3, .5))
        for o, ph, sp, ox, oy in FLY: k = (ph + u * 1.9) % 1; o.hide_render = g >= 1 and k < .5; o.location = (lerp(-.66, -.15 + ox, k), lerp(-.95, -1.25 + oy, k), lerp(1.0, .45 * s_, k) + 1.5 * k * (1 - k)); o.rotation_euler = [a * k for a in sp]
        look((lerp(-.03, .05, u / 4), lerp(-5.9, -5.5, u / 4), 1.5), (-.08, 0, 1.0), 38, (-.3, -.8, 1), 3.2)
    elif i < 7:                                      # he walks along the graph
        yr = year(t); yv = year(v); only(land, stack, yrs, hman, *([divs] if C["d_div"] - .7 < t < S7 + .6 else []), *([sign] if THIT + .3 < t < S7 - .2 else []))
        for k in range(50): set_col(k, height(k, t, yr))
        k0 = int(yv) - 1977; fr = yv - int(yv); k1 = min(49, k0 + 1); a, b = height(k0, t, yr), height(k1, t, yr); mv = abs(year(v + .05) - year(v - .05)) > .01
        hop = ease((fr - .55) / .45) if mv else 0; z = lerp(a, b, hop) + (.16 * math.sin(hop * math.pi) if mv else 0); x = (yv - 1977) * SX; fast = i == 6
        g = (yr - 1977) / 49; grow_beard(max(0, (g - .12) / .88)); ph = v * (15 if not fast else 24)
        fall = t - (THIT - .55)
        if mv: pose(HM, (x, -.38, z), 1.02, (.3, .3), (.7 * math.sin(ph), -.7 * math.sin(ph)), (math.radians(-4 if not fast else -16), .05 * math.sin(ph), -.35), (-.2, .3 if not fast else .9), (1.3 if not fast else 2.1, .5 if not fast else 1.6), roll=.05 * math.sin(ph))
        elif i == 2: s_ = ease((v - C["d_nine"] - .15) / .3); pose(HM, (x, -.38, z), lerp(1.02, .35, s_), (lerp(.3, 1.15, s_ * (v > C["d_feel"] - .5)),) * 2, (0, 0), (math.radians(lerp(0, 18 if v < C["d_feel"] - .5 else -2, s_)), 0, 0), (0, -.9 if v < C["d_feel"] - .5 else .1), (1.5, .25))
        elif i == 6: pose(HM, (x, -.38, z + .14 * abs(math.sin(v * 8))), .35, (2.5, 2.5), (0, 0), (math.radians(-8), 0, 0), (0, .2), (2.2, 1.6))
        elif i == 3: pose(HM, (x, -.38, z + .12 * abs(math.sin(uv * 8))), .5, (2.5, 2.5), (0, 0), (math.radians(-8), 0, 0), (0, .4), (2.2, 1.6))
        elif i == 4 and fall < 0: pose(HM, (x, -.38, z), .6, (.5, .5), (0, 0), (math.radians(12), 0, .1 * math.sin(v * 16)), (0, -.8), (1.2, .9))
        elif i == 4 or v < S6 + .2: pose(HM, (x, -.38, z + (.25 * max(0, 1 - abs(fall - .3) / .3))), .45, (2.6, 2.6) if fall < .6 else (.5, .5), (0, 0), (math.radians(-10 if fall < .6 else 10), 0, .2 * math.sin(v * 15) * (fall < .7)), (0, .8 if fall < .6 else -.3), (1.9, 2.3) if fall < .6 else (1.5, .35), roll=.15 * math.sin(v * 14) * (fall < .6))
        else: pose(HM, (x, -.38, z), lerp(.45, .95, ease((v - S6 - .1) / .3)), (.4, .4), (0, 0), (math.radians(4), 0, 0), (.5, .1), (.9, .4))
        SG.location = (cx(31) + 1.0, 0, hz(TROUGH) - .1 - 3.4 * (1 - spring_(t - THIT - .45)) - 4 * ease((t - C["d_keep"] + .1) / .35)); SG.scale = (1, 1, 1)
        kd = t - (C["d_div"] - .6)
        for o, dx, dy, sp, n in DV:
            kk = kd * 1.25 - n * .028; o.hide_render = not 0 < kk < 1; kx = (yr - 1977) * SX + dx - .2; o.location = (kx, dy, z + .1 + 2.6 * kk * (1 - kk)); o.rotation_euler = [s_ * kk for s_ in sp]
        cz = CAMZ(t); dist = lerp(5.6, 9.0, ease((t - S7) / (C["d_eight"] - S7))) if i == 6 else lerp(4.9, 5.6, ease((t - S3) / 6)); xs = (yr - 1977) * SX; sh = .07 * math.exp(-7 * (t - THIT)) * math.sin((t - THIT) * 60) if t > THIT else 0
        look((xs + .9, -dist, cz + 1.25 + sh), (xs + .05, 0, cz + .62 + sh), 38)
    else:                                            # step back and see the whole fifty years
        red = t > C["d_more"] - .1; only(land, stack, yrs, hman, *([REDS] if red else []))
        for k in range(50): set_col(k, hz(VAL[k]))
        grow_beard(1); pose(HM, (24.75, -.2, ZH + .06 * abs(math.sin(v * 9))), .3, (2.5, 2.2 + .3 * math.sin(v * 9)), (0, 0), (0, 0, 0), (0, 0), (2, 1.4)); HM["e"].scale = (HH * lerp(1, 1.9, ease(u / 1.4)),) * 3
        e = ease(u / 1.5); p0 = Vector((24.75 + .9, -9.0, ZH + 1.25)); t0_ = Vector((24.8, 0, ZH + .62)); p1 = Vector((11.5, -55, 15.5)); t1 = Vector((12.9, 0, 11.6)); e2 = e * e * (3 - 2 * e) * .5 + e * .5; look(p0.lerp(p1, e2), t0_.lerp(t1, e2), 38)
    if i != 7: HM["e"].scale = (HH,) * 3
_cz = {}
def CAMZ(t):      # the camera follows his height, a little behind him
    if not _cz:
        z = None
        for f in range(int(S3 * FPS) - 2, int(S8 * FPS) + 3):
            tt = f / FPS; yr = year(tt); k = min(49, int(yr) - 1977); h = lerp(height(k, tt, yr), height(min(49, k + 1), tt, yr), ease((yr - int(yr) - .3) / .7)); z = h if z is None else z + (h - z) * (.22 if tt < S7 else .34); _cz[f] = z
    return _cz[max(min(_cz), min(max(_cz), round(t * FPS)))]
json.dump({"money": [round(money(f / FPS)) for f in range(round(DUR * FPS) + 1)], "year": [round(year(f / FPS) - .0, 2) for f in range(round(DUR * FPS) + 1)], "marks": {"S3": S3, "S8": S8, "S9": S9}}, open(os.path.join(DH, "track.json"), "w"))
exec(w_[w_.index('print("SETUP"'):])
