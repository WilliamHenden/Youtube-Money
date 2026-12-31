"""The Cash Machine series, wish 1 to 3 ("a billion dollars"). Blender as a Python module, free.
Usage: python scene.py OUT_DIR WIDTH SAMPLES [first last step | seconds,seconds,...]
The people and the machine move in steps of 1/12 s, like stop-motion; the camera and anything falling move smoothly.
Falling money is real physics, worked out once and kept in SIM_DIR (env, default /tmp/wish-sim)."""
import sys, os, math, random, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.join(HERE, "..")
_f = __file__; __file__ = os.path.join(LAB, "penny3d", "scene.py")
src = open(__file__).read(); exec(src[:src.index("# ---------- shots ----------")])
_h = src.index("def heap_mesh"); exec(src[_h:src.index("heap = group", _h)])
st_ = open(os.path.join(LAB, "penny3d", "stills.py")).read().split("\n"); st_ = "\n".join(l for l in st_ if not l.startswith("src = ")); exec(st_[:st_.index("WANT = sys.argv")])
__file__ = _f
from mathutils import Matrix
T = json.load(open(os.path.join(LAB, "build", os.environ.get("BUILD", "wish1-q"), "timings.json"))); C, DUR = T["cues"], T["duration"]
ST = [l["start"] - .1 for l in T["lines"]]; ST[0] = 0; EN = [l["end"] for l in T["lines"]]
q = random.Random(11); SIMD = os.environ.get("SIM_DIR", "/tmp/wish-sim"); os.makedirs(SIMD, exist_ok=True)
street.hide_render = True; base.hide_render = True

sc.view_settings.exposure = .35
# ---------- one toy town: strong plain backdrop, clay, felt ----------
TEAL = (.02, .42, .46)
def clay(m, s=.22, k=7):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = k; n.inputs["Detail"].default_value = 3
    tc_ = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc_.outputs["Object"], n.inputs["Vector"]); bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = s; bp.inputs["Distance"].default_value = .12
    nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"]); return m
MRED = clay(mat("mred", (.80, .035, .03), .38)); MDRK = clay(mat("mdrk", (.42, .012, .015), .45)); MYEL = clay(mat("myel", (1, .62, .04), .4)); FELT = mat("felt", (.93, .74, .45), .95, bump=.35, bscale=45); BACK = mat("back", TEAL, .95)
SCR = mat("scr", (.004, .035, .02), .25); GLOW = mat("glow", (.35, 1, .45), .4, emit=3.2); PAPER_ = mat("paper", (.98, .97, .93), .8); SILV = mat("silv", (.80, .82, .86), .24, .95); PINKW = clay(mat("pinkw", (.95, .55, .50), .7)); CREAMW = clay(mat("creamw", (.96, .88, .70), .7)); NAVY = clay(mat("navy", (.02, .05, .22), .5)); ORANGE = mat("onote", (1, .30, .02), .6)
clay(SKIN, .16, 5); clay(SHIRT, .2, 9); tint(FIG, (.93, .94, .97)); tint(SKIN, (1, .62, .07)); clay(LEAF, .5, 6); clay(RED, .2, 7)
wl = w.node_tree; lp = wl.nodes.new("ShaderNodeLightPath"); mx = wl.nodes.new("ShaderNodeMixShader"); b2 = wl.nodes.new("ShaderNodeBackground"); b2.inputs[0].default_value = (*TEAL, 1); b2.inputs[1].default_value = 1.0; out_ = [n for n in wl.nodes if n.type == "OUTPUT_WORLD"][0]
wl.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); wl.links.new(bg.outputs[0], mx.inputs[1]); wl.links.new(b2.outputs[0], mx.inputs[2]); wl.links.new(mx.outputs[0], out_.inputs[0])
for l_ in list(wl.links):
    if l_.to_socket == bg.inputs[0]: wl.links.remove(l_)
bg.inputs[0].default_value = (1, .95, .88, 1)
town = group("town"); prim("plane", town, BACK, (0, 0, -.62), (200, 200, 1), size=2)
prim("cylinder", town, WOOD, (0, 0, -.31), (9.5, 9.5, .28), radius=1, depth=2, vertices=128, smooth=False, bevel=.06); prim("cylinder", town, FELT, (0, 0, -.03), (9.3, 9.3, .03), radius=1, depth=2, vertices=128, smooth=False)
def cottage(c, x, y, k, m, r_=MRED):
    box(c, m, (x, y, .8 * k), (.95 * k, .8 * k, .8 * k), bevel=.06); prim("cone", c, r_, (x, y, 2.05 * k), (1, .9, 1), rot=(0, 0, math.pi / 4), radius1=1.62 * k, radius2=.02, depth=.95 * k, vertices=4, smooth=False); box(c, WOOD, (x, y - .82 * k, .42 * k), (.2 * k, .03, .42 * k), bevel=.03)
    for sx in (-1, 1): box(c, GLASS, (x + .55 * k * sx, y - .81 * k, .95 * k), (.2 * k, .02, .22 * k), bevel=.02)
def ctree(c, x, y, k): rod(c, WOOD, (x, y, 0), (x, y, .8 * k), .09 * k, 12); ball(c, LEAF, (x, y, 1.35 * k), (.62 * k, .62 * k, .78 * k))
for a_ in ((-3.6, 5.6, 1.15, PINKW, NAVY), (-1.0, 6.6, 1.0, CREAMW, MRED), (1.9, 6.0, 1.2, MYEL, NAVY), (4.7, 5.2, 1.1, PINKW, MRED)): cottage(town, *a_)
for a_ in ((-2.2, 4.6, .9), (.6, 5.0, .8), (3.4, 4.2, .95), (-5.2, 4.4, 1), (-4.4, 2.6, .8), (5.3, 2.8, .85)): ctree(town, *a_)

