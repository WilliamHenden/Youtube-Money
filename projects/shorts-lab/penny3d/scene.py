"""The polished demo ("one penny from everyone"), drawn in Blender (free, no credits).
Usage: python scene.py OUT_DIR WIDTH SAMPLES [first last step]
Needs `pip install bpy` (Python 3.13). Every frame is worked out from its time, so any range can be re-rendered."""
import bpy, sys, os, math, random, json
from mathutils import Vector, Euler
OUT, W, SAMP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
FPS = 24
T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../build/penny/timings.json")))
C, DUR = T["cues"], T["duration"]
S = {s["id"]: i for i, s in enumerate(T["scenes"])}
starts = [l["start"] - 0.1 for l in T["lines"]]; starts[0] = 0
rnd = random.Random(7)
import time; T00 = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4; sc.cycles.denoising_quality = "FAST"; sc.cycles.denoising_prefilter = "FAST"; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False; sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = W, W * 16 // 9
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 93
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - Punchy"
except Exception: pass

# ---------- materials ----------
def mat(name, col, rough=.6, metal=0, emit=0, vary=0, bump=0, bscale=40):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    if vary:   # each coin a slightly different brown to bright copper
        oi = nt.nodes.new("ShaderNodeObjectInfo"); r = nt.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.elements[0].color = (.20, .075, .035, 1); r.color_ramp.elements[1].color = (.95, .43, .24, 1)
        e = r.color_ramp.elements.new(.45); e.color = (.62, .24, .12, 1)
        nt.links.new(oi.outputs["Random"], r.inputs["Fac"]); nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    if bump:
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = bscale; n.inputs["Detail"].default_value = 6
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
        nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m
COPPER = mat("copper", (.9, .4, .22), .3, .82, vary=1)
SHINY = mat("shiny", (.95, .33, .13), .22, .9); FIG = mat("fig", (1, .72, .42), .45, .3)
HEAP = mat("heap", (.42, .17, .085), .5, .85, bump=.9, bscale=60)
GROUND = mat("ground", (.50, .42, .34), .85, bump=.15, bscale=8)
SKIN = mat("skin", (1, .80, .30), .35); INK = mat("ink", (.015, .015, .02), .25); WHITE = mat("white", (.95, .95, .95), .3)
SHIRT = mat("shirt", (.05, .16, .62), .55); IRON = mat("iron", (.20, .12, .075), .5, .4)
WALL = [mat("w%d" % i, c, .75) for i, c in enumerate([(.85, .36, .16), (.90, .62, .22), (.12, .42, .55), (.70, .17, .13)])]
GLASS = mat("glass", (.05, .09, .14), .08, .3); BRASS = mat("brass", (.85, .62, .25), .22, 1); LEAF = mat("leaf", (.12, .33, .09), .8, bump=.8, bscale=5)

# ---------- helpers ----------
def link(o, coll): coll.objects.link(o); return o
def group(name):
    c = bpy.data.collections.new(name); sc.collection.children.link(c); return c
MESHES = {}
def prim(kind, coll, m, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), smooth=True, bevel=0, **k):
    """A basic shape. Each shape's mesh is made once and shared, which keeps thousands of parts quick to set up."""
    key = (kind, smooth, m.name, tuple(sorted(k.items())))
    if key not in MESHES:
        getattr(bpy.ops.mesh, "primitive_%s_add" % kind)(**k); o = bpy.context.object; me = o.data; bpy.data.objects.remove(o)
        me.materials.append(m)
        if smooth: me.shade_smooth()
        MESHES[key] = me
    o = bpy.data.objects.new(kind, MESHES[key]); coll.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = scale
    if bevel:
        b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 3
    return o
