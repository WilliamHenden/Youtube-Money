"""One dollar a day, draft 2: the little man takes his dollar to a tiny bank, and the bank grows into a skyscraper. Blender as a Python module, free.
Usage: python scene2.py OUT_DIR WIDTH SAMPLES [first last step | seconds,seconds,...]
One floor is $9,000, so the building is the graph, to scale, month by month (series.json, from figures.py). Also writes track2.js for the counter."""
import os, sys
DH = HERE = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault("BUILD", "dollar2-q"); __file__ = os.path.join(HERE, "..", "wish", "scene.py")
w_ = open(__file__).read(); exec(w_[:w_.index("# ---------- the machine ----------")])
import bmesh
SER = json.load(open(os.path.join(DH, "series.json"))); MON = [SER[k][1] for k in sorted(SER)]; PAID = SER["2026-12"][0]; V2020 = SER["2020-12"][1]; TOP = MON[-1]
FLOOR, FH, BH, BX, BY = 9000.0, .32, .62, .74, .30
town.hide_render = True
spring_ = lambda u, k=9, w=16: 0 if u <= 0 else 1 - math.exp(-k * u) * math.cos(w * u)
pulse = lambda u, d=.22: math.sin(min(1, max(0, u / d)) * math.pi)

# ---------- the town ----------
GOLDC = mat("goldc", (1, .58, .06), .30, .85); nt = GOLDC.node_tree; b = nt.nodes["Principled BSDF"]; ge = nt.nodes.new("ShaderNodeNewGeometry"); wv = nt.nodes.new("ShaderNodeTexWave"); wv.bands_direction = "Z"; wv.inputs["Scale"].default_value = 5.2; bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .55; bp.inputs["Distance"].default_value = .03
nt.links.new(ge.outputs["Position"], wv.inputs["Vector"]); nt.links.new(wv.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
SEA = mat("sea", (0, 0, 0), 1); _b = SEA.node_tree.nodes["Principled BSDF"]; _b.inputs["Emission Color"].default_value = (*TEAL, 1); _b.inputs["Emission Strength"].default_value = 1; _b.inputs["Specular IOR Level"].default_value = 0
ROADM = clay(mat("roadm", (.50, .46, .44), .9)); STONE = clay(mat("stone", (.97, .94, .86), .7), .12); BGOLD = clay(mat("bgold", (1, .60, .04), .42), .12); REDF = clay(mat("redf", (.90, .05, .03), .4), .12); DARK = clay(mat("storm", (.10, .11, .15), .9)); CLOUDM = clay(mat("cloudm", (.97, .97, .98), .9)); BOLTM = mat("boltm", (1, .85, .10), .4, emit=2.5)
land = group("land"); prim("plane", land, SEA, (0, 0, -.62), (900, 900, 1), size=2); prim("cylinder", land, WOOD, (.5, 5, -.31), (13.5, 13.5, .28), radius=1, depth=2, vertices=160, smooth=False, bevel=.06); prim("cylinder", land, FELT, (.5, 5, -.03), (13.3, 13.3, .03), radius=1, depth=2, vertices=160, smooth=False)
box(land, ROADM, (.5, -1.0, .0), (11.4, .62, .012), bevel=.01)
for k in range(24): box(land, PAPER_, (-10.4 + k * .95, -1.0, .014), (.20, .035, .004), bevel=0)
for i in range(13):
    x = -9.6 + i * 1.75 + (.9 if i > 5 else 0); cottage(land, x, 4.4 + 1.5 * (i % 3), 1.0 + .14 * (i % 2), [PINKW, CREAMW, MYEL][i % 3], [NAVY, MRED][i % 2])
HAIR = []      # the tree right behind his head in the close shots: moved aside there, or it looks like green hair
for i in range(11):
    x = -8.4 + i * 1.7; n0 = set(land.objects); ctree(land, x, 3.0 + .5 * (i % 2), .72 + .1 * (i % 3))
    if i == 4: HAIR = [(o_, o_.location.x) for o_ in land.objects if o_ not in n0 and o_.parent is None]
SEASON = [(.06, .34, .05), (.90, .30, .03), (.90, .93, .97), (.95, .42, .55)]; LB = LEAF.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
def season(k):
    c = SEASON[k % 4]; LB.default_value = (*c, 1)
    for l in list(LB.links): LEAF.node_tree.links.remove(l)

# ---------- the bank ----------
def boxes(name, parts, mats):
    me = bpy.data.meshes.new(name); vs, fs, mi = [], [], []
    for (x, y, z), (hx, hy, hz), m in parts:
        n0 = len(vs); vs += [(x + a * hx, y + b_ * hy, z + c_ * hz) for a in (-1, 1) for b_ in (-1, 1) for c_ in (-1, 1)]; fs += [tuple(n0 + i for i in f_) for f_ in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]; mi += [m] * 6
    me.from_pydata(vs, [], fs)
    for m in mats: me.materials.append(m)
    for p_, i_ in zip(me.polygons, mi): p_.material_index = i_
    me.update(); return me
W, D = .80, .58; parts = [((0, 0, (FH - .05) / 2), (W, D, (FH - .05) / 2), 0), ((0, 0, FH - .025), (W + .045, D + .045, .025), 2)]
for x in (-.58, -.195, .195, .58): parts += [((x, -D, .14), (.125, .012, .092), 2), ((x, -D, .14), (.098, .022, .066), 1)]
for s_ in (-1, 1):
    for y in (-.3, .05, .38): parts += [((s_ * W, y, .14), (.012, .11, .092), 2), ((s_ * W, y, .14), (.022, .085, .066), 1)]
FLM = boxes("floor", parts, [BGOLD, NAVY, STONE]); bank = group("bank"); NF = 96; FLO = []
def floorobj(c):
    o = bpy.data.objects.new("fl", FLM); c.objects.link(o); md = o.modifiers.new("b", "BEVEL"); md.width = .010; md.segments = 2; md.limit_method = "ANGLE"; o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = BGOLD; return o
for k in range(NF): FLO.append(floorobj(bank))
BE = bpy.data.objects.new("be", None); bank.objects.link(BE); BE.location = (BX, BY, 0)
box(bank, STONE, (0, 0, .05), (1.02, .86, .05), BE, bevel=.03); box(bank, STONE, (0, 0, BH / 2 + .03), (.90, .68, BH / 2 - .03), BE, bevel=.03)
for sx in (-.76, -.46, .46, .76): rod(bank, PAPER_, (sx, -.74, .10), (sx, -.74, BH - .06), .065, 24).parent = BE
box(bank, STONE, (0, -.05, BH - .03), (.94, .77, .035), BE, bevel=.02); box(bank, BRASS, (0, -.69, .33), (.32, .03, .15), BE, bevel=.03); SLOT = box(bank, BLACK, (0, -.72, .33), (.25, .02, .06), BE, bevel=.015)
RF = bpy.data.objects.new("roof", None); bank.objects.link(RF); box(bank, STONE, (0, 0, .04), (.93, .72, .04), RF, bevel=.02)
def prism(c, m, w_2, h, y0, y1, par, z=0):
    me = bpy.data.meshes.new("pr"); me.from_pydata([(-w_2, y0, z), (w_2, y0, z), (0, y0, z + h), (-w_2, y1, z), (w_2, y1, z), (0, y1, z + h)], [], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]); me.materials.append(m); o = bpy.data.objects.new("pr", me); c.objects.link(o); o.parent = par; md = o.modifiers.new("b", "BEVEL"); md.width = .03; md.segments = 3; return o