# ---------- the machine ----------
mach = group("mach"); ME = bpy.data.objects.new("machine", None); mach.objects.link(ME); FY = -.62
box(mach, MRED, (0, 0, 1.62), (.92, .60, 1.55), ME, bevel=.20); box(mach, MDRK, (0, 0, .10), (1.0, .68, .10), ME, bevel=.05); box(mach, MYEL, (0, -.05, 3.42), (.78, .30, .27), ME, bevel=.10)
label(mach, "CASH", MRED, .40, (0, -.36, 3.42), (math.radians(90), 0, 0), .03).parent = ME
box(mach, MYEL, (0, FY + .03, 1.98), (.76, .06, .37), ME, bevel=.06); box(mach, SCR, (0, FY - .025, 1.98), (.69, .03, .30), ME, bevel=.03)
MEYE, MLID = [], []
import bmesh
def half_sphere():
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=1); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True)
    me = bpy.data.meshes.new("half"); bm.to_mesh(me); me.shade_smooth(); me.materials.append(MDRK); return me
HALF = half_sphere()
for sx in (-1, 1):
    ball(mach, WHITE, (.36 * sx, FY + .02, 2.72), (.29, .24, .29), ME); MEYE.append(ball(mach, INK, (.36 * sx, FY - .205, 2.70), (.11, .04, .12), ME))
    l_ = bpy.data.objects.new("lid", HALF); mach.objects.link(l_); l_.parent = ME; l_.location = (.36 * sx, FY + .02, 2.72); l_.scale = (.315, .285, .315); MLID.append(l_)
for k in range(5): ball(mach, [MYEL, WHITE, LEAF, WHITE, MYEL][k], (-.5 + .25 * k, FY - .01, 1.50), (.075, .05, .055), ME)
box(mach, MDRK, (0, FY + .02, 1.12), (.68, .06, .235), ME, bevel=.12); MOUTH = box(mach, BLACK, (0, FY - .035, 1.12), (.58, .03, .15), ME, bevel=.02)
TON = bpy.data.objects.new("tongue", None); mach.objects.link(TON); TON.parent = ME; TON.location = (0, FY - .05, 1.10); tk = []
box(mach, PAPER_, (0, -.10, .0), (.55, .11, .012), TON, bevel=.004); TH = bpy.data.objects.new("hang", None); mach.objects.link(TH); TH.parent = TON; TH.location = (0, -.21, 0)
box(mach, PAPER_, (0, 0, -.46), (.55, .010, .46), TH, bevel=.004); label(mach, "BE", MRED, .38, (0, -.014, -.27), (math.radians(90), 0, 0), .006).parent = TH; label(mach, "SPECIFIC", MRED, .245, (0, -.014, -.60), (math.radians(90), 0, 0), .006).parent = TH
for k in range(10): box(mach, PAPER_, (-.4725 + k * .105, 0, -.93), (.037, .008, .037), TH, (0, math.pi / 4, 0), 0)
SCREENS = {}
def screen(key, rows):
    os_ = []
    for s_, size, z in rows: t = label(mach, s_, GLOW, size, (0, FY - .06, 1.98 + z), (math.radians(90), 0, 0), .004); t.parent = ME; os_.append(t)
    SCREENS[key] = os_
screen("ask", [("WHAT DO", .20, .10), ("YOU WANT?", .20, -.11)])
for n_ in range(1, 11): s_ = "1 BILLION"[:n_ - 1] if n_ < 10 else "1 BILLION"; screen("b%d" % n_, [("WISH 1", .13, .16), ("$" + s_ + ("_" if n_ < 10 else ""), .21, -.08)])
screen("small", [("WISH 2", .13, .16), ("SMALLER", .23, -.08)]); screen("w3", [("WISH 3", .13, .16), ("$100,000", .23, -.08)]); screen("t1", [("THANK YOU", .19, 0)]); screen("t2", [("YOU ARE", .19, .10), ("WELCOME", .19, -.11)]); screen("t3", [("COME", .20, .10), ("AGAIN", .20, -.11)]); screen("none", [])
def set_machine(loc=(0, 0, 0), yaw=0, scr="ask", lid=.5, gaze=(0, 0), mouth=.25, tongue=0, sq=0, lean=0):
    ME.location = loc; ME.rotation_euler = (lean, 0, yaw); ME.scale = (1 + sq, 1 + sq, 1 - sq)
    for k, os_ in SCREENS.items():
        for o in os_: o.hide_render = k != scr
    for sx, e, l in zip((-1, 1), MEYE, MLID): e.location = (.36 * sx + gaze[0] * .11, FY - .205 + .03 * abs(gaze[0]), 2.70 + gaze[1] * .10); l.rotation_euler = (math.radians(lerp(-75, 90, lid)), 0, 0)
    MOUTH.scale = (.58, .03, max(.012, .16 * mouth)); on_ = tongue > .02
    for o in list(TON.children) + list(TH.children): o.hide_render = not on_
    TH.scale = (1, 1, max(.02, tongue)); TON.location.y = FY - .05 + .2 * (1 - min(1, tongue * 3))

# ---------- the people ----------
hman = group("hman"); HM = man(hman)
def pose(P, loc, yaw=0, arms=(.1, .1), fwd=(0, 0), hr=(0, 0, 0), gaze=(0, 0), mouth=(1, 1), roll=0):
    set_man(P, loc, yaw, arms, fwd, hr, gaze, mouth); P["e"].rotation_euler = (0, roll, yaw)
mess = group("mess")      # notes stuck on him after the crash
def flatnote(c, k=1.0, m=GREENB, m2=CREAM):
    key = "note" + m.name
    if key not in MESHES:
        a = .26; b_ = .115; me = bpy.data.meshes.new(key); vs = []; fs = []; mi = []
        nx = 6
        for i in range(nx + 1):
            x = -a + 2 * a * i / nx; z = .03 * math.sin(i / nx * 6.28); vs += [(x, -b_, z), (x, b_, z)]
        for i in range(nx): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)); mi.append(0)
        for s_ in (1, -1):
            n0 = len(vs); vs += [(.075 * math.cos(a_ * .5236), .075 * math.sin(a_ * .5236), .006 * s_) for a_ in range(12)]; fs.append(list(range(n0, n0 + 12))); mi.append(1)
        me.from_pydata(vs, [], fs); me.materials.append(m); me.materials.append(m2)
        for p_, i_ in zip(me.polygons, mi): p_.material_index = i_
        MESHES[key] = me
    o = bpy.data.objects.new("note", MESHES[key]); c.objects.link(o); o.scale = (k,) * 3; return o