def rod(coll, m, a, b, r, verts=8):
    a, b = Vector(a), Vector(b); d = b - a
    o = prim("cylinder", coll, m, (a + b) / 2, (r, r, d.length / 2), smooth=True, vertices=verts, radius=1, depth=2)
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o
def make_coin(detail=True):
    """A plain made-up penny (a raised 1 and a rim), radius 1. Not a copy of any real coin."""
    c = group("coinparts")
    prim("cylinder", c, COPPER, scale=(1, 1, .07), smooth=False, vertices=72 if detail else 20, radius=1, depth=2)
    if detail:
        prim("torus", c, COPPER, (0, 0, .07), (1, 1, .55), major_radius=.95, minor_radius=.05, major_segments=72, minor_segments=8)
        prim("torus", c, COPPER, (0, 0, -.07), (1, 1, .55), major_radius=.95, minor_radius=.05, major_segments=72, minor_segments=8)
        for side in (1, -1):
            bpy.ops.object.text_add(); t = bpy.context.object; t.data.body = "1"; t.data.align_x = "CENTER"; t.data.align_y = "CENTER"
            t.data.font = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Black.otf"); t.data.size = 1.45; t.data.extrude = .035; t.data.bevel_depth = .02
            t.location = (0, 0, .07 * side); t.rotation_euler = (0 if side > 0 else math.pi, 0, 0)
            bpy.ops.object.convert(target="MESH"); t = bpy.context.object
            for cc in list(t.users_collection): cc.objects.unlink(t)
            c.objects.link(t); t.data.materials.clear(); t.data.materials.append(FIG)
    bpy.ops.object.select_all(action="DESELECT")
    for o in c.objects: o.data = o.data.copy(); o.select_set(True)
    bpy.context.view_layer.objects.active = c.objects[0]
    bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    me = o.data; bpy.data.objects.remove(o); sc.collection.children.unlink(c); return me
COIN, LOW = make_coin(True), make_coin(False)
def coin(coll, loc=(0, 0, 0), r=.2, rot=(0, 0, 0), low=False, m=None):
    o = bpy.data.objects.new("c", LOW if low else COIN); coll.objects.link(o); o.location = loc; o.scale = (r, r, r); o.rotation_euler = rot
    if m: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = m
    return o

def man(coll, h=1.7):
    """The little big-headed man. Returns his empty and the parts that move."""
    e = bpy.data.objects.new("man", None); coll.objects.link(e); u = h / 1.7; P = {}
    def part(o): o.parent = e; return o
    part(prim("uv_sphere", coll, SHIRT, (0, 0, .62), (.17, .14, .26), segments=32, ring_count=20))
    for sx in (-1, 1): part(rod(coll, INK, (.08 * sx, 0, .42), (.09 * sx, 0, .03), .045)); part(prim("uv_sphere", coll, INK, (.09 * sx, -.05, .035), (.07, .12, .04)))
    head = bpy.data.objects.new("head", None); coll.objects.link(head); head.parent = e; head.location = (0, 0, .92); P["head"] = head
    def hp(o): o.parent = head; return o
    hp(prim("uv_sphere", coll, SKIN, (0, 0, .36), (.42, .38, .42), segments=48, ring_count=32))
    P["eyes"] = []
    for sx in (-1, 1):
        hp(prim("uv_sphere", coll, WHITE, (.15 * sx, -.31, .42), (.115, .08, .135)))
        P["eyes"].append(hp(prim("uv_sphere", coll, INK, (.15 * sx, -.385, .42), (.05, .03, .06))))
    P["mouth"] = hp(prim("uv_sphere", coll, INK, (0, -.355, .2), (.05, .03, .06)))
    P["arms"] = []
    for sx in (-1, 1):
        a = bpy.data.objects.new("arm", None); coll.objects.link(a); a.parent = e; a.location = (.16 * sx, 0, .76)
        r = rod(coll, SHIRT, (0, 0, 0), (0, 0, -.32), .045); r.parent = a
        hnd = prim("uv_sphere", coll, SKIN, (0, 0, -.36), (.07, .07, .07)); hnd.parent = a; P["arms"].append(a)
    e.scale = (u, u, u); P["e"] = e; return P