prism(bank, MRED, .97, .62, -.74, .74, RF, .08); prism(bank, STONE, .78, .47, -.77, -.70, RF, .12); label(bank, "BANK", NAVY, .255, (0, -.80, .255), (math.radians(90), 0, 0), .015).parent = RF
rod(bank, PAPER_, (0, 0, .65), (0, 0, 1.25), .028, 12).parent = RF; ball(bank, GOLD, (0, 0, 1.28), (.055,) * 3, RF); FLG = bpy.data.objects.new("flg", None); bank.objects.link(FLG); FLG.parent = RF; FLG.location = (0, 0, 1.10); box(bank, MRED, (.27, 0, 0), (.25, .012, .14), FLG, bevel=.01)
def set_bank(F, sq=0, slot=.06, redto=None, roofz=None, flagt=0, rrot=0):
    """F floors tall. New floors push up out of the bottom, so the whole building is always moving while it grows. redto: floors above this many are red."""
    zt = BH + F * FH
    for j, o in enumerate(FLO):
        z = zt - (j + 1) * FH; o.hide_render = z < .02 or (z < BH - FH); o.location = (BX, BY, z); m = REDF if redto is not None and (z + FH * .5 - BH) / FH > redto else BGOLD
        if o.material_slots[0].material != m: o.material_slots[0].material = m
    BE.scale = (1 + sq, 1 + sq, 1 - sq); RF.location = (BX, BY, (zt if roofz is None else roofz) - sq * BH); RF.rotation_euler = (0, rrot, 0); RF.scale = (1 + sq * .7, 1 + sq * .7, 1 - sq * .5); FLG.rotation_euler = (0, 0, .5 * math.sin(flagt * 9)); SLOT.scale = (.25, .02, slot)

# ---------- him, with legs that run ----------
hman = group("hman"); HM = man(hman, 1.35); HH = 1.35 / 1.7; HIP = []
_kids = [o for o in hman.objects if o.parent == HM["e"] and o.data]; LEGS = [o for o in _kids if o.material_slots and o.material_slots[0].material == INK]
for sx, pair in zip((-1, 1), (LEGS[:2], LEGS[2:4])):
    h = bpy.data.objects.new("hip", None); hman.objects.link(h); h.parent = HM["e"]; h.location = (.085 * sx, 0, .44); HIP.append(h)
    for o in pair: o.parent = h; o.location = Vector(o.location) - Vector(h.location)