for loc, rot in (((.10, -.22, .76), (.5, .3, .4)), ((-.30, -.14, .60), (.9, -.7, .9))): o = flatnote(mess); o.parent = HM["head"]; o.location = loc; o.rotation_euler = rot
glasses = group("glasses"); hd = HM["head"]
for sx in (-1, 1): box(glasses, BLACK, (.16 * sx, -.415, .43), (.135, .03, .10), hd, (0, 0, .12 * sx), .03)
box(glasses, BLACK, (0, -.43, .47), (.05, .015, .02), hd); pack = group("pack")
box(pack, MRED, (0, .25, .64), (.25, .15, .30), HM["e"], bevel=.09); box(pack, MDRK, (0, .41, .55), (.16, .04, .13), HM["e"], bevel=.04)
for sx in (-1, 1): rod(pack, MDRK, (.12 * sx, -.10, .84), (.13 * sx, -.155, .50), .028).parent = HM["e"]
for k in range(5): o = flatnote(pack, .55, ORANGE, CREAM); o.parent = HM["e"]; o.location = (-.13 + .065 * k, .24, 1.0 + .015 * (k % 2)); o.rotation_euler = (1.5, 1.35 + .1 * k, 0)
cop = group("cop"); CP = man(cop); recolour(cop, SHIRT, NAVY)
ball(cop, NAVY, (0, .02, .60), (.36, .34, .36), CP["head"]); prim("cylinder", cop, BLACK, (0, 0, .62), (.43, .41, .022), radius=1, depth=2, vertices=48).parent = CP["head"]; ball(cop, GOLD, (0, -.31, .76), (.07, .03, .08), CP["head"])
ball(cop, BLACK, (0, -.37, .27), (.15, .04, .045), CP["head"])

# ---------- physics, worked out once ----------
def simulate(name, objs, nfr, setup):
    p = os.path.join(SIMD, name + ".npy")
    if os.path.exists(p): return np.load(p)
    t0 = time.time(); bpy.ops.rigidbody.world_add(); rw = sc.rigidbody_world; rc = bpy.data.collections.new("rb"); rw.collection = rc; rw.substeps_per_frame = 14; rw.solver_iterations = 14; rw.point_cache.frame_end = nfr + 5; sc.render.fps = FPS
    extra = setup(rc) or []
    A = np.zeros((nfr, len(objs), 7), np.float32)
    for f in range(nfr):
        sc.frame_set(f + 1); dg = bpy.context.evaluated_depsgraph_get()
        for i, o in enumerate(objs): m_ = o.evaluated_get(dg).matrix_world; l_, r_, _ = m_.decompose(); A[f, i] = (*l_, *r_)
    sc.frame_set(0); bpy.ops.rigidbody.world_remove()
    for o in objs: o.animation_data_clear()
    for o in extra: o.animation_data_clear(); bpy.data.objects.remove(o)
    np.save(p, A); print("SIM", name, round(time.time() - t0, 1), flush=True); return A
def rb(rc, o, typ="ACTIVE", shape="BOX", fr=.6, mass=1, bounce=.1):
    rc.objects.link(o); r_ = o.rigid_body; r_.type = typ; r_.collision_shape = shape; r_.friction = fr; r_.restitution = bounce; r_.mass = mass; r_.use_margin = True; r_.collision_margin = .004; return r_