def building(coll, x, y, w, d, floors, m, fh=3.0):
    H = floors * fh
    prim("cube", coll, m, (x, y, H / 2), (w / 2, d / 2, H / 2), smooth=False, bevel=.08, size=2)
    prim("cube", coll, WHITE, (x, y, H + .15), (w / 2 + .25, d / 2 + .25, .18), smooth=False, bevel=.05, size=2)
    n = max(2, int(w // 2.6))
    for f in range(floors):
        for i in range(n):
            wx = x - w / 2 + (i + .5) * w / n
            prim("cube", coll, WHITE, (wx, y - d / 2, f * fh + 1.65), (.72, .06, .98), smooth=False, size=2)
            prim("cube", coll, GLASS, (wx, y - d / 2 - .05, f * fh + 1.65), (.6, .06, .86), smooth=False, size=2)
def tree(coll, x, y, s=1):
    rod(coll, IRON, (x, y, 0), (x, y, 2.2 * s), .14 * s)
    for i in range(4): prim("ico_sphere", coll, LEAF, (x + rnd.uniform(-.6, .6) * s, y + rnd.uniform(-.6, .6) * s, (2.7 + rnd.random()) * s), (1.05 * s,) * 3, subdivisions=3)

def eiffel(coll, x, y, H):
    """A simple lattice tower."""
    def half(z): return .19 * H * (1 - z) ** 1.9 + .006 * H
    zs = [0, .09, .18, .28, .40, .54, .70, .86]; r = .0055 * H
    pt = lambda sx, sy, z, inner=0: (x + sx * half(z) * (1 - inner), y + sy * half(z) * (1 - inner), z * H * .95)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for z0, z1 in zip(zs, zs[1:]): rod(coll, IRON, pt(sx, sy, z0), pt(sx, sy, z1), r * 1.5, 6)
    for z0, z1 in zip(zs, zs[1:]):
        for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
            if z0 >= .18: rod(coll, IRON, pt(*a, z0), pt(*b, z1), r * .7, 5); rod(coll, IRON, pt(*b, z0), pt(*a, z1), r * .7, 5)
            else:
                m0 = Vector(pt(*a, z0)).lerp(Vector(pt(*b, z0)), .3 if z0 else .26); m1 = Vector(pt(*a, z1)).lerp(Vector(pt(*b, z1)), .3)
                n0 = Vector(pt(*b, z0)).lerp(Vector(pt(*a, z0)), .3 if z0 else .26); n1 = Vector(pt(*b, z1)).lerp(Vector(pt(*a, z1)), .3)
                rod(coll, IRON, pt(*a, z0), m1, r * .7, 5); rod(coll, IRON, m0, pt(*a, z1), r * .7, 5); rod(coll, IRON, m0, m1, r, 5)
                rod(coll, IRON, pt(*b, z0), n1, r * .7, 5); rod(coll, IRON, n0, pt(*b, z1), r * .7, 5); rod(coll, IRON, n0, n1, r, 5)
    for z in (.18, .40, .86): prim("cube", coll, IRON, (x, y, z * H * .95), (half(z) * 1.18, half(z) * 1.18, .012 * H), smooth=False, size=2)
    rod(coll, IRON, (x, y, .8 * H), (x, y, H), r * 1.6, 8)

ease = lambda x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, x)))
lerp = lambda a, b, t: a + (b - a) * t

# ---------- world, sun, camera ----------
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); ramp = nt.nodes.new("ShaderNodeValToRGB")
nt.links.new(tc.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], ramp.inputs[0]); nt.links.new(ramp.outputs[0], bg.inputs[0])
ramp.color_ramp.elements[0].color = (.98, .80, .62, 1); ramp.color_ramp.elements[0].position = .0
ramp.color_ramp.elements[1].color = (.10, .34, .85, 1); ramp.color_ramp.elements[1].position = .75
e_ = ramp.color_ramp.elements.new(.16); e_.color = (.45, .70, 1, 1)
sd = bpy.data.lights.new("sun", "SUN"); sd.energy = 4.2; sd.angle = .03; sun = bpy.data.objects.new("sun", sd); sc.collection.objects.link(sun)
cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
def look(pos, tgt, lens=35, focus=None, fstop=2.8):
    cam.location = pos; cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); cd.lens = lens; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36
    cd.dof.use_dof = focus is not None
    if focus is not None: cd.dof.focus_distance = (Vector(focus) - Vector(pos)).length; cd.dof.aperture_fstop = fstop