def pose(P, loc, yaw=0, arms=(.1, .1), fwd=(0, 0), hr=(0, 0, 0), gaze=(0, 0), mouth=(1, 1), roll=0, legs=(0, 0), lean=0):
    set_man(P, loc, yaw, arms, fwd, hr, gaze, mouth); P["e"].rotation_mode = "ZYX"; P["e"].rotation_euler = (lean, roll, yaw)
    for h, a in zip(HIP, legs): h.rotation_euler = (a, 0, 0)
_s = src.index("BEARDM = mat("); exec(src[_s:src.index("def frame(t):", _s)])
def run(x, y, yaw, ph, k=1, gaze=(0, 0), mouth=(1.4, .8), carry=False):
    s_ = math.sin(ph); pose(HM, (x, y, .11 * abs(math.cos(ph)) * k), yaw, (.25, .25) if not carry else (.25, 2.6), (1.0 * s_ * k, -1.0 * s_ * k if not carry else -.4), (math.radians(-4), 0, .05 * s_), gaze, mouth, roll=0, legs=(-.95 * s_ * k, .95 * s_ * k), lean=.16 * k)
hc = group("hc"); HC = coin(hc, r=.36, m=mat("plaing", (1, .56, .05), .25, .9)); HC.material_slots[1].link = "OBJECT"; HC.material_slots[1].material = MRED
board = group("board"); BD = bpy.data.objects.new("bd", None); board.objects.link(BD); box(board, MRED, (0, 0, .105), (.36, .115, .018), BD, bevel=.018)
for sx in (-1, 1):
    box(board, MRED, (.41 * sx, 0, .135), (.085, .113, .016), BD, (0, -.5 * sx, 0), .016)
    for y in (-.085, .085): ball(board, CREAMW, (.24 * sx, y, .045), (.045, .028, .045), BD)
scoot = group("scoot"); SC = bpy.data.objects.new("sc", None); scoot.objects.link(SC)      # a mobility scooter, built facing -y like him
box(scoot, MRED, (0, .02, .15), (.20, .46, .05), SC, bevel=.04); box(scoot, MRED, (0, .30, .28), (.17, .17, .11), SC, bevel=.06); box(scoot, INK, (0, .24, .41), (.19, .17, .04), SC, bevel=.035); box(scoot, INK, (0, .42, .62), (.19, .045, .20), SC, (-.12, 0, 0), .04)
rod(scoot, IRON, (0, -.40, .18), (0, -.27, .74), .032, 12).parent = SC; rod(scoot, INK, (-.2, -.27, .74), (.2, -.27, .74), .03, 12).parent = SC; box(scoot, WOOD, (0, -.50, .56), (.15, .11, .09), SC, bevel=.03); WH = []
for sx, y in ((-1, -.34), (1, -.34), (-1, .32), (1, .32)): o = prim("cylinder", scoot, INK, (.20 * sx, y, .10), (.10, .10, .035), rot=(0, math.pi / 2, 0), radius=1, depth=2, vertices=28, bevel=.02); o.parent = SC; ball(scoot, SILV, (.235 * sx, y, .10), (.015, .05, .05), SC)
rod(scoot, IRON, (.16, .42, .3), (.16, .42, 1.35), .012, 8).parent = SC; SF = box(scoot, MYEL, (.16, .53, 1.25), (.01, .12, .075), SC, bevel=.005)
stick = group("stick"); SK = bpy.data.objects.new("sk", None); stick.objects.link(SK); rod(stick, WOOD, (0, 0, .05), (0, 0, -.62), .024, 12).parent = SK; box(stick, WOOD, (.09, 0, -.62), (.12, .035, .04), SK, bevel=.02)
brolly = group("brolly"); UM = bpy.data.objects.new("um", None); brolly.objects.link(UM); rod(brolly, WOOD, (0, 0, -.1), (0, 0, .78), .02, 10).parent = UM
_bm = bmesh.new(); bmesh.ops.create_uvsphere(_bm, u_segments=16, v_segments=16, radius=1); bmesh.ops.bisect_plane(_bm, geom=_bm.verts[:] + _bm.edges[:] + _bm.faces[:], plane_co=(0, 0, .25), plane_no=(0, 0, -1), clear_outer=True); _me = bpy.data.meshes.new("dome"); _bm.to_mesh(_me); _me.materials.append(MYEL); _me.materials.append(MRED)
for p_ in _me.polygons: p_.material_index = int((math.atan2(p_.center.y, p_.center.x) / math.tau * 8) % 8) % 2
DOME = bpy.data.objects.new("dome", _me); brolly.objects.link(DOME); DOME.parent = UM; md = DOME.modifiers.new("s", "SOLIDIFY"); md.thickness = .03