def collider(rc, loc, half, rot=(0, 0, 0), kin=False):
    o = bpy.data.objects.new("col", None); me = bpy.data.meshes.new("col"); x, y, z = half; me.from_pydata([(a * x, b_ * y, c_ * z) for a in (-1, 1) for b_ in (-1, 1) for c_ in (-1, 1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    o = bpy.data.objects.new("col", me); town.objects.link(o); o.hide_render = True; o.location = loc; o.rotation_euler = rot; r_ = rb(rc, o, "PASSIVE"); r_.kinematic = kin; return o
def play(objs, A, f):
    f = max(0, min(len(A) - 1, f)); i = int(f); j = min(len(A) - 1, i + 1); k = f - i
    for n_, o in enumerate(objs): a, b_ = A[i, n_], A[j, n_]; o.location = a[:3] + (b_[:3] - a[:3]) * k; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = a[3:]

# the house, cut open like a doll's house
HW, HD, FZ, HH = 1.72, 1.05, 2.05, 4.35
house = group("house"); 
for sx in (-1, 1): box(house, CREAMW, (sx * (HW + .06), .2, HH / 2), (.07, HD + .05, HH / 2), bevel=.03)
box(house, PINKW, (0, HD + .25, FZ / 2), (HW, .05, FZ / 2)); WPB = mat("wpb", (.16, .42, .62), .8); box(house, WPB, (0, HD + .25, (FZ + HH) / 2), (HW, .05, (HH - FZ) / 2))
box(house, WOOD, (0, .2, .02), (HW, HD, .03)); box(house, WHITE, (0, HD + .18, 3.45), (.42, .03, .42), bevel=.03); box(house, GLASS, (0, HD + .16, 3.45), (.35, .03, .35), bevel=.02)
for k in range(7): box(house, mat("stripe", (.12, .34, .53), .8), (-1.5 + .5 * k, HD + .195, (FZ + HH) / 2), (.05, .004, (HH - FZ) / 2), bevel=0)
ROOF = []
for sx in (-1, 1): r_ = bpy.data.objects.new("rf", None); house.objects.link(r_); r_.location = (sx * (HW + .15), .2, HH); box(house, MRED, (-sx * .98, 0, 0), (1.02, HD + .25, .07), r_, bevel=.04); ROOF.append(r_)
FL = []
for sx in (-1, 1): r_ = bpy.data.objects.new("fl", None); house.objects.link(r_); r_.location = (sx * HW, .2, FZ); box(house, FLOORW, (-sx * HW / 2, 0, 0), (HW / 2, HD, .06), r_, bevel=.015); FL.append(r_)
SOFA = bpy.data.objects.new("sofa", None); house.objects.link(SOFA); SOFA.location = (.55, .55, 0); box(house, LEAF, (0, 0, .28), (.72, .34, .2), SOFA, bevel=.09); box(house, LEAF, (0, .28, .58), (.72, .12, .32), SOFA, bevel=.09)
LAMP = bpy.data.objects.new("lamp", None); house.objects.link(LAMP); LAMP.location = (-1.1, .6, 0); rod(house, BRASS, (0, 0, 0), (0, 0, 1.25), .025).parent = LAMP; prim("cone", house, MYEL, (0, 0, 1.35), radius1=.27, radius2=.16, depth=.34, vertices=32).parent = LAMP
BED = bpy.data.objects.new("bed", None); house.objects.link(BED); BL = clay(mat("blanket", (.72, .10, .07), .85)); box(house, WOOD, (.72, 0, .32), (.06, .5, .42), BED, bevel=.04); box(house, WOOD, (0, 0, .16), (.72, .47, .09), BED, bevel=.03); box(house, CLOTH, (0, 0, .30), (.70, .45, .09), BED, bevel=.06); box(house, CLOTH, (.48, 0, .42), (.16, .3, .07), BED, bevel=.05); box(house, BL, (-.2, 0, .345), (.52, .47, .08), BED, bevel=.06)
T_D0, T_CR = ST[2], C["w_two"] + .12; NB = 470; money = group("money"); bmat = GREENB
bm_ = bpy.data.meshes.new("bund"); vs, fs, mi = [], [], []
for hx, hy, hz, m_ in ((.21, .095, .048, 0), (.045, .097, .050, 1)):
    n0 = len(vs); vs += [(a * hx, b_ * hy, c_ * hz) for a in (-1, 1) for b_ in (-1, 1) for c_ in (-1, 1)]; fs += [tuple(n0 + i for i in f_) for f_ in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]; mi += [m_] * 6
bm_.from_pydata(vs, [], fs); bm_.materials.append(GREENB); bm_.materials.append(CREAM)
for p_, i_ in zip(bm_.polygons, mi): p_.material_index = i_
BN = []
for i in range(NB):
    o = bpy.data.objects.new("bun", bm_); money.objects.link(o); BN.append(o); ly = i // 28; k = i % 28
    o.location = (-1.32 + (k % 7) * .44 + q.uniform(-.01, .01), -.52 + (k // 7) * .44, 7.6 + ly * .21 + q.uniform(-.06, .06)); o.rotation_euler = (q.uniform(-.5, .5), q.uniform(-.4, .4), q.uniform(-1.2, 1.2))
def man_drop(t): return FZ + .06 if t < T_CR + .05 else max(.92, FZ + .06 - 5.5 * (t - T_CR - .05) ** 2)
def setup_house(rc):
    ex = []
    for i, o in enumerate(BN):
        r_ = rb(rc, o, fr=.75); f = 2 + int((i / NB) * (T_CR - .95 - T_D0) * FPS); r_.kinematic = True; r_.keyframe_insert("kinematic", frame=1); r_.keyframe_insert("kinematic", frame=f); r_.kinematic = False; r_.keyframe_insert("kinematic", frame=f + 1)
    for loc, half in (((-HW - .1, .2, 5), (.12, 2, 5)), ((HW + .1, .2, 5), (.12, 2, 5)), ((0, HD + .4, 5), (3, .2, 5)), ((0, -HD + .02, FZ + 2.6), (3, .1, 2.6)), ((0, 0, -.5), (8, 8, .5)), ((.55, .7, .3), (.72, .34, .3))): ex.append(collider(rc, loc, half))
    for sx in (-1, 1):
        o = collider(rc, (sx * HW / 2, .2, FZ - .1), (HW / 2, HD, .16), kin=True); ex.append(o)
        for f in range(1, 145):
            t = T_D0 + (f - 1) / FPS; a = flo(t); o.location = (sx * HW - sx * HW / 2 * math.cos(a), .2, FZ - .1 - HW / 2 * math.sin(a)); o.rotation_euler = (0, -sx * a, 0); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    o = collider(rc, (-.75, 0, FZ + .8), (.25, .22, .75), kin=True); ex.append(o)
    for f in range(1, 145): o.location = (-.75, 0, man_drop(T_D0 + (f - 1) / FPS) + .75); o.keyframe_insert("location", frame=f)
    return ex
def flo(t):      # how far each half of the bedroom floor has swung down (first it sags)
    s_ = .07 * ease((t - C["w_ten"]) / (T_CR - C["w_ten"])); k = max(0, t - T_CR); return s_ + min(1.42, 9 * k * k) 
NS = round((ST[3] + .1 - T_D0) * FPS) + 2; SIM1 = simulate("house", BN, NS, setup_house)

# ten billion dimes: they burst out of its mouth
dimes = group("dimes"); ND = 1300; T_B = C["w_bdimes"] - .75; DM = []
for i in range(ND): o = coin(dimes, (0, 0, 0), q.uniform(.12, .15), low=i % 3 != 0, m=SILV); DM.append(o)
MP = (.55, 1.0, 1.12); MYAW = -.42
def setup_dimes(rc):
    ex = [collider(rc, (0, 0, -.5), (9, 9, .5)), collider(rc, (MP[0], MP[1], 1.6), (.92, .52, 1.6), (0, 0, MYAW)), collider(rc, (0, 4.4, 2), (9, .3, 3))]
    d0 = Vector((math.sin(MYAW), -math.cos(MYAW), 0))
    for i, o in enumerate(DM):
        f = 4 + int(i / ND * 52); r_ = rb(rc, o, shape="CYLINDER", fr=.35, bounce=.2); side = Vector((d0.y, -d0.x, 0)); p1 = Vector((MP[0], MP[1], MP[2])) + d0 * .75 + side * q.uniform(-.48, .48) + Vector((0, 0, q.uniform(-.1, .12))); v = (d0 * q.uniform(4.5, 8) + side * q.uniform(-2.2, 2.2) + Vector((0, 0, q.uniform(.5, 3.2)))) / FPS
        r_.kinematic = True; r_.keyframe_insert("kinematic", frame=1); r_.keyframe_insert("kinematic", frame=f); r_.kinematic = False; r_.keyframe_insert("kinematic", frame=f + 1)
        o.location = (0, 30, -5 - i * .3); o.keyframe_insert("location", frame=1); o.keyframe_insert("location", frame=max(2, f - 3)); o.rotation_euler = [q.uniform(0, 6) for _ in range(3)]
        for j in range(3): o.location = p1 + v * (j - 2); o.keyframe_insert("location", frame=max(3, f - 2) + j)
        a = o.animation_data.action
    return ex
NS2 = round((ST[5] + .1 - T_B) * FPS) + 2; SIM2 = simulate("dimes", DM, NS2, setup_dimes)

# loose notes blown out of the machine (worked out from the time)
spray = group("spray"); SP = [(flatnote(spray, q.uniform(.9, 1.25)), q.uniform(0, 2.2), q.uniform(-1.7, 1.7), q.uniform(2.4, 5.5), q.uniform(1.2, 5.2), [q.uniform(-7, 7) for _ in range(3)]) for _ in range(260)]
def do_spray(u, loc, yaw):
    d0 = Vector((math.sin(yaw), -math.cos(yaw), 0)); side = Vector((d0.y, -d0.x, 0)); o0 = Vector(loc) + d0 * .7 + Vector((0, 0, 1.12))
    for o, t0, s_, f_, up, sp in SP:
        k = u - t0; o.hide_render = k < 0
        if k < 0: continue
        dr = (1 - math.exp(-1.5 * k)) / 1.5; p_ = o0 + side * s_ * dr * 1.5 + d0 * f_ * dr + Vector((0, 0, up * dr * 1.2 - 1.15 * k * k * .8)); p_.z = max(.02 + .02 * (t0 % 1), p_.z); o.location = p_
        o.rotation_euler = [a * k + t0 * 9 for a in sp] if p_.z > .05 else (0, 0, t0 * 9)
litter = group("litter")
for i in range(70): o = flatnote(litter, 1.1); o.location = (q.uniform(-2.6, 2.6), q.uniform(-2.4, 2.4), .02 + q.random() * .02); o.rotation_euler = (0, 0, q.uniform(0, 6))
dlitter = group("dlitter")
def dheap(c, x, y, R, H, n, r, seed):
    core_, cs_ = heap_mesh(c, R, H, n, r, seed=seed, x0=x, y0=y, front=True); core_.material_slots[0].link = "OBJECT"; core_.material_slots[0].material = SILVH
    for o in cs_: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = SILV
    return core_, cs_
SILVH = mat("silvh", (.42, .44, .48), .4, .9, bump=.9, bscale=40)
dheap(dlitter, 3.3, 5.0, 3.6, 3.3, 1500, .13, 3); dheap(dlitter, -3.0, 3.6, 1.7, .9, 500, .12, 6)
for i in range(130): coin(dlitter, (q.uniform(-3, 3), q.uniform(-2.6, 2.6), .02), .13, (q.gauss(0, .07), q.gauss(0, .07), q.uniform(0, 6)), low=True, m=SILV)
one = group("one"); ONE = coin(one, r=.5, m=SILV)

# the see-saw: ten billion dimes against two Eiffel Towers
saw = group("saw"); PL = bpy.data.objects.new("plank", None); saw.objects.link(PL); PL.location = (0, 0, 1.55); box(saw, MYEL, (0, 0, 0), (3.3, .8, .09), PL, bevel=.05); prim("cone", saw, MRED, (0, 0, .72), (1, 1, 1), radius1=1.05, radius2=.12, depth=1.45, vertices=48)
SH = bpy.data.objects.new("sheap", None); saw.objects.link(SH); SH.parent = PL; c_, cs_ = dheap(saw, 0, 0, 1.28, 1.5, 900, .085, 8)
for o in [c_] + cs_: o.parent = SH
SH.location = (-2.0, 0, .1); TW = []; IRON2 = clay(mat("iron2", (.45, .22, .11), .5))
for k_, (x, y) in enumerate(((1.55, .1), (2.65, -.1))):
    g_ = group("tw%d" % k_); eiffel(g_, 0, 0, 2.7); r_ = bpy.data.objects.new("t", None); g_.objects.link(r_)
    for o in list(g_.objects):
        if o != r_:
            o.parent = r_
            if o.data: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = IRON2
    TW.append((r_, x, y, g_))
rainc = group("rainc"); RC = [(coin(rainc, r=.12, low=True, m=SILV), q.gauss(0, .55), q.gauss(0, .35), q.random(), [q.uniform(-7, 7) for _ in range(3)]) for _ in range(130)]

# the $100,000 note (our own drawing, not a copy of the real one)
bign = group("bign"); BG = bpy.data.objects.new("bg", None); bign.objects.link(BG); W2, H2 = 1.75, .80
box(bign, ORANGE, (0, 0, 0), (W2, .02, H2), BG, bevel=.01); box(bign, PAPER_, (0, -.012, 0), (W2 - .09, .02, H2 - .09), BG, bevel=.005); box(bign, ORANGE, (0, -.018, 0), (W2 - .13, .02, H2 - .13), BG, bevel=.005)
label(bign, "$100,000", PAPER_, .62, (0, -.05, .02), (math.radians(90), 0, 0), .02, "Inter-Black").parent = BG
for sx in (-1, 1):
    for sz in (-1, 1): label(bign, "100,000", PAPER_, .16, (sx * 1.18, -.045, sz * .52), (math.radians(90), 0, 0), .008).parent = BG
rays = group("rays"); RY = bpy.data.objects.new("ry", None); rays.objects.link(RY); RAYM = mat("ray", (1, .55, .03), .9, emit=.15)
for k in range(14): a_ = k * math.tau / 14; f_ = flat(rays, [(.3, -.05), (6, -.55), (6, .55), (.3, .05)], RAYM, 0, .02); f_.parent = RY; f_.rotation_euler = (0, 0, a_)
RY.rotation_euler = (math.radians(90), 0, 0)
cage = group("cage"); CG = bpy.data.objects.new("cg", None); cage.objects.link(CG); IR = mat("bars", (.07, .08, .10), .35, .8)
for k in range(12): a_ = k * math.tau / 12 + .13; rod(cage, IR, (.78 * math.cos(a_), .78 * math.sin(a_), 0), (.78 * math.cos(a_), .78 * math.sin(a_), 2.15), .036, 10).parent = CG
for z in (.05, 1.95, 2.15): prim("torus", cage, IR, (0, 0, z), (1, 1, 1), major_radius=.78, minor_radius=.05).parent = CG
prim("cylinder", cage, IR, (0, 0, 2.2), (.8, .8, .04), radius=1, depth=2, vertices=48).parent = CG
ruin = group("ruin")      # what's left of his house after wish 1: it stays like this in the next Shorts too
box(ruin, CREAMW, (-2.75, 3.3, .8), (.07, .8, .8), rot=(0, -.16, 0)); box(ruin, PINKW, (-1.7, 4.1, .6), (1.0, .06, .6), rot=(0, .1, 0)); box(ruin, MRED, (-1.7, 3.1, .55), (1.0, .7, .06), rot=(.35, .42, .1), bevel=.03); box(ruin, WOOD, (-2.2, 2.6, .35), (.9, .08, .05), rot=(0, .3, .4))
for i in range(120): bundle(ruin, (-1.8 + q.gauss(0, .6), 2.9 + q.gauss(0, .5), .05 + abs(q.gauss(0, .16))), (q.gauss(0, .4), q.gauss(0, .4), q.uniform(0, 6)), 1.2)

ALL = [town, mach, hman, mess, glasses, pack, cop, house, money, dimes, spray, litter, dlitter, one, saw, TW[0][3], TW[1][3], rainc, bign, rays, cage, ruin]
def only(*c):
    for x in ALL: x.hide_render = x not in c
pulse = lambda u, d=.22: math.sin(min(1, max(0, u / d)) * math.pi)
def spring(u): return 0 if u <= 0 else 1 - math.exp(-9 * u) * math.cos(22 * u)
MA = (.62, .55, 0); YA = -.42
def opening(u, v):      # u: smooth time, v: stepped time. u = 0 is the first picture and the last
    e = ease(u / 3.2); blink = max(pulse(v - 1.0, .25), pulse(v - 2.45, .2)); d = ease((v - C["w_exact"] + .15) / .3) * ease((3.0 - v) / .3)
    set_machine(MA, YA, "ask", max(.42 + .16 * d, blink), (-.75, -.7), .3 + .12 * math.sin(v * 11) * (v < 2.9 and v > 0), sq=.012 * math.sin(v * 5))
    r_ = ease((v - 2.3) / .45); pose(HM, (-.88, -.62, .035 * abs(math.sin(v * 5.2)) * (v < 2.3)), .72, (.35, .3 + .25 * r_), (-.25, -1.75 * r_), (math.radians(-13), 0, .06 * math.sin(v * 3)), (.55, .75), (1.2 + .4 * r_, .7 + .5 * r_))
    look((lerp(-.10, .02, e), lerp(-6.9, -6.2, e), lerp(1.85, 2.0, e)), (0, 0, lerp(1.38, 1.5, e)), 38, (0, -.4, 1.6), 3.2)
def gag(u, v, extra, who):      # it pokes its receipt out at him
    only(town, mach, *extra); k = spring(v - .06); set_machine((0, .4, 0), 0, "t%d" % who, .56, (-.55 if v < .35 else 0, -.35), .55 + .45 * min(1, max(0, k)), max(0, k), sq=.03 * pulse(v, .3))
    look((0, lerp(-6.0, -5.35, ease(u / 1.4)), 1.75), (0, 0, 1.55), 37, (0, -.3, 1.6), 3.5)

def frame(t):
    v = math.floor(t * 12 + 1e-6) / 12; i = max(k for k, s in enumerate(ST) if t >= s - 1e-6); u = t - ST[i]; uv = max(0, v - ST[i]); sunlight(-34, 44, 3.6, sky=.62)
    if i == 0: only(town, mach, hman); opening(t, v)
    elif i == 9:
        only(town, mach, hman); opening(0, 0)
        k = ease(uv / 1.0); P = HM["e"]; P.location.x = lerp(-2.6, -.88, k); P.location.z = .07 * abs(math.sin(uv * 13)) * (k < .99)      # he trudges back to where he started
        if k < .99: HM["arms"][0].rotation_euler[0] = .5 * math.sin(uv * 13); HM["arms"][1].rotation_euler[0] = -.5 * math.sin(uv * 13)
    elif i == 1:
        cut = C["w_bn"] + .95
        if t < cut:                                        # he types it in
            only(town, mach, hman); n = 1 + int(max(0, uv - .25) / .13); set_machine((0, .4, 0), 0, "b%d" % min(10, n), .30 if n >= 10 else .42, (-.7, -.8), .3, sq=.02 * pulse((uv - .25) % .13, .13) * (n < 10))
            tap = abs(math.sin(uv * 12)) * (n < 10); pose(HM, (-1.12, -.75, 0), 1.0, (.3, .5), (-.3, -1.75 - .3 * tap), (math.radians(-14), 0, 0), (.75, .8), (1.5, .4 if n < 10 else 1.3))
            e = ease(u / 1.6); look((lerp(-.1, .05, e), lerp(-5.9, -4.9, e), 2.05), (lerp(-.2, -.12, e), 0, 1.72), 38, (0, -.2, 2), 3.0)
        else:                                              # and out it comes
            k = t - cut; kv = max(0, v - cut); only(town, mach, hman, spray); set_machine(MA, YA, "b10", .16, (-.3, -.3), 1.25, sq=.03 * math.sin(kv * 30)); do_spray(k, MA, YA)
            h = abs(math.sin(kv * 7)) * .32; pose(HM, (-.95, -.6, h), .35 + .25 * math.sin(kv * 5), (2.6, 2.6), (0, 0), (math.radians(-8), 0, .1 * math.sin(kv * 9)), (0, .4), (2.3, 1.9)); look((lerp(-.1, .1, k / 1.8), lerp(-6.6, -7.3, ease(k / 1.8)), 1.7), (0, 0, 1.55), 38, (-.4, -.5, 1.5), 3.2)
    elif i == 2 and t < T_CR + .92:                         # the bedroom
        only(town, house, money, hman); play(BN, SIM1, (t - T_D0) * FPS); a = flo(t); op = ease(u / .45)
        for sx, r_, f_ in zip((-1, 1), ROOF, FL): r_.rotation_euler = (0, sx * lerp(-.42, 1.95, op) if False else sx * lerp(.42, -1.9, op) * -1, 0); f_.rotation_euler = (0, -sx * a, 0)
        z = man_drop(t); fall = max(0, t - T_CR); sag = 2 * math.sin(.07 * ease((t - C["w_ten"]) / (T_CR - C["w_ten"]))) * .4; BED.location = (.72, .62, FZ + .07 - sag * .8 - min(FZ - .55, 5 * fall * fall)); BED.rotation_euler = (0, .55 * min(1, fall * 2), 0)
        hit = max(0, t - T_CR - .55); SOFA.scale = (1 + .15 * (hit > 0), 1, .45 if hit > 0 else 1); LAMP.rotation_euler = (0, -1.3 * min(1, hit * 6), 0)
        if fall <= 0:
            w_ = ease((t - C["w_ten"]) / .3); pose(HM, (-.75, 0, z - sag * .6 + .05 * abs(math.sin(v * 8)) * (1 - w_)), .15 * math.sin(v * 5) * (1 - w_), (lerp(2.5, .9, w_),) * 2, (0, 0), (math.radians(lerp(-8, 14, w_)), 0, 0), (0, lerp(.6, -1, w_)), (lerp(2.2, 1.2, w_), lerp(1.4, .5, w_)))
        else: pose(HM, (-.75, 0, z), .1, (2.7, 2.7), (0, 0), (math.radians(-6), 0, .12 * math.sin(v * 14) * (fall < .6)), (0, .9 if fall < .6 else 0), (1.6, 2.2) if fall < .6 else (1.8, .4))
        zo = ease((t - C["w_bed"] - .5) / 1.3); sh = .05 * math.exp(-7 * hit) * math.sin(hit * 60) if hit > 0 else 0
        look((lerp(-.5, .15, ease(u / 4)), lerp(-7.3, -9.1, zo), lerp(3.3, 2.7, zo) + sh), (0, .2, lerp(2.85, 1.72, zo) + sh), 38)
    elif i == 2: gag(t - T_CR - .92, max(0, v - T_CR - .92), (litter,), 1)
    elif i == 3:                                           # smaller, please
        only(town, mach, hman, mess, litter, ruin); s_ = ease((uv - .7) / .35); set_machine(MA, YA, "small" if t > C["w_small"] else "ask", max(.5 - .2 * s_, pulse(uv - .3, .2)), (-.75, -.7), .3)
        pose(HM, (-.82, -.95, 0), .30, (lerp(.7, -.32, s_),) * 2, (-1.35, -1.35), (math.radians(-6), .06, .12 * math.sin(uv * 7)), (.5, .4), (1.4, .45 + .5 * abs(math.sin(uv * 9)))); look((-.15, lerp(-6.2, -5.7, u / 1.9), 1.75), (-.05, 0, 1.45), 38, (-.6, -.9, 1.3), 2.8)
    elif i == 4 and t < T_B:                                # one dime
        only(town, mach, hman, mess, one, ruin); set_machine((.95, 1.9, 0), -.35, "small", .45, (-.6, -.8), .35); dr = max(0, t - ST[4] - .15); z = .52 + max(0, 2.2 - 6 * dr * dr) if dr < .6 else .52 + .28 * abs(math.sin((dr - .6) * 6)) * math.exp(-(dr - .6) * 3)
        ONE.location = (.28, -2.35, z); ONE.scale = (.5,) * 3; ONE.rotation_euler = (math.radians(84), 0, .25 + 1.6 * math.exp(-dr * 1.1) * 2); near = ease((uv - .8) / .5)
        pose(HM, (-.62, -1.15, -.02), .42, (.9, .9), (-.9 * near, -.9 * near), (math.radians(8 + 8 * near), 0, 0), (.6, -.6), (1.6 + .6 * near, .7 + .5 * near)); look((lerp(.1, -.05, u / 2.6), -6.5, 1.25), (0, 0, 1.05), 38, (-.2, -1.7, 1), 2.4)
    elif i == 4:                                            # ten billion of them
        k = t - T_B; kv = max(0, v - T_B); only(town, mach, hman, mess, dimes, ruin); set_machine((MP[0], MP[1], 0), MYAW, "small", .05, (-.4, -.4), 1.5 if kv > .08 else .2, sq=.035 * math.sin(kv * 30)); play(DM, SIM2, k * FPS)
        s_ = ease((kv - .3) / 1.0); pose(HM, (lerp(-.75, -.98, s_), lerp(-1.2, -2.25, s_), lerp(0, -.25, s_)), .3 + .4 * math.sin(kv * 9) * s_, (2.4, 2.4), (.3 * math.sin(kv * 17), -.3 * math.sin(kv * 17)), (math.radians(-10), 0, .2 * math.sin(kv * 13)), (.4 * (1 - s_), .4), (1.9, 2.3), roll=.35 * s_ * math.sin(kv * 6))
        look((lerp(-.1, .15, k / 2), lerp(-7.0, -7.8, ease(k / 2)), lerp(1.8, 2.2, k / 2)), (0, 0, 1.3), 38, (0, -.8, 1.2), 4)
    elif i == 5 and t < EN[5] + .03:                        # the see-saw
        only(town, saw, TW[0][3], TW[1][3], rainc, hman); hit = C["w_eiffel"] + .12; k = t - hit; g = min(1, u / (hit - ST[5])); g = g if k < 0 else 1
        a = lerp(.27, .27 - .05, ease(g)) if k < 0 else lerp(.22, -.30, min(1, (k / .16) ** 2)) ; PL.rotation_euler = (0, a, 0); SH.scale = (.35 + .65 * g, .35 + .65 * g, .1 + .9 * g ** 1.3)
        for n_, (r_, x, y, _) in enumerate(TW):
            p_ = Vector((x * math.cos(a), y, 1.55 - x * math.sin(a) + .1)); r_.rotation_euler = (0, a, 0)
            if k > .16: m_ = k - .16; p_ += Vector((-.35 * m_ * (1 + n_), 0, (9.0 + 1.5 * n_) * m_ - 4.2 * m_ * m_)); r_.rotation_euler = (.4 * m_, a - 2.6 * m_ * (1 if n_ else -1), 0)
            r_.location = p_
        for o, x, y, ph, sp in RC: kk = (ph + u * 1.5) % 1; o.location = (-2.0 * math.cos(a) + x, y, lerp(8.5, 1.7, kk ** 1.5)); o.rotation_euler = [s_ * u + ph * 6 for s_ in sp]; o.hide_render = k > .1
        pose(HM, (.15, -1.9, 0), .1 if k < .1 else .35, (.35, .35) if k < .1 else (1.9, 2.2), (0, 0), (math.radians(-10 if k < .1 else -26), 0, -.35 if k < .1 else .2), (-.7 if k < .1 else .5, .8), (1.3, .8) if k < .1 else (1.9, 2.1))
        look((0, lerp(-13.2, -14.0, ease(u / 2.4)), 2.7), (0, 0, 2.9), 40)
    elif i == 5: gag(t - EN[5] - .03, max(0, v - EN[5] - .03), (dlitter,), 2)
    elif i == 6:                                            # the idea
        kk = t - (C["w_hk"] - .12); up = ease(kk / .5); only(*([town, hman, dlitter, ruin] + ([bign, rays] if kk > 0 else [])))
        if kk < 0: th = .10 * math.sin(uv * 4); pose(HM, (0, -1.0, 0), .12, (.15, .5), (-.2, -2.35), (math.radians(-4), .10, .14 + th), (.7 * math.sin(uv * 2.3), .9), (.8, .35)); look((lerp(-.3, 0, u / 2), -6.4, 1.6), (0, 0, 1.35), 38, (0, -1, 1.2), 2.6)
        else:
            pose(HM, (0, -1.0, .16 * abs(math.sin(max(0, v - C["w_hk"] + .12) * 7)) * math.exp(-kk)), 0, (2.35, 2.35), (0, 0), (math.radians(-9), 0, 0), (0, .8), (2.3, 1.7)); BG.location = (0, 1.4, lerp(-1.2, 2.72, spring(kk * .6) if kk < 1.5 else 1)); BG.scale = (1.08,) * 3; BG.rotation_euler = (0, .035 * math.sin(kk * 3), 0); RY.location = (0, 2.4, 2.6); RY.rotation_euler = (math.radians(90), kk * .25, 0); RY.scale = (max(.01, up),) * 3
            look((0, lerp(-6.4, -7.6, ease(kk / .6)), 1.7), (0, 0, lerp(1.35, 1.75, ease(kk / .6))), 38)
    elif i in (7, 8):                                       # off he goes, and here's the catch
        t0 = ST[7]; tp = C["w_prob"] - .05; tw = min(v, tp) - t0; cg = C["w_illegal"] - .02; walking = v < tp; ph = tw * 9; k = t - cg; kv = v - cg
        if i == 8 and t >= EN[8] + .03: gag(t - EN[8] - .03, max(0, v - EN[8] - .03), (dlitter,), 3); return
        only(town, hman, glasses, pack, dlitter, ruin, mach, *([cop] if v > tp + .1 else []), *([cage] if k > -.35 else [])); set_machine((1.55, 3.0, 0), -.3, "w3", .45, (-.8, -.5), .3)
        y = lerp(.6, -1.35, tw / (tp - t0)); shake = .05 * math.exp(-8 * max(0, k)) * math.sin(k * 60) if k > 0 else 0
        if walking: pose(HM, (.12 * math.sin(ph), y, .09 * abs(math.sin(ph))), .12 * math.sin(ph), (.35, .35), (.75 * math.sin(ph), -.75 * math.sin(ph)), (math.radians(-5), .10 * math.sin(ph), 0), (0, 0), (2.1, .55), roll=.07 * math.sin(ph))
        elif kv < 0: pose(HM, (0, y, 0), 0, (.3, .3), (0, 0), (0, 0, lerp(0, -.5, ease((v - tp - .25) / .3))), (0, 0), (.7, .4))
        else: pose(HM, (0, y, .10 * pulse(kv, .2)), 0, (.65, .65), (-1.35, -1.35), (math.radians(4), 0, .22 * math.sin(kv * 10) * math.exp(-kv * 2)), (0, 0), (1.5, 1.2 if kv < .5 else .35))
        CG.location = (0, y, max(0, 5.2 * (1 - ((k + .35) / .35) ** 2)) if k < 0 else .10 * abs(math.sin(k * 16)) * math.exp(-7 * k))
        s_ = ease((v - tp - .15) / .35); pose(CP, (lerp(-2.6, -1.12, s_), y - .15, .07 * abs(math.sin(v * 12)) * (s_ < 1)), .55, (.2, .3), (0, -1.5 * s_), (0, 0, .1), (.6, .1), (.1, .1))
        e = ease((t - tp) / .8); look((lerp(.25, -.1, ease((t - t0) / 3)), y - lerp(5.4, 5.9, e), 1.45 + shake), (lerp(0, -.22, e), y, lerp(1.15, 1.22, e) + shake), 38, (0, y - .3, 1.2), 2.6)

print("SETUP", round(time.time() - T00, 1), flush=True)
os.makedirs(OUT, exist_ok=True); N = round(DUR * FPS)
if len(sys.argv) > 4 and "," in sys.argv[4]: frames = [round(float(x) * FPS) for x in sys.argv[4].strip(",").split(",")]
else: a, b, s_ = (list(map(int, sys.argv[4:7])) + [0, N, 1][len(sys.argv) - 4:]) if len(sys.argv) > 4 else (0, N, 1); frames = range(a, min(b, N), s_)
if os.environ.get("REV"): frames = reversed(frames)
for f in frames:
    p = os.path.join(OUT, "f%05d.jpg" % f)
    if os.path.exists(p) and len(sys.argv) <= 4: continue
    t0 = time.time(); frame(f / FPS); sc.render.filepath = p; bpy.ops.render.render(write_still=True); print("FRAME", f, round(time.time() - t0, 1), flush=True)