def sunlight(az, el, energy=4.2, col=(1, .93, .82), sky=1.25):
    sun.rotation_euler = (math.radians(90 - el), 0, math.radians(az)); sd.energy = energy; sd.color = col; bg.inputs[1].default_value = sky

base = group("base"); prim("plane", base, GROUND, scale=(400, 400, 1), size=2)
street = group("street")
for i, (x, wd, fl) in enumerate([(-17, 9, 4), (-7, 9, 5), (3, 9, 4), (13, 9, 6), (23, 9, 4), (-27, 9, 5)]): building(street, x, 16, wd, 8, fl, WALL[i % 4])
for x in (-9, -1.5, 6, 14): tree(street, x, 9.5, .8)

# ---------- shots ----------
hero = group("hero"); HC = coin(hero, r=.5, m=SHINY)
hman = group("hman"); HM = man(hman)
def set_man(P, loc, yaw=0, arms=(.1, .1), fwd=(0, 0), headrot=(0, 0, 0), gaze=(0, 0), mouth=(1, 1)):
    P["e"].location = loc; P["e"].rotation_euler = (0, 0, yaw)
    for a, s, f, o in zip(arms, (1, -1), fwd, P["arms"]): o.rotation_euler = (f, a * s, 0)
    P["head"].rotation_euler = headrot
    for sx, o in zip((-1, 1), P["eyes"]): o.location = (.15 * sx + gaze[0] * .045, -.385, .42 + gaze[1] * .055)
    P["mouth"].scale = (.05 * mouth[0], .03, .06 * mouth[1])

def hero_coin(u):
    """The lone penny, falling in slow motion. u = 0 is the first frame of the Short AND its last."""
    z = lerp(2.55, .5, min(1, u) ** 1.35)
    HC.location = (0, -2.2, z); HC.rotation_euler = (math.radians(72) + u * 5.2, u * 1.1, .35 + u * 1.6)
    set_man(HM, (.0, 1.7, 0), 0, (.35, .35), headrot=(math.radians(lerp(-24, 6, u)), 0, 0), gaze=(0, lerp(1, -.8, u)), mouth=(1.1, 1.2))
    look((.0, -5.4, lerp(1.6, 1.1, ease(u))), (0, 0, lerp(1.45, .55, ease(u))), 34, HC.location, 1.6)
    sunlight(-35, 38)

rain = group("rain"); RP = []
for i in range(1500):
    r = rnd.uniform(.09, .14)
    RP.append((coin(rain, r=r, low=i > 400), rnd.uniform(-3.6, 3.6), rnd.uniform(-3.6, 5.5), rnd.uniform(0, 32), rnd.uniform(6.2, 8), [rnd.uniform(-7, 7) for _ in range(3)], rnd.uniform(0, 6.3), rnd.uniform(0, .16)))
def do_rain(t, dens):
    for i, (o, x, y, d, v, sp, ph, lay) in enumerate(RP):
        z = 5 + d - t * v; 
        if z > .05 + lay: o.location = (x, y, z); o.rotation_euler = (sp[0] * t + ph, sp[1] * t, sp[2] * t)
        else: o.location = (x, y, .03 + lay); o.rotation_euler = ((ph - 3.1) * .12, (sp[0]) * .05, ph)

def heap_mesh(coll, R, H, n, r, seed=1, x0=0, y0=0, low=True, zbase=0, front=False):
    """A cone of coins: a solid copper core with real coins lying all over the slope. Returns coins sorted by height."""
    q = random.Random(seed)
    core = prim("cone", coll, HEAP, (x0, y0, zbase + H / 2 - r * .3), (1, 1, 1), vertices=96, radius1=R, radius2=.02 * R, depth=H)
    cs = []
    for i in range(n):
        u = math.sqrt(q.random()); a = q.uniform(math.pi, 2 * math.pi) if front else q.uniform(0, 2 * math.pi)
        rr = u * R; z = H * (1 - u)
        tilt = math.atan2(H, R)
        o = coin(coll, (x0 + rr * math.cos(a), y0 + rr * math.sin(a), zbase + z + q.uniform(-.1, .5) * r), r * q.uniform(.85, 1.15), low=low)
        o.rotation_euler = (Euler((0, tilt + q.gauss(0, .35), a)).to_matrix() @ Euler((q.gauss(0, .35), 0, q.uniform(0, 6.3))).to_matrix()).to_euler(); cs.append(o)
    return core, cs