# ---------- what you paid in, coins, weather ----------
paid = group("paid"); PC = prim("cylinder", paid, GOLDC, (-.66, .62, 0), (.27, .27, 1), radius=1, depth=1, vertices=48, smooth=True); PT = coin(paid, r=.27, m=GOLDC); PT.material_slots[1].link = "OBJECT"; PT.material_slots[1].material = GOLDC; PH_ = PAID / FLOOR * FH * 1.0
def set_paid(k, pop=0): h = max(.01, PH_ * k); PC.scale = (.27 * (1 + pop), .27 * (1 + pop), h); PC.location = (-.66, .62, h / 2 + .01); PT.location = (-.66, .62, h); PT.scale = (.27 * (1 + pop),) * 3
bits = group("bits"); BT = [(coin(bits, r=q.uniform(.07, .10), low=True, m=GOLDC), q.random(), q.gauss(0, 1), q.gauss(0, 1), [q.uniform(-9, 9) for _ in range(3)]) for _ in range(54)]
def burst(u, loc, n=54, up=3.4, out=1.5):
    for i, (o, a, dx, dy, sp) in enumerate(BT):
        k = u - a * .25; z = loc[2] + up * (.6 + .6 * a) * k - 4.2 * k * k; o.hide_render = k < 0 or i >= n or k > 1.6; o.scale = (.085,) * 3; o.location = (loc[0] + dx * out * k, loc[1] - .2 + dy * out * .6 * k - .3 * k, z); o.rotation_euler = [s_ * k for s_ in sp]
def nobits():
    for r_ in BT: r_[0].hide_render = True
def puff(c, m, par, s=1, seed=1):
    r_ = random.Random(seed)
    for x, z, k in ((-.9, 0, .5), (-.35, .18, .68), (.35, .22, .74), (.95, .0, .52), (0, -.12, .6), (.55, -.15, .5), (-.55, -.15, .48)): ball(c, m, (x * s, r_.uniform(-.15, .15) * s, z * s), (k * s, k * s * .8, k * s * .78), par)
storm = group("storm"); STM = bpy.data.objects.new("stm", None); storm.objects.link(STM); puff(storm, DARK, STM, 1.15); bolt = group("bolt"); BO = flat(bolt, [(-.10, 0), (.28, 0), (.10, -.62), (.34, -.62), (-.22, -1.75), (-.02, -.86), (-.26, -.86)], BOLTM, 0, .06); BO.rotation_euler = (math.radians(90), 0, 0)
deb = group("deb"); DB = [];
for k in range(7): DB.append((floorobj(deb), (-1) ** k * q.uniform(2.3, 3.2) * (1 if k % 2 else .7), q.uniform(-.5, .9), q.uniform(.4, 2.2), [q.uniform(-4, 4) for _ in range(3)], k))
dust = group("dust"); DUSTM = clay(mat("dustm", (.90, .80, .60), 1)); DS = [(ball(dust, DUSTM, (0, 0, 0), (.1,) * 3), q.uniform(-1.9, 1.9), q.uniform(-1.3, -.2), q.uniform(.16, .4), q.uniform(0, .5)) for _ in range(20)]
sky = group("sky"); ZT = BH + TOP / FLOOR * FH
for k in range(17): e_ = bpy.data.objects.new("cl", None); sky.objects.link(e_); e_.location = ((-1) ** k * q.uniform(1.9, 3.1), q.choice((1.6, 1.9, 2.8, 4.0)), 7.5 + k * (ZT - 8.5) / 17); puff(sky, CLOUDM, e_, q.uniform(.42, .8), k)
PLN = bpy.data.objects.new("pl", None); sky.objects.link(PLN); ball(sky, PAPER_, (0, 0, 0), (.62, .15, .15), PLN); box(sky, MRED, (.02, 0, 0), (.15, .75, .02), PLN, bevel=.015); box(sky, MRED, (-.52, 0, .14), (.09, .02, .15), PLN, bevel=.015); box(sky, MRED, (-.52, 0, .02), (.08, .25, .015), PLN, bevel=.01)
ALL = [town, land, bank, hman, hc, board, scoot, stick, brolly, paid, bits, storm, bolt, deb, dust, sky]
def only(*c):
    for x in ALL: x.hide_render = x not in c

# ---------- the money at each moment ----------
S2, S3, S4, S5, S6, S7, S8 = ST[1:8]; TIN = C["e_fifty"] - .08; HIT = C["e_half"] + .02; TEND = C["e_eight"] + .75; TR = DUR - .62
KEY = [(0, 1977.0), (S3, 1977.0), (C["e_nine"] - .02, 1986.999999), (S4, 1986.999999), (C["e_hund"] - .05, 2006.84), (C["e_08"], 2007.8334), (HIT, 2007.8334), (HIT + .38, 2009.2501), (C["e_keep"], 2009.2501), (S7, 2011.5), (TEND, 2026.999999), (TR, 2026.999999), (TR + .46, 1977.0), (99, 1977.0)]
def year(t):
    for (a, x), (b_, y) in zip(KEY, KEY[1:]):
        if t < b_: k = max(0, (t - a) / (b_ - a)); return x + (y - x) * (k ** .9 if a == S7 else k)
    return 1977.0
def worth(t): y = year(t); m = min(len(MON) - 1, max(0, (y - 1977) * 12 - 1)); i = int(m); return MON[0] * max(0, y - 1977) * 12 if y < 1977 + 1 / 12 else lerp(MON[i], MON[min(len(MON) - 1, i + 1)], m - i)
Fl = lambda t: worth(t) / FLOOR
TRK = dict(money=[round(worth(f / FPS)) for f in range(round(DUR * FPS) + 1)], year=[round(year(f / FPS) - .001, 3) for f in range(round(DUR * FPS) + 1)], paid=PAID, v2020=V2020, top=TOP, S=ST, HIT=HIT, TR=TR, TEND=TEND)
open(os.path.join(DH, "track2.js"), "w").write("window.TRACK2 = " + json.dumps(TRK) + ";\n")