heap = group("heap"); HROOT = bpy.data.objects.new("hr", None); heap.objects.link(HROOT)
core, hcs = heap_mesh(heap, 21, 12.3, 5200, .42, front=True)
for o in [core] + hcs: o.parent = HROOT
heapst = group("heapst"); building(heapst, 25.5, 0, 8.5, 9, 4, WALL[0], fh=3.0); building(heapst, 36, 12, 9, 9, 5, WALL[1]); building(heapst, -29, 16, 9, 9, 4, WALL[2]); tree(heapst, 18, -9, .9); tree(heapst, -17, -13, .9)
hpman = group("hpman"); HP = man(hpman, 1.75)
pour = group("pour"); PP = [(coin(pour, r=.36, low=True), rnd.gauss(0, 1.5), rnd.gauss(0, 1.5), rnd.random(), [rnd.uniform(-6, 6) for _ in range(3)]) for _ in range(420)]

LEVEL = rod(pour, mat("level", (1, 1, 1), emit=3), (0, -4.2, 12.2), (20.5, -4.2, 12.2), .09); pour.hide_render = False
scale = group("scale"); BEAM = bpy.data.objects.new("beam", None); scale.objects.link(BEAM); BEAM.location = (0, 0, 9)
rod(scale, BRASS, (0, 0, 0), (0, 0, 9), .22, 24); prim("cylinder", scale, BRASS, (0, 0, .25), (2, 2, .25), radius=1, depth=2, vertices=64, bevel=.1); prim("uv_sphere", scale, BRASS, (0, 0, 9), (.42,) * 3)
b_ = rod(scale, BRASS, (-3.5, 0, 0), (3.5, 0, 0), .15, 16); b_.parent = BEAM
PAN = []
for sx in (-1, 1):
    p = bpy.data.objects.new("pan", None); scale.objects.link(p)
    for a in range(3):
        q = a * 2.094 + .5; k = rod(scale, BRASS, (0, 0, 0), (1.95 * math.cos(q), 1.95 * math.sin(q), -4.6), .035, 6); k.parent = p
    d = prim("cylinder", scale, BRASS, (0, 0, -4.65), (2.15, 2.15, .08), radius=1, depth=2, vertices=64, bevel=.04); d.parent = p; PAN.append(p)
sub = group("subL"); core2, cs2 = heap_mesh(sub, 1.95, 1.45, 1500, .085, seed=3, zbase=-4.57)
for o in [core2] + cs2: o.parent = PAN[0]
sub2 = group("subR"); eiffel(sub2, -.95, .15, 4.1); eiffel(sub2, .95, -.15, 4.1)
for o in sub2.objects:
    o.parent = PAN[1]; o.location.z -= 4.57