CAM1 = ((-.02, -6.35, 1.55), (-.02, 0, 1.06))
def first(z=0, spin=0):      # the first picture, and the last one
    season(0); grow_beard(0); pose(HM, (-.80, -.62, 0), .40, (.45, 2.35), (0, -.45), (math.radians(-4), 0, -.06), (.3, .8), (1.9, 1.2)); HC.location = (-.34, -1.0, 1.61 + z); HC.rotation_euler = (math.radians(86) + spin, 0, .12); HC.scale = (.36,) * 3
def slot_xyz(): return (BX - .02, BY - .80, .33)

def frame(t):
    v = math.floor(t * 12 + 1e-6) / 12; i = max(k for k, s in enumerate(ST) if t >= s - 1e-6); u = t - ST[i]; uv = max(0, v - ST[i]); sunlight(-34, 44, 3.6, sky=.62); season(0); HM["e"].scale = (HH,) * 3
    if t >= TR:                                      # fifty years run backwards, and he's young again with his first dollar
        only(land, bank, hman, hc); k = (t - TR) / .46; F = 30 * (1 - min(1, k)) ** 1.3; first(.5 * max(0, 1 - (t - TR) / .5), 9 * max(0, 1 - (t - TR) / .5)); set_bank(F, .16 * pulse(t - TR - .44, .13), flagt=t - DUR); look(*CAM1, 38)
    for o_, x_ in HAIR: o_.location.x = x_ - (.95 if t < TR and (i in (2, 5) or (i == 4 and t < C["e_08"] + .12)) else 0)
    if t >= TR: pass
    elif i == 0:                                     # a dollar for a very small bank
        only(land, bank, hman, hc); tc = C["e_dollar"]; toss = max(0, min(1, (t - .22) / (tc - .22))); go = ease((t - C["e_in"] + .1) / 1.0); first(1.15 * 4 * toss * (1 - toss), toss * math.tau * 2); x1, y1 = BX - .78, -1.02
        if tc < t <= C["e_in"] - .1: bo = .09 * abs(math.sin((v - tc) * 11)) * min(1, (t - tc) * 6); HM["e"].location.z += bo; HC.location.z += bo; HC.rotation_euler.z += math.tau * ease((t - tc) / (C["e_in"] - .12 - tc)); HM["e"].rotation_euler.y = .07 * math.sin((v - tc) * 11)
        if t > C["e_in"] - .1:
            x = lerp(-.80, x1, go); y = lerp(-.62, y1, go); ph = (v - C["e_in"]) * 15; run(x, y, lerp(.5, 1.15, go), ph, .8 * (go < .97), (.5, .2), (1.6, 1), carry=True); put_ = ease((t - TIN + .55) / .5)
            sx, sy, sz = slot_xyz(); hx, hy, hz_ = x + lerp(.46, .36, go), y - lerp(.38, .30, go), lerp(1.61, 1.68, go) + .11 * abs(math.cos(ph)) * (go < .97); HC.location = (lerp(hx, sx, put_), lerp(hy, sy - .16, put_), lerp(hz_, sz, put_) + .25 * pulse(put_, 1)); HC.rotation_euler = (math.radians(86), math.tau * put_, lerp(.5, .12, put_)); inn = ease((t - TIN) / .16); HC.scale = (.36 * lerp(1, .62, put_),) * 3; HC.location.y += .55 * inn
            if put_ > 0: a_ = ease(put_); HM["arms"][1].rotation_euler = (-1.5 * a_ - .4 * (1 - a_), lerp(2.6, .5, a_) * (-1 if HM["arms"][1].rotation_euler[1] < 0 else 1), 0)
            if t > TIN + .1: hc.hide_render = True
            if t > TIN + .25: pose(HM, (x1, y1, .10 * abs(math.sin((v - TIN) * 8)) * math.exp(-1.5 * (v - TIN))), .25, (.5, .5), (-.3, -.3), (math.radians(-4), 0, .05), (.5, .1), (2.3, .7))
            if t > C["e_fifty"] + .22:      # fifty years, in half a second
                gb = ease((t - C["e_fifty"] - .22) / .42); grow_beard(gb); pose(HM, (x1, y1, .16 * pulse(t - C["e_fifty"] - .22, .4)), .25, (lerp(.5, 1.5, gb), lerp(.5, 1.5, gb)), (-.5 * gb, -.5 * gb), (math.radians(lerp(-4, 9, gb)), .05 * math.sin(v * 12), .05), (.1, -.9 * gb), (1.3, lerp(.7, 2.0, gb)))
        g_ = t - TIN - .1; set_bank(.03, .24 * math.exp(-5 * g_) * math.sin(g_ * 20) if g_ > 0 else 0, .06 + .10 * pulse(t - TIN + .3, .5), flagt=t); e = ease(t / 4.5); look((-.02 + .10 * e, lerp(-6.35, -5.75, e), 1.55), (-.02 + .08 * e, 0, lerp(1.06, 1.0, e)), 38)
    elif i == 1:                                     # every day, rain or shine
        only(land, bank, hman, paid, bits, hc); nobits(); TS = [0, .62, 1.10, 1.50, 1.84, 2.17, 2.50, 2.83, 9]; n = max(k for k, s in enumerate(TS) if u >= s); k = (u - TS[n]) / (TS[n + 1] - TS[n]) if n < 7 else 0; kk = math.sin(min(1, k) * math.pi) ** .8; season(n); far = -2.35; x = lerp(far, BX - .82, kk); right = k < .5
        run(x, -1.02, 1.25 if right else -1.25, v * 24, 1, (.3, 0), (1.3, .6 + .6 * (n % 2)), carry=right); hc.hide_render = not right; HC.location = (x + .2, -1.1, 1.62); HC.rotation_euler = (math.radians(86), 0, .5); HC.scale = (.25,) * 3; g = min(1, u / (C["e_save"] + .25 - S2)); pp = .10 * pulse(u - TS[n] - .5 * (TS[min(7, n) + 1] - TS[n] if n < 7 else 1), .14)
        set_paid(min(1, (n + (k > .5)) / 7 if g < 1 else 1), pp); set_bank(.03, .10 * pulse(u - TS[n] - .5 * (TS[n + 1] - TS[n] if n < 7 else 9), .16), .06 + .08 * (right and k > .3), flagt=t)
        if n >= 7: hman.hide_render = True
        grow_beard(0); look((.08, -5.75 - .25 * ease(u / 2), 1.55), (.06, 0, 1.0), 38)
    elif i == 2:                                     # ten years later he has one floor, and he isn't impressed
        only(land, bank, hman, board, *([paid] if u < .22 else [])); set_paid(max(.01, 1 - u / .22)); k = ease(u / .75); x = lerp(-2.5, -.72, k); grow_beard(.14); F = Fl(t); g_ = t - C["e_nine"] + .06; look_ = ease((v - C["e_nine"] + .25) / .2); sh = ease((v - C["e_nine"] - .28) / .18)
        BD.location = (x, -1.02, 0); BD.rotation_euler = (0, 0, .25 * (1 - k)); pose(HM, (x, -1.02, .11), lerp(1.15, .30, ease((uv - .6) / .3)), (lerp(1.2, .55, k) + .5 * sh, lerp(1.2, .55, k) + .5 * sh), (-.9 * sh, -.9 * sh), (math.radians(lerp(0, -9, look_ * (1 - sh))), .10 * sh, lerp(0, .25, look_ * (1 - sh))), (lerp(.2, .8, look_) * (1 - sh), lerp(0, .6, look_) * (1 - sh)), (1.0, .5) if sh < .5 else (1.7, .22), roll=.16 * (1 - k), legs=(-.25, .25) if k < .9 else (0, 0))
        wt = ease((v - S3 - .6) / .15) * (1 - ease((v - C["e_nine"] + .2) / .15))      # he waits, tapping his foot
        if wt > 0: HIP[0].rotation_euler.x = -.55 * wt * abs(math.sin(v * 15)); HM["e"].rotation_euler.y = .09 * wt * math.sin(v * 7.5); HM["e"].location.z += .05 * wt * abs(math.sin(v * 7.5))
        set_bank(F, .20 * math.exp(-5 * g_) * math.sin(g_ * 20) if g_ > 0 else 0, flagt=t); pu = ease((t - C["e_nine"] - .1) / .7); look((lerp(.10, -.20, pu), lerp(-5.9, -5.1, pu), lerp(1.55, 1.35, pu)), (lerp(.06, -.22, pu), 0, lerp(1.02, .78, pu)), 38)
    elif i == 3:                                     # thirty years: floor after floor
        only(land, bank, hman, board, bits); F = Fl(t); ug = t - C["e_hund"]; grow_beard(lerp(.16, .55, ease(u / 2.4))); w0 = 5.2; ph = u * w0 - 1.2; x = -.25 + 1.2 * math.sin(ph); d = 1 if math.cos(ph) > 0 else -1; season(int(u / .22) if ug < 0 else 0)
        if ug > .05: d = 1; x = lerp(x, -.95, 1) if ug > .25 else lerp(x, -.95, ease(ug / .25));
        BD.location = (x, -1.02, 0); BD.rotation_euler = (0, 0, 0); cheer = ug > .1
        pose(HM, (x, -1.02, .11 + (.22 * abs(math.sin(uv * 9)) if cheer else 0)), 1.15 * d if not cheer else .3, (1.1, 1.1) if not cheer else (2.5, 2.5), (.3, -.3) if not cheer else (0, 0), (math.radians(-6 if not cheer else -12), 0, 0), (.3, .5), (1.7, 1.0) if not cheer else (2.3, 1.6), roll=.14 * d * (not cheer), legs=(-.35, .35) if not cheer else (0, 0))
        fr = F - int(F); set_bank(F, 0, flagt=t, rrot=.05 * math.sin(u * 26) * (ug < 0)); burst(ug, (BX, BY, BH + F * FH + .7), up=3.2, out=.9) if ug > 0 else nobits(); e = ease(u / 2.3); look((.10, lerp(-5.9, -14.4, e), lerp(1.55, 3.2, e)), (.10, 0, lerp(1.02, 2.45, e)), 38)
    elif i == 4:                                     # 2008
        h = t - HIT; hv = v - HIT; F = Fl(t) if h < 0 else SER["2009-03"][1] / FLOOR; F0 = worth(HIT - .01) / FLOOR; only(land, bank, hman, board, *([storm] if t > C["e_08"] - .55 else []), *([bolt] if -.06 < h < .14 else []), *([deb, dust, brolly] if h >= 0 else [])); grow_beard(.62); ztop = BH + F0 * FH
        sl = spring_(t - C["e_08"] - .10, 5, 8); STM.location = (lerp(-5.5, BX - 2.1, sl), .1, ztop - .15 + .05 * math.sin(t * 5)); STM.scale = (1 + .06 * pulse(h + .1, .3),) * 3; BO.location = (BX - 1.45, -.75, ztop - .30); roofz = None; rr = 0
        if h >= 0:
            z_ = ztop - 4.9 * h * h; lo = BH + F * FH; tt = math.sqrt((ztop - lo) / 4.9); roofz = z_ if h < tt else lo + .35 * abs(math.sin((h - tt) * 11)) * math.exp(-5 * (h - tt)); rr = .35 * math.sin(h * 12) * math.exp(-2.5 * h)
            for o, vx, vy, vz, sp, k in DB:
                z = ztop - (k + .5) * FH + vz * h - 4.9 * h * h; o.hide_render = k >= 6.6; gz = .16
                if z < gz: th = (vz + math.sqrt(vz * vz + 19.6 * (ztop - (k + .5) * FH - gz))) / 9.8; z = gz + .55 * abs(math.sin((h - th) * 7)) * math.exp(-3.5 * (h - th))
                o.location = (BX + vx * h * 1.15, BY + vy * h * 1.3, z); o.rotation_euler = [s_ * min(h, 1.0) for s_ in sp]
            for o, x_, y_, r_, d_ in DS: k = (h - .55 - d_ * .6) / .9; o.hide_render = not 0 < k < 1; s_ = r_ * (.4 + 1.1 * k) * (1 - k ** 3); o.location = (BX + x_ * (1 + .6 * k), y_, .1 + .5 * k); o.scale = (s_,) * 3
        set_bank(F, .12 * math.exp(-6 * (h - .6)) * math.sin((h - .6) * 24) if h > .6 else 0, roofz=roofz, flagt=t, rrot=rr)
        BD.location = (-.95, -1.02, 0); duck = ease((hv - .08) / .18); pre = ease((v - C["e_08"] + .2) / .3)
        pose(HM, (-.95, -1.02, .11 - .05 * duck), .3, (.4 + .9 * pre * (1 - duck), lerp(.4 + .9 * pre, 1.9, duck)), (0, lerp(0, -1.2, duck)), (math.radians(lerp(-4, -17, pre) * (1 - duck) + 14 * duck), 0, .10 * math.sin(v * 22) * (pre if h < .9 else 0)), (.5, lerp(.2, 1, pre) * (1 - duck)), (1.5, lerp(.8, 1.9, pre)) if h < .5 else (1.6, .35), legs=(.1, -.1))
        UM.location = (-.86, -1.32, 1.02); op = spring_(h - .06, 10, 18); UM.rotation_euler = (.05, .08 * math.sin(h * 14) * math.exp(-h), 0); DOME.location = (0, 0, .50); DOME.scale = (.62 * max(.05, op), .62 * max(.05, op), .34)
        shk = .10 * math.exp(-4 * h) * math.sin(h * 55) if h > 0 else 0; e = ease(u / 1.6); look((.10 + shk * .5, lerp(-14.4, -13.6, e), lerp(3.2, 3.0, e) + shk), (.10, 0, lerp(2.45, 2.28, e) + shk), 38)
        if t < C["e_08"] + .12: look((-.62 + .1 * u, -5.1 + .25 * u, 1.15), (-.50, 0, .78), 38)      # his face first, then the storm
    elif i == 5:                                     # he keeps going, and knocks every dividend back in
        only(land, bank, hman, scoot, stick, bits); grow_beard(.85); k = ease(u / 1.1); x, y = lerp(-2.1, -.72, k), -1.05; F = Fl(t); SC.location = (x, y, .01 + .012 * math.sin(t * 50) * (k < .98)); SC.rotation_euler = (0, 0, 1.25); SF.location.z = 1.25 + .01 * math.sin(t * 20); t0 = C["e_div"] - .95
        P_ = .36; nb = (v - t0) / P_; sw = (nb % 1) if nb > 0 else 0; swing = 1.1 * math.sin(sw * math.tau) * (nb > 0); dx, dy = math.sin(1.25), -math.cos(1.25)
        pose(HM, (x - .20 * dx, y - .20 * dy, .10), 1.25, (.35, .45), (-.95, -.75 + .8 * swing), (math.radians(-3), .06 * swing, -.25), (-.1, .1), (1.9, .8), legs=(-1.35, -1.35)); SK.location = (x + .16 * dx, y - .30, .68); SK.rotation_euler = (0, -1.05 - .75 * swing, .25)
        sx, sy, sz = slot_xyz(); hx, hy = x + .62, y - .32; nobits()
        for j in range(18):
            o = BT[j][0]; a = t - t0 - j * P_ / 3 + .32; o.hide_render = not 0 < a < .66; w1 = min(1, a / .32); w2 = max(0, (a - .32) / .34); jz = .1 * BT[j][2]; o.scale = (.10,) * 3
            o.location = (lerp(sx, hx, w1), lerp(sy, hy + .1 * BT[j][3], w1), lerp(sz, .16, w1) + .30 * pulse(w1, 1)) if w2 <= 0 else (lerp(hx, sx, w2), lerp(hy, sy + .05, w2), lerp(.16, sz, w2) + (.85 + jz) * pulse(w2, 1)); o.rotation_euler = [s_ * a * 1.3 for s_ in BT[j][4]]
        set_bank(F, .05 * math.sin(t * 30) * (nb > 0), .07 + .05 * (nb > 0), flagt=t); look((-.14, -6.5 + .4 * ease(u / 3), 1.50), (-.14, 0, .86), 38)
    elif i == 6:                                     # and up it goes, with him holding on to the flagpole
        only(land, bank, hman, sky, bits); F = Fl(t); g_ = t - TEND; grow_beard(1); zr = BH + F * FH; bump = .55 * math.exp(-4 * g_) * math.sin(g_ * 13) if g_ > 0 else 0; spd = ease(u / .5) * (g_ < 0); fl = math.sin(v * 17)
        set_bank(F, roofz=zr + max(0, bump * .25), flagt=t * 2)
        if g_ < 0: pose(HM, (BX - .36 - .05 * fl * spd, BY - .30, zr + .50 + .05 * abs(fl)), lerp(.35, .55, spd), (1.0, 1.75), (-.5, -.9), (math.radians(lerp(0, 9, spd)), .12 * fl * spd, .1), (.2, -.9 * spd), (1.5 + .4 * spd, lerp(.6, 2.1, spd)), roll=lerp(.05, .34, spd) + .07 * fl * spd, legs=(.5 * fl * spd, -.5 * fl * spd)); nobits()
        else: pose(HM, (BX - .36, BY - .30, zr + .50 + max(0, 1.3 * g_ - 4.0 * g_ * g_ if g_ < .33 else 0)), .25, (2.5, 2.5) if g_ > .05 else (1, 1.7), (0, 0), (math.radians(-6), 0, .08 * math.sin(v * 9)), (0, .2), (2.3, 1.5)); burst(g_, (BX, BY - .3, zr + .9), up=3.2, out=1.1)
        PLN.location = (lerp(3.4, -3.4, (t - S7 - .75) / 1.35), 1.5, BH + Fl(S7 + 1.45) * FH + .9); PLN.rotation_euler = (0, 0, math.pi); e = ease(u / .6); sh = .035 * math.sin(t * 41) * spd; lag = -.75 * spd * (1 - ease((t - TEND + .5) / .5)); look((BX - .25 + sh, -7.3, zr + 1.25 + lag), (BX - .55, 0, zr + .9 + lag + sh * .5), 38)
    else:                                            # step back: more than half of it is the last six years
        only(land, bank, hman, sky, paid); set_paid(1); F = TOP / FLOOR; zr = BH + F * FH; grow_beard(1); r_ = V2020 / FLOOR; k = (t - C["e_more"] + .05) / .9; set_bank(F, redto=None if k < 0 else lerp(F + 1, r_, ease(k)), flagt=t); e = ease(u / .95); s_ = lerp(1, 1.9, e); HM["e"].scale = (HH * s_,) * 3
        pose(HM, (BX - .36 * (1 - e), BY - .30, zr + .50 + .12 * abs(math.sin(v * 9)) + .2 * e), .2, (2.5, 2.2 + .3 * math.sin(v * 9)), (0, 0), (0, 0, 0), (0, 0), (2, 1.4)); HM["e"].scale = (HH * s_,) * 3
        for c_ in sky.objects:
            if c_.parent is None and c_.location.x < 0: c_.location.z = -900
        PLN.location = (99, 0, 0); e2 = e * e * (3 - 2 * e) * .5 + e * .5; an = .42 * max(0, u - .5) - .1 * ease(u / .9); tr_ = lambda p_: Vector((BX + (p_[0] - BX) * math.cos(an) - (p_[1] - BY) * math.sin(an), BY + (p_[0] - BX) * math.sin(an) + (p_[1] - BY) * math.cos(an), p_[2])); look(tr_(Vector((BX - .25, -7.3, zr + 1.25)).lerp(Vector((-4.8, -56.5, 18.5)), e2)), tr_(Vector((BX - .55, 0, zr + .9)).lerp(Vector((-3.7, 0, 12.5)), e2)), 38)
exec(w_[w_.index('print("SETUP"'):])