close = group("close"); core3, cs3 = heap_mesh(close, 5.2, 3.0, 5200, .115, seed=5, y0=4.6, low=False, front=True)
q = random.Random(9)
for i in range(420): coin(close, (q.uniform(-3, 3), q.uniform(-2.6, .4), .02 + q.random() * .03), .115, (q.gauss(0, .06), q.gauss(0, .06), q.uniform(0, 6)))
stacks = group("stacks"); ST = []
for i in range(16):
    x, y = (i % 4 - 1.5) * .34 - 1.25, -1.1 - (i // 4) * .34
    for k in range(26): ST.append((i, k, coin(stacks, (x + q.gauss(0, .006), y + q.gauss(0, .006), .02 + k * .0195), .135, (0, 0, q.uniform(0, 6)), low=False)))
handc = group("handc"); HDC = coin(handc, r=.11, m=SHINY)
ALL = [street, hero, hman, rain, heap, heapst, hpman, pour, scale, sub, sub2, close, stacks, handc]
def only(*c):
    for x in ALL:
        if x.hide_render != (x not in c): x.hide_render = x not in c      # only touch what changes: much faster

BEARDM = mat("beard", (.25, .11, .04), .9, bump=.6, bscale=12)
LOBES = [(0, 0, .8, .8), (-.62, .10, .52, .62), (.62, .10, .52, .62), (-.34, -.60, .46, .60), (.34, -.60, .46, .60), (0, -1.0, .40, .62), (-.42, 0, .44, 0), (.42, 0, .44, 0)]      # x, z, width, height: a big tuft, side tufts, a pointed end, a moustache
BRD = []
for _ in LOBES: o = prim("uv_sphere", hman, BEARDM, (0, 0, 0), (.3, .2, .3)); o.parent = HM["head"]; BRD.append(o)
BROW = [prim("uv_sphere", hman, BEARDM, (0, 0, 0), (.13, .06, .04)) for _ in range(2)]
for sx, o in zip((-1, 1), BROW): o.parent = HM["head"]; o.location = (.16 * sx, -.36, .60)
def grow_beard(g):
    """g = 0 is clean-shaven, 1 is 263 years without a shave. It turns from brown to white on the way."""
    for o in BRD + BROW: o.hide_render = g <= .02
    W, D, H, z = lerp(.20, .34, g), lerp(.10, .20, g), lerp(.10, .52, g), lerp(.10, -.30, g)
    for n, (o, (lx, lz, lw, lh)) in enumerate(zip(BRD, LOBES)):
        o.scale = (W * lw, D * (.8 if n else 1), H * lh if n < 6 else lerp(.03, .055, g))
        o.location = (lx * W, lerp(-.26, -.33, g) - (.04 if n else 0) - (.06 if n > 5 else 0), z + lz * H if n < 6 else .155); o.rotation_euler = (0, 0 if n < 6 else lx * .7, 0)
    for o in BROW: o.scale = (lerp(.09, .15, g), lerp(.03, .08, g), lerp(.02, .05, g))
    k = ease((g - .25) / .55); BEARDM.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (lerp(.25, .9, k), lerp(.11, .9, k), lerp(.04, .92, k), 1)

def frame(t):
    grow_beard(0)
    i = max(k for k, s in enumerate(starts) if t >= s); u = t - starts[i]; L = (starts + [DUR])[i + 1] - starts[i]
    if i == 0:
        only(street, hero, hman); hero_coin(min(1, u / C["p_penny"]) if u < C["p_penny"] else 1)
        if u > C["p_penny"]:                       # it lands and does a small bounce
            v = (u - C["p_penny"]); HC.location.z = .5 + abs(math.sin(v * 7)) * .35 * math.exp(-v * 4)
    elif i == 1:                                   # the rain starts
        only(street, hman, rain); do_rain(u + 1.05, 1)
        set_man(HM, (0, .6, 0), .1 * math.sin(u * 5), (1.9 + .25 * math.sin(u * 9), 1.9 + .25 * math.sin(u * 9 + 1)), headrot=(math.radians(-14), .1 * math.sin(u * 6), 0), gaze=(0, 1), mouth=(2.1, 1.9))
        look((0, lerp(-6.6, -5.4, ease(u / L)), 1.3), (0, 2, lerp(1.45, 1.7, u / L)), 32, (0, .6, 1.2), 2.2); sunlight(-35, 38)
    elif i == 2:                                   # knee-deep and looking worried
        only(street, hman, rain, close); do_rain(u + 2.4, 1)
        set_man(HM, (0, -.9 - .0, lerp(0, -.05, u / L)), .06 * math.sin(u * 11), (.9, .9), headrot=(math.radians(-8), 0, .12 * math.sin(u * 7)), gaze=(.8 * math.sin(u * 5), .7), mouth=(1.7, .5))
        look((lerp(-1.2, 1.0, ease(u / L)), -5.6, lerp(.7, 2.2, ease(u / L))), (0, 1.5, .8), 31, (0, -.9, 1.1), 2.5); sunlight(-35, 38)
    elif i == 3:                                   # the heap grows beside the building
        only(heap, heapst, hpman, pour); g = ease(.12 + .88 * min(1, u / (C["p_heap"] - starts[3] + 2.4)))
        HROOT.scale = (.25 + .75 * g, .25 + .75 * g, .06 + .94 * g); top = 12.3 * (.06 + .94 * g)
        for (o, x, y, ph, sp) in PP:
            k = (ph + u * .55) % 1; z = lerp(34, top - .5, k ** 1.4); o.location = (x * (1 - .4 * k), y, z); o.rotation_euler = [s * u + ph * 6 for s in sp]; o.hide_render = g > .995 and k < .3
        set_man(HP, (13.5, -20.5, 0), math.pi * .86, (.3, .3), headrot=(math.radians(-20), 0, 0))
        e = ease(u / (L * .75)); look((lerp(2, 8, e), lerp(-44, -76, e), lerp(2.2, 9, e)), (lerp(2, 8.5, e), 0, lerp(4, 2.5, e)), 34); LEVEL.hide_render = u < C["p_heap"] - starts[3] + .5; sunlight(-40, 34)
    elif i == 4:                                   # the scale
        only(scale, sub, sub2); k = u - .25
        a = math.radians(9) * math.exp(-max(0, k) * 1.1) * math.cos(max(0, k) * 3.6)
        BEAM.rotation_euler = (0, a, 0)
        for sx, p in zip((-1, 1), PAN): p.location = (sx * 3.5 * math.cos(a), 0, 9 - sx * 3.5 * math.sin(a))
        look((lerp(-3.2, 3.2, ease(u / L)), -19.5, lerp(5.2, 7.2, ease(u / L))), (0, 0, 3.6), 33); sunlight(-30, 36)
    elif i in (5, 6):                              # somebody has to count it: the light never changes (owner, 31 Dec: no flashing days), his beard shows the years
        only(street, close, hman, stacks, handc)
        n = 1 + int(u * 2) if i == 5 else 6 + int(u / L * 16 * 26)
        for (s, k, o) in ST: o.hide_render = s * 26 + k >= n
        bob = math.sin(u * (5 if i == 5 else 9))
        set_man(HM, (0, -1.2, -.42), .28, (.25, .25), fwd=(-1.15 + .2 * bob, -1.0), headrot=(math.radians(16), 0, .05 * bob), gaze=(-.4, -.8), mouth=(1.3, .35))
        HDC.location = (-.36, -1.72, .62 + .05 * bob); HDC.rotation_euler = (math.radians(70), 0, .3)
        look((lerp(1.5, .5, ease(u / L)) if i == 5 else lerp(.5, -.8, ease(u / L)), lerp(-5.6, -5.0, u / L) if i == 5 else lerp(-5.0, -5.9, u / L), 1.75), (-.25, 0, .3), 33, (0, -1.5, .8), 3.2)
        sunlight(-35, 38); g = max(0, min(1, (u - .3) / (L - 1.2))) if i == 6 else 0; grow_beard(g)
    else:                                          # "One.": back to the very first picture
        only(street, hero, hman); hero_coin(0)
        k = max(0, 1 - (u) / (C["p_one"] - starts[7])); HC.location.z += 3.2 * ease(k); HC.rotation_euler[0] -= k * 4

print('SETUP', round(time.time() - T00, 1), flush=True)
os.makedirs(OUT, exist_ok=True)
N = round(DUR * FPS)
if len(sys.argv) > 4 and "," in sys.argv[4]: frames = [round(float(x) * FPS) for x in sys.argv[4].split(",")]      # times in seconds, for stills
else:
    a, b, st = (list(map(int, sys.argv[4:7])) + [0, N, 1][len(sys.argv) - 4:]) if len(sys.argv) > 4 else (0, N, 1)
    frames = range(a, min(b, N), st)
if os.environ.get('REV'): frames = reversed(frames)      # a second copy can work from the end and meet the first in the middle
for f in frames:
    p = os.path.join(OUT, "f%05d.jpg" % f)
    if os.path.exists(p) and len(sys.argv) <= 4: continue      # carry on where a stopped render left off
    t0 = time.time(); frame(f / FPS); sc.render.filepath = p; bpy.ops.render.render(write_still=True); print("FRAME", f, round(time.time() - t0, 1), flush=True)
