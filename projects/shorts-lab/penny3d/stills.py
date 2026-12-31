"""Opening pictures in the one house style (owner, 31 December 2026). Usage: python stills.py OUT_DIR WIDTH SAMPLES [name ...]"""
import sys, os, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scene.py")).read(); exec(src[:src.index("# ---------- shots ----------")])
GREENP = mat("notepaper", (.34, .62, .36), .7); GREEND = mat("noteink", (.05, .22, .09), .6); CREAM = mat("cream", (.93, .90, .76), .7); WOOD = mat("wood", (.38, .18, .07), .5, bump=.25, bscale=3)
RIND = mat("rind", (.90, .52, .12), .38, bump=.12, bscale=14); CUT = mat("cut", (1, .83, .45), .6, bump=.3, bscale=30); BEARD = mat("beard", (.9, .9, .92), .9, bump=.6, bscale=12); STEEL = mat("steel", (.72, .74, .78), .25, 1); DARK = mat("dark", (.06, .07, .10), .6)
HM = None
# The house look: warmer and brighter than the first penny demo
def tint(m, c): m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1)
tint(SKIN, (1, .66, .10)); tint(GROUND, (.62, .46, .30)); tint(SHIRT, (.03, .15, .75)); tint(LEAF, (.12, .42, .07))
GOLD = mat("gold", (1, .60, .10), .24, 1); RED = mat("red", (.75, .05, .03), .4); PURP = mat("purp", (.28, .04, .42), .6); MARB = mat("marb", (.88, .84, .78), .3); TERRA = mat("terra", (.62, .22, .09), .7); PINK = mat("pink", (.95, .38, .42), .5); GREY = mat("grey", (.30, .28, .29), .8); BLACK = mat("black", (.02, .02, .025), .6)
SAND = mat("sand", (.85, .55, .25), .9, bump=.2, bscale=6); GREENB = mat("greenb", (.16, .50, .20), .6); CLOTH = mat("cloth", (.95, .93, .88), .8); MOULD = mat("mould", (.10, .28, .16), 1, bump=.8, bscale=25); FLOORW = mat("floorw", (.50, .25, .10), .45, bump=.1, bscale=3); COPP = mat("copp", (.86, .34, .15), .3, .9, bump=.12, bscale=7)
def recolour(coll, old, new):
    for o in coll.objects:
        if o.type == "MESH" and o.data.materials and o.data.materials[0] == old: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = new
def on(par, o, loc=None, rot=None):
    o.parent = par
    if loc: o.location = loc
    if rot: o.rotation_euler = rot
    return o
def ball(c, m, loc, sc_, par=None, rot=(0, 0, 0)): o = prim("uv_sphere", c, m, loc, sc_, rot, segments=32, ring_count=20); o.parent = par; return o
def box(c, m, loc, half, par=None, rot=(0, 0, 0), bevel=.02): o = prim("cube", c, m, loc, half, rot, size=2, smooth=False, bevel=bevel); o.parent = par; return o
def bundle(c, loc, rot=(0, 0, 0), k=1):
    e = bpy.data.objects.new("bn", None); c.objects.link(e); e.location = loc; e.rotation_euler = rot; e.scale = (k,) * 3
    prim("cube", c, GREENB, (0, 0, 0), (.16, .07, .035), size=2, smooth=False).parent = e; prim("cube", c, CREAM, (0, 0, 0), (.035, .072, .037), size=2, smooth=False).parent = e; return e
def set_man(P, loc, yaw=0, arms=(.1, .1), fwd=(0, 0), headrot=(0, 0, 0), gaze=(0, 0), mouth=(1, 1)):
    P["e"].location = loc; P["e"].rotation_euler = (0, 0, yaw)
    for a, s, f, o in zip(arms, (1, -1), fwd, P["arms"]): o.rotation_euler = (f, a * s, 0)
    P["head"].rotation_euler = headrot
    for sx, o in zip((-1, 1), P["eyes"]): o.location = (.15 * sx + gaze[0] * .045, -.385, .42 + gaze[1] * .055)
    P["mouth"].scale = (.05 * mouth[0], .03, .06 * mouth[1])
def label(coll, s, m, size, loc, rot, ext=.004, font="Inter-Black"):
    bpy.ops.object.text_add(); t = bpy.context.object; t.data.body = s; t.data.align_x = t.data.align_y = "CENTER"; t.data.font = bpy.data.fonts.load(f"/usr/share/fonts/opentype/inter/{font}.otf"); t.data.size = size; t.data.extrude = ext; t.data.materials.append(m)
    for c in list(t.users_collection): c.objects.unlink(t)
    coll.objects.link(t); t.location = loc; t.rotation_euler = rot; return t
def flat(coll, pts, m, z=0, th=.006):
    me = bpy.data.meshes.new("f"); n = len(pts); me.from_pydata([(x, y, z) for x, y in pts] + [(x, y, z + th) for x, y in pts], [], [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]); me.materials.append(m); o = bpy.data.objects.new("f", me); coll.objects.link(o); return o
def shoot(name):
    if len(sys.argv) > 4 and name not in sys.argv[4:]: return
    os.makedirs(OUT, exist_ok=True); sc.render.filepath = os.path.join(OUT, name + ".jpg"); bpy.ops.render.render(write_still=True); print("DONE", name, flush=True)
WANT = sys.argv[4:]
def want(n): return not WANT or n in WANT
def clear(*colls):
    for c in colls: c.hide_render = True
q = random.Random(4)

# 1. A made-up hundred, torn exactly in half
if want("rip"):
    a = group("rip"); street.hide_render = False; P = man(a); set_man(P, (0, .4, 0), 0, (1.75, 1.75), headrot=(math.radians(-4), 0, 0), gaze=(0, -.2), mouth=(1.9, .5))
    edge = [(q.uniform(-.045, .045), -.62 + 1.24 * k / 16) for k in range(17)]
    for sx in (-1, 1):
        n = bpy.data.objects.new("n", None); a.objects.link(n); kids = []
        W2, Hh = 1.25, .62; e = edge if sx > 0 else edge
        pts = ([(x, y) for x, y in e] + [(W2, Hh), (W2, -Hh)]) if sx > 0 else ([(-W2, -Hh), (-W2, Hh)] + [(x, y) for x, y in e[::-1]])
        kids.append(flat(a, pts, GREENP)); inner = [(x + .05 * sx, y * .86) for x, y in e]; ip = (inner + [(W2 - .09, Hh - .09), (W2 - .09, -Hh + .09)]) if sx > 0 else ([(-W2 + .09, -Hh + .09), (-W2 + .09, Hh - .09)] + inner[::-1]); kids.append(flat(a, ip, CREAM, .007, .003))
        kids.append(label(a, "100", GREEND, .36, (sx * .78, .27, .011), (0, 0, 0))); kids.append(label(a, "100", GREEND, .24, (sx * .92, -.36, .011), (0, 0, 0)))
        kids.append(prim("torus", a, GREEND, (sx * .02, 0, .011), (1, 1, .15), major_radius=.34, minor_radius=.02)) if False else None
        for k in range(4): kids.append(flat(a, [(sx * .16, -.12 - k * .1), (sx * .62, -.12 - k * .1), (sx * .62, -.15 - k * .1), (sx * .16, -.15 - k * .1)][::(1 if sx > 0 else -1)], GREEND, .010, .002))
        for o in [o for o in kids if o]: o.parent = n
        n.location = (sx * .32, -.55, 1.02); n.rotation_euler = (math.radians(84), sx * .20, 0); n.scale = (.86,) * 3
    look((0, -5.1, 1.35), (0, 0, .82), 36, (0, -.5, 1.2), 2.4); sunlight(-35, 38); shoot("rip"); clear(a)

# 2. A dollar a second: he has been waiting a while
if want("second"):
    b = group("sec"); notes = []
    def note(x, y, z, rot):
        o = bpy.data.objects.new("d", NOTE); b.objects.link(o); o.location = (x, y, z); o.rotation_euler = rot; o.scale = (.42,) * 3
    tmp = flat(b, [(-.5, -.22), (.5, -.22), (.5, .22), (-.5, .22)], GREENP, 0, .008); NOTE = tmp.data; bpy.data.objects.remove(tmp)
    for i in range(3600):
        r = 3.6 * math.sqrt(q.random()); an = q.uniform(0, 6.283); h = 1.25 * max(0, 1 - r / 3.6) ** 1.2; note(r * math.cos(an), 1.4 + r * math.sin(an) * .8, q.uniform(max(0, h - .22), h + .03), (q.gauss(0, .16), q.gauss(0, .16) + .2 * math.cos(an), q.uniform(0, 6.3)))
    for i in range(9): note(q.uniform(-1.3, 1.3), q.uniform(-.6, 1.6), 1.9 + i * .33, (q.uniform(-.9, .9), q.uniform(-.7, .7), q.uniform(0, 6)))
    P = man(b); set_man(P, (0, .15, .62), 0, (.35, .35), headrot=(math.radians(6), 0, .1), gaze=(0, .1), mouth=(.01, .01))
    bd = prim("uv_sphere", b, BEARD, (0, 0, 0), (.30, .20, .62)); bd.parent = P["head"]; bd.location = (0, -.27, -.12)
    for sx in (-1, 1): e_b = prim("uv_sphere", b, BEARD, (0, 0, 0), (.13, .06, .04)); e_b.parent = P["head"]; e_b.location = (.16 * sx, -.38, .60)
    look((0, -6.2, 1.9), (0, .3, .95), 36, (0, 0, 1.6), 2.6); shoot("second"); clear(b)

# 3. The edge of a coin, huge
if want("ridges"):
    c = group("ridge"); n = 119; vs = []; R = 1.5
    for z in (-.13, .13): vs += [(R * (1 - (.022 if k % 2 else 0)) * math.cos(k / (2 * n) * 6.2832), R * (1 - (.022 if k % 2 else 0)) * math.sin(k / (2 * n) * 6.2832), z) for k in range(2 * n)]
    N2 = 2 * n; me = bpy.data.meshes.new("r"); me.from_pydata(vs, [], [list(range(N2))[::-1], list(range(N2, 2 * N2))] + [[k, (k + 1) % N2, N2 + (k + 1) % N2, N2 + k] for k in range(N2)]); SILV = mat("silv", (.88, .87, .84), .24, .95); me.materials.append(SILV); o = bpy.data.objects.new("r", me); c.objects.link(o); holder = bpy.data.objects.new("h", None); c.objects.link(holder); o.parent = holder
    for side in (1, -1): x = prim("torus", c, SILV, (0, 0, .13 * side), (1, 1, .5), major_radius=1.38, minor_radius=.05, major_segments=96); x.parent = holder
    tx = label(c, "1", FIG, 2.0, (0, 0, .15), (0, 0, 0), .04); tx.parent = holder
    holder.location = (-.35, .2, 1.52); holder.rotation_euler = (math.radians(90), 0, math.radians(52))
    P = man(c, 1.35); set_man(P, (1.25, -1.35, 0), -.85, (.9, 1.5), fwd=(-.3, -.9), headrot=(0, 0, -.1), gaze=(-.6, -.2), mouth=(1.6, .35))
    prim("cube", c, STEEL, (.42, -1.28, .60), (.36, .05, .02), rot=(0, .05, .12), size=2, bevel=.01); rod(c, WOOD, (.76, -1.24, .585), (1.02, -1.21, .57), .05, 12)
    for i in range(260): z = prim("cube", c, SILV, (.35 + q.gauss(0, .26), -1.15 + q.gauss(0, .24), .015 + abs(q.gauss(0, .05))), (.035, .008, .012), rot=(q.uniform(0, 3), q.uniform(0, 3), q.uniform(0, 3)), size=2, smooth=False)
    look((1.0, -5.6, 1.9), (.15, 0, .85), 36, (.6, -1, 1.2), 2.6); shoot("ridges"); clear(c)

# 4. The bank vault full of cheese
if want("cheese"):
    street.hide_render = True; d = group("cheese"); r_ = .36
    def wheel(x, y, z): prim("cylinder", d, RIND, (x, y, z), (1, 1, 1), radius=r_, depth=.24, vertices=48, smooth=False, bevel=.05)
    for sx in (-1, 1):
        for row in range(12):
            y = -1.5 + row * .86
            for lv in range(9): wheel(sx * 1.55, y, .32 + lv * .47)
            for lv in range(10): prim("cube", d, WOOD, (sx * 1.55, y, .15 + lv * .47), (.44, .43, .025), size=2, smooth=False) if lv < 10 else None
            rod(d, WOOD, (sx * 1.13, y - .43, 0), (sx * 1.13, y - .43, 4.6), .035, 6)
    prim("cube", d, DARK, (0, 9.4, 2.5), (4, .1, 3), size=2, smooth=False); vd = prim("cylinder", d, STEEL, (0, 9.2, 1.6), (1.2, 1.2, .14), rot=(math.radians(90), 0, 0), radius=1, depth=2, vertices=64, bevel=.04); prim("torus", d, BRASS, (0, 8.98, 1.6), (.5, .5, .5), rot=(math.radians(90), 0, 0), major_radius=1, minor_radius=.09)
    for k in range(3): an = k * 1.047; rod(d, BRASS, (.5 * math.cos(an), 8.96, 1.6 + .5 * math.sin(an)), (-.5 * math.cos(an), 8.96, 1.6 - .5 * math.sin(an)), .035, 10)
    P = man(d); set_man(P, (0, .3, 0), 0, (1.15, 1.15), fwd=(-.9, -.9), headrot=(math.radians(-3), 0, 0), gaze=(0, -.2), mouth=(2.0, .5)); prim("cylinder", d, RIND, (0, -.22, .78), radius=.34, depth=.22, vertices=64, smooth=False, bevel=.05)
    for y in (0, 3.2, 6.4): ld = bpy.data.lights.new("l", "AREA"); ld.energy = 150; ld.size = 1.6; ld.color = (1, .85, .62); lo = bpy.data.objects.new("l", ld); d.objects.link(lo); lo.location = (0, y - .6, 4.6)
    look((0, -5.4, 1.55), (0, 1, 1.12), 34, (0, .2, 1.2), 2.2); sunlight(-10, 60, 1.2, sky=.35); shoot("cheese"); clear(d)

street.hide_render = False
# 5. The rats that kept coming back without their tails
def rat(c, x, y, yaw, k=1.0, up=0):
    e = bpy.data.objects.new("rat", None); c.objects.link(e); e.location = (x, y, 0); e.rotation_euler = (up, 0, yaw); e.scale = (k,) * 3
    ball(c, GREY, (0, 0, .24), (.20, .34, .21), e); ball(c, GREY, (0, -.36, .33), (.145, .20, .14), e); ball(c, PINK, (0, -.555, .32), (.035, .03, .03), e)
    for sx in (-1, 1):
        ball(c, GREY, (.12 * sx, -.27, .48), (.09, .03, .10), e); ball(c, PINK, (.12 * sx, -.297, .48), (.06, .012, .07), e); ball(c, WHITE, (.075 * sx, -.475, .40), (.045, .035, .055), e); ball(c, INK, (.078 * sx, -.505, .40), (.02, .014, .026), e)
        for yy in (-.22, .18): ball(c, PINK, (.12 * sx, yy, .03), (.05, .09, .03), e)
    box(c, CLOTH, (0, .345, .28), (.085, .012, .026), e, (.2, .75, 0), 0); box(c, CLOTH, (0, .350, .28), (.085, .012, .026), e, (.2, -.75, 0), 0); return e
if want("rats"):
    c = group("rats"); P = man(c); recolour(c, SHIRT, mat("vest", (.42, .20, .08), .8)); set_man(P, (-.15, .5, 0), .1, (.5, 2.35), headrot=(math.radians(4), 0, -.05), gaze=(.8, -.1), mouth=(1.5, 1.3)); hd = P["head"]
    HAT = mat('hat', (.16, .09, .05), .8); ball(c, HAT, (0, .02, .62), (.40, .37, .23), hd); prim("cylinder", c, HAT, (0, 0, .60), (.54, .52, .015), radius=1, depth=2, vertices=48).parent = hd
    for k in range(9):      # the bunch of tails in his raised hand
        a0 = (.42 + .01 * k, .42, 1.12); px, py, pz = .27, .40, 1.06; dx = (k - 4) * .016
        for j in range(7):
            nx, ny, nz = px + dx * .55 + .02 * math.sin(j * 1.4 + k), py - .02, pz - .10; rod(c, PINK, (px, py, pz), (nx, ny, nz), .030 - .003 * j, 8); ball(c, PINK, (nx, ny, nz), (.0295 - .003 * j,) * 3); px, py, pz = nx, ny, nz
    for x, y, yaw, k in ((-.72, -1.0, 2.6, 1.0), (.62, -1.15, -2.3, 1.05), (.05, -1.5, 2.95, .85), (1.15, .1, .5, .9), (-1.15, .3, -.5, .9), (-.45, -.25, .3, .8), (1.0, 2.0, -.6, .9), (-1.4, 2.2, .7, .9)): rat(c, x, y, yaw, k)
    box(c, WOOD, (0, 2.1, 2.42), (1.18, .05, .34)); label(c, "1 TAIL = 1 CENT", CREAM, .27, (0, 2.03, 2.42), (math.radians(90), 0, 0), .015)
    for sx in (-1, 1): rod(c, WOOD, (.95 * sx, 2.15, 0), (.95 * sx, 2.15, 2.2), .05)
    look((0, -5.4, 1.75), (0, 0, .95), 35, (0, -.4, .9), 3.2); sunlight(-35, 38); shoot("rats"); clear(c)

# 6. The emperor, the public toilet and the coin that did not smell
if want("wee"):
    c = group("wee"); street.hide_render = True
    for i in range(7):
        x = -4.5 + i * 1.5; prim("cylinder", c, MARB, (x, 3.4, 2), (.24, .24, 2), radius=1, depth=2, vertices=24); box(c, MARB, (x, 3.4, .12), (.36, .36, .12)); box(c, MARB, (x, 3.4, 4.0), (.36, .36, .14))
    box(c, MARB, (0, 3.4, 4.4), (6, .5, .28)); box(c, TERRA, (0, 5.2, 2), (7, .1, 2.6)); box(c, MARB, (0, .55, .28), (2.6, .42, .28), bevel=.04)
    for x in (-1.15, 1.15): prim("cylinder", c, BLACK, (x, .5, .565), (.19, .19, .006), radius=1, depth=2, vertices=40, smooth=False); prim("torus", c, MARB, (x, .5, .57), (1, 1, .5), major_radius=.21, minor_radius=.03)
    P = man(c); recolour(c, SHIRT, CLOTH); set_man(P, (0, .35, .20), 0, (.35, .55), fwd=(-.2, -2.0), headrot=(math.radians(-3), 0, .05), gaze=(.35, -.55), mouth=(.9, .35)); hd = P["head"]; ball(c, CLOTH, (0, 0, .42), (.27, .25, .34), P["e"]); prim("torus", c, PURP, (0, 0, .70), (1, .95, .9), major_radius=.17, minor_radius=.05).parent = P["e"]; label(c, 'WEE TAX', GOLD, .30, (0, .12, .27), (math.radians(90), 0, 0), .02)
    for k in range(16):
        an = -math.pi / 2 + (k - 7.5) * .36 + (.12 if k > 7 else -.12); ball(c, LEAF, (.41 * math.cos(an), .37 * math.sin(an), .56), (.10, .035, .045), hd, (0, -.5, an + math.pi / 2))
    for sx in (-1, 1): box(c, INK, (.15 * sx, -.40, .605), (.10, .02, .018), hd, (0, .35 * sx, 0), .005)
    g_ = coin(c, (.31, -.62, 1.13), .27, (math.radians(82), 0, .25)); g_.material_slots[0].link = "OBJECT"; g_.material_slots[0].material = GOLD
    for x, y, k in ((-1.05, -.75, 1), (1.15, -.55, .9)):
        ball(c, TERRA, (x, y, .30 * k), (.24 * k, .24 * k, .30 * k)); prim("cylinder", c, TERRA, (x, y, .62 * k), (.12 * k, .12 * k, .10 * k), radius=1, depth=2, vertices=32); prim("torus", c, TERRA, (x, y, .72 * k), (k, k, k), major_radius=.14, minor_radius=.03); prim("cylinder", c, mat("wee%s" % k, (.95, .75, .05), .1), (x, y, .705 * k), (.12 * k, .12 * k, .01), radius=1, depth=2, vertices=32)
    look((0, -4.5, 1.6), (0, 0, .92), 35, (0, -.3, 1.2), 2.6); sunlight(-35, 38); shoot("wee"); clear(c); street.hide_render = False

# 7. The king who gave away too much gold
if want("king"):
    c = group("king"); street.hide_render = True; pl = prim("plane", c, SAND, (0, 0, .01), (300, 300, 1), size=2)
    for x, y, w_, h_ in ((-4.2, 9, 1.7, 3.2), (-.8, 12, 1.4, 4.6), (3.6, 9.5, 1.8, 2.7), (7, 13, 2, 4), (-8, 13, 2, 4)):
        box(c, SAND, (x, y, h_ / 2), (w_, 1.4, h_ / 2), bevel=.12); box(c, DARK, (x, y - 1.41, .8), (.35, .03, .8), bevel=.01)
        for r_ in range(2, int(h_)): 
            for k in range(4): rod(c, WOOD, (x - w_ * .7 + k * w_ * .47, y - 1.75, r_), (x - w_ * .7 + k * w_ * .47, y - 1.3, r_), .05)
    P = man(c); recolour(c, SHIRT, CLOTH); recolour(c, INK, INK); set_man(P, (0, .4, .52), 0, (2.35, 2.1), headrot=(math.radians(-6), 0, .06), gaze=(0, .4), mouth=(2.4, 1.7)); hd = P["head"]; prim("cone", c, CLOTH, (0, 0, .36), (1, .9, 1), radius1=.36, radius2=.13, depth=.74, vertices=40).parent = P["e"]; prim("torus", c, GOLD, (0, 0, .70), (1, .85, 1), major_radius=.17, minor_radius=.035).parent = P["e"]
    prim("cylinder", c, GOLD, (0, 0, .74), (.27, .25, .06), radius=1, depth=2, vertices=40).parent = hd
    for k in range(9): an = k * 6.283 / 9; prim("cone", c, GOLD, (.25 * math.cos(an), .23 * math.sin(an), .86), (1, 1, 1), radius1=.07, radius2=.005, depth=.17, vertices=12).parent = hd; ball(c, RED, (.27 * math.cos(an + .35), .25 * math.sin(an + .35), .75), (.025,) * 3, hd)
    def gold(o): o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = GOLD; return o
    for i in range(2300):
        r = 3.4 * math.sqrt(q.random()); an = q.uniform(0, 6.283); h = .75 * max(0, 1 - r / 3.0) ** .8; gold(coin(c, (r * math.cos(an), .5 + r * math.sin(an) * .75, max(.03, h + q.uniform(-.08, .04))), q.uniform(.085, .11), (q.gauss(0, .3), q.gauss(0, .3) + .3 * math.cos(an), q.uniform(0, 6))))
    for i in range(130):
        sx = q.choice((-1, 1)); t_ = q.random(); gold(coin(c, (sx * (.45 + t_ * 1.25) + q.gauss(0, .1), q.uniform(-1.3, .5), 1.75 + 1.9 * t_ * (1.25 - t_) + q.gauss(0, .22)), q.uniform(.07, .1), [q.uniform(0, 6) for _ in range(3)]))
    look((0, -5.3, 1.2), (0, 0, 1.25), 35, (0, 0, 1.3), 2.6); sunlight(-35, 38, sky=1.1); shoot("king"); clear(c); street.hide_render = False

# 8. One coin, 20 kilos
if want("plate"):
    c = group("plate"); snow = mat("snow", (.93, .95, 1), .7, bump=.1, bscale=5); prim("plane", c, snow, (0, 0, .01), (300, 300, 1), size=2); P = man(c); recolour(c, SHIRT, mat("coat", (.10, .30, .16), .8)); set_man(P, (0, .2, 0), 0, (2.75, 2.75), headrot=(math.radians(10), 0, .04), gaze=(0, .9), mouth=(2.2, .5)); hd = P["head"]; prim("torus", c, RED, (0, 0, .80), (1, .9, 1.2), major_radius=.18, minor_radius=.07).parent = P["e"]; ball(c, RED, (.12, -.2, .62), (.05, .04, .2), P["e"])
    n = bpy.data.objects.new("pl", None); c.objects.link(n); n.location = (0, -.05, 2.42); n.rotation_euler = (math.radians(66), math.radians(-5), 0); box(c, COPP, (0, 0, 0), (1.18, .92, .07), n, bevel=.05)
    for x, y, k in ((-.86, .62, .20), (.86, .62, .20), (-.86, -.62, .20), (.86, -.62, .20), (0, 0, .40)): prim("torus", c, COPP, (x, y, .07), (1, 1, .5), major_radius=k, minor_radius=.03).parent = n; o = prim("cylinder", c, COPP, (x, y, .066), (k * .95, k * .95, .012), radius=1, depth=2, vertices=48, smooth=False); o.parent = n
    for t_, x, y, k in (("10", 0, 0, .42), ("X", -.86, .62, .22), ("X", .86, .62, .22), ("X", -.86, -.62, .22), ("X", .86, -.62, .22)): label(c, t_, FIG, k, (x, y, .085), (0, 0, 0), .02).parent = n
    for i in range(240): ball(c, WHITE, (q.uniform(-3, 3), q.uniform(-2.8, 6), q.uniform(0, 5)), (.022,) * 3)
    for sx in (-1, 1): rod(c, SHIRT if False else SKIN, (.27 * sx, .16, 1.08), (.52 * sx, -.12, 1.72), .05, 12)
    look((0, -5.6, 1.45), (0, 0, 1.40), 35, (0, -.4, 1.4), 2.8); sunlight(-35, 38); shoot("plate"); clear(c)

# 9. The spelling mistake that stopped a bank robbery
if want("robber"):
    c = group("robber"); 
    ls = [label(c, t_, RED if k == 1 else CLOTH, .66, (0, 1.3, 2.55), (math.radians(90), 0, 0), .10) for k, t_ in enumerate("FANDATION")]; bpy.context.view_layer.update(); ws = [o.dimensions.x for o in ls]; x = -(sum(ws) + .05 * 8) / 2
    for o, w_ in zip(ls, ws): o.location.x = x + w_ / 2; x += w_ + .05
    P = man(c); set_man(P, (-.1, -.25, 0), 0, (.55, 2.55), fwd=(0, -.25), headrot=(math.radians(-4), .06, .1), gaze=(.5, 1), mouth=(1.0, .9)); hd = P["head"]; recolour(c, SHIRT, CLOTH)
    for k in range(4): prim("torus", c, BLACK, (0, 0, .46 + k * .10), (1 - .13 * abs(k - 1.4), .82 - .12 * abs(k - 1.4), .7), major_radius=.17, minor_radius=.022).parent = P["e"]
    ball(c, BLACK, (0, -.02, .43), (.426, .372, .15), hd); ball(c, BLACK, (0, .03, .62), (.40, .36, .24), hd)
    sk = mat("sack", (.60, .42, .22), .9, bump=.3, bscale=9); ball(c, sk, (-.98, -.35, .45), (.44, .38, .46)); prim("cone", c, sk, (-.98, -.35, .97), (1, 1, 1), radius1=.10, radius2=.22, depth=.26, vertices=24); prim("torus", c, WOOD, (-.98, -.35, .87), (1, 1, 1), major_radius=.12, minor_radius=.025); label(c, "$", INK, .50, (-.98, -.735, .44), (math.radians(90), 0, 0), .01)
    for i in range(26): note_ = bundle(c, (q.uniform(-1.6, 1.3), q.uniform(-1.3, .5), .04), (0, 0, q.uniform(0, 3)))
    look((0, -5.5, 1.45), (0, 0, 1.28), 35, (0, -.4, 1.2), 2.8); sunlight(-35, 38); shoot("robber"); clear(c)

# 10. A billion dollars in the bedroom
if want("bedroom"):
    c = group("bedroom"); street.hide_render = True; WP = mat("wallp", (.20, .48, .62), .8); box(c, FLOORW, (0, 1, -.035), (2.1, 3.2, .05)); box(c, WP, (0, 4.1, 2), (2.1, .05, 2.2)); box(c, WP, (-2.05, 1, 2), (.05, 3.2, 2.2)); box(c, WP, (2.05, 1, 2), (.05, 3.2, 2.2))
    for i in range(11): box(c, DARK, (-2.0 + i * .4, 1, .015), (.006, 3.2, .002), bevel=0)
    pts = [(-.15, -2.0), (.12, -1.65), (-.05, -1.45), (.32, -1.1), (.16, -.9)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): flat(c, [(x0 - .05, y0), (x0 + .05, y0), (x1 + .035, y1), (x1 - .035, y1)], BLACK, .019, .002)
    for (x0, y0), (x1, y1) in (((.12, -1.65), (.62, -1.5)), ((-.05, -1.45), (-.55, -1.25)), ((.32, -1.1), (.8, -1.2)), ((-.15, -1.95), (-.7, -1.8))): flat(c, [(x0, y0 - .04), (x1, y1), (x0, y0 + .04)][::1], BLACK, .019, .002)
    def wall_of(x0, x1, y0, y1, top):
        nx, ny = int((x1 - x0) / .33), max(1, int((y1 - y0) / .15))
        for lz in range(int(top / .073)):
            for i in range(nx):
                for j in range(ny):
                    if j > 0 and i not in (0, nx - 1) and lz < int(top / .073) - 3: continue      # only the ones you can see
                    if q.random() < .985: bundle(c, (x0 + .165 + i * .33 + q.gauss(0, .006), y0 + .075 + j * .15 + q.gauss(0, .006), .04 + lz * .073), (0, 0, q.gauss(0, .04)))
    wall_of(-2.0, 2.0, 2.3, 3.4, 4.7); wall_of(-2.0, -1.0, .2, 2.3, 2.7); wall_of(1.0, 2.0, .2, 2.3, 3.1)
    BL = mat("blanket", (.72, .10, .07), .85, bump=.15, bscale=6); box(c, WOOD, (0, 2.15, .75), (.82, .06, .62), bevel=.05); box(c, WOOD, (0, .9, .28), (.80, 1.25, .16), bevel=.05); box(c, CLOTH, (0, .9, .50), (.76, 1.2, .14), bevel=.08); box(c, CLOTH, (0, 1.75, .74), (.55, .28, .12), bevel=.09); box(c, BL, (0, .45, .60), (.80, .85, .13), bevel=.10)
    P = man(c); set_man(P, (0, 1.25, .35), 0, (.9, .9), fwd=(-1.1, -1.1), headrot=(math.radians(4), 0, 0), gaze=(0, -.7), mouth=(1.5, .5)); hd = P["head"]; ncap = mat("ncap", (.95, .95, .98), .9); prim("cone", c, SHIRT, (.10, .05, .92), (1, .95, 1), rot=(0, .35, 0), radius1=.36, radius2=.03, depth=.62, vertices=40).parent = hd; prim("torus", c, ncap, (0, .02, .66), (1, .95, 1), major_radius=.34, minor_radius=.055).parent = hd; ball(c, ncap, (.22, .05, 1.22), (.08,) * 3, hd)
    for i in range(16): bundle(c, (q.uniform(-1.6, 1.6), q.uniform(-1.4, .1), .04), (0, 0, q.uniform(0, 3)))
    ld = bpy.data.lights.new("l", "AREA"); ld.energy = 170; ld.size = 2.4; ld.color = (1, .88, .70); lo = bpy.data.objects.new("l", ld); c.objects.link(lo); lo.location = (-.6, -1.6, 4.2); lo.rotation_euler = (math.radians(25), 0, 0)
    look((0, -5.0, 2.35), (0, .9, 1.12), 35, (0, 1, 1.4), 3.4); sunlight(-20, 48, 2.0, sky=.75); shoot("bedroom"); clear(c); street.hide_render = False

# 11. The tooth fairy's bill
if want("tooth"):
    c = group("tooth"); P = man(c); recolour(c, SHIRT, PINK); set_man(P, (.42, .1, 0), -.12, (1.0, 2.2), fwd=(-.5, -.2), headrot=(0, 0, .1), gaze=(-.7, -.5), mouth=(1.9, .45)); hd = P["head"]
    prim("cone", c, PINK, (0, 0, .50), (1, 1, 1), radius1=.46, radius2=.12, depth=.24, vertices=40).parent = P["e"]; WG = mat("wing", (.75, .90, 1), .1); 
    for sx in (-1, 1): ball(c, WG, (.42 * sx, .22, .98), (.36, .03, .22), P["e"], (0, -.55 * sx, 0)); ball(c, WG, (.34 * sx, .22, .62), (.25, .03, .15), P["e"], (0, .45 * sx, 0))
    prim("torus", c, GOLD, (0, 0, .72), (1, .92, 1), major_radius=.27, minor_radius=.025).parent = hd
    for k in range(5): prim("cone", c, GOLD, (.27 * math.sin((k - 2) * .45), -.25 * math.cos((k - 2) * .45), .80), radius1=.045, radius2=.004, depth=.16, vertices=12).parent = hd
    rod(c, GOLD, (.72, -.02, .95), (.90, -.2, 1.72), .018); star = [((.17 if k % 2 == 0 else .07) * math.sin(k * math.pi / 5), (.17 if k % 2 == 0 else .07) * math.cos(k * math.pi / 5)) for k in range(10)]; so = flat(c, star[::-1], GOLD, 0, .05); so.location = (.93, -.22, 1.82); so.rotation_euler = (math.radians(90), .2, 0)
    TE = mat("enamel", (.97, .95, .90), .12); t = bpy.data.objects.new("t", None); c.objects.link(t); t.location = (-.70, -.45, .70); t.rotation_euler = (0, -.08, .2)
    for x, y in ((-.2, -.15), (.2, -.15), (-.2, .15), (.2, .15)): ball(c, TE, (x, y, .38), (.30, .27, .30), t); prim("cone", c, TE, (x * 1.15, y, -.30), rot=(math.pi, 0, 0), radius1=.20, radius2=.05, depth=.72, vertices=24).parent = t
    ball(c, TE, (0, 0, .18), (.46, .36, .38), t)
    CB = mat("bill", (.97, .96, .92), .8); path = [(0, 1.02), (-.02, .7), (.03, .38), (.0, .1), (-.35, .02), (-.75, .03), (-1.2, .02), (-1.7, .03)]
    for (y0, z0), (y1, z1) in zip(path, path[1:]):
        me = bpy.data.meshes.new("b"); me.from_pydata([(-.17, y0, z0), (.17, y0, z0), (.17, y1, z1), (-.17, y1, z1)], [], [(0, 1, 2, 3)]); me.materials.append(CB); o = bpy.data.objects.new("b", me); c.objects.link(o); o.location = (.20, -.42, 0)
        L_ = math.hypot(y1 - y0, z1 - z0); m_ = max(2, int(L_ / .09))
        for k in range(m_): f_ = (k + .5) / m_; box(c, INK, (.17, -.42 + y0 + (y1 - y0) * f_ - .006, z0 + (z1 - z0) * f_ + .008), (.09, .008, .008), bevel=0)
    for i in range(150): coin(c, (q.uniform(-1.7, 1.7), q.uniform(-1.9, .9), .03), .09, (q.gauss(0, .1), q.gauss(0, .1), q.uniform(0, 6)))
    look((0, -5.3, 1.5), (0, 0, 1.0), 35, (0, -.3, 1.0), 2.8); sunlight(-35, 38); shoot("tooth"); clear(c)

# 12. Money that goes off like milk
if want("milk"):
    c = group("milk"); FR = mat("fridge", (.86, .90, .88), .25); street.hide_render = True; KW = mat("kw", (.92, .60, .20), .8); box(c, KW, (0, 1.6, 2.2), (4, .05, 2.4)); 
    for i in range(14):
        for j in range(12): box(c, CLOTH if (i + j) % 2 else RED, (-2.8 + i * .43, -2.6 + j * .43, .005), (.21, .21, .006), bevel=0)
    fx = -.55; box(c, FR, (fx, 1.35, 1.15), (.62, .05, 1.15), bevel=.04)
    for sx in (-1, 1): box(c, FR, (fx + .60 * sx, .95, 1.15), (.045, .42, 1.15), bevel=.03)
    for z in (.05, 2.27): box(c, FR, (fx, .95, z), (.62, .42, .05), bevel=.03)
    for z in (.62, 1.18, 1.72): box(c, FR, (fx, .95, z), (.56, .38, .015), bevel=.005)
    box(c, FR, (fx - 1.0, .22, 1.15), (.42, .05, 1.15), rot=(0, 0, .75), bevel=.04)
    for z, n_ in ((.10, 5), (.635, 4), (1.195, 5), (1.735, 3)):
        for k in range(n_ * 3): e = bundle(c, (fx - .36 + (k % 3) * .36 + q.gauss(0, .02), .78 + q.uniform(-.06, .1), z + .045 + (k // 3) * .078), (0, 0, q.gauss(0, .12))); [ball(c, MOULD, (e.location.x + q.uniform(-.14, .14), e.location.y - .07, e.location.z + q.uniform(-.02, .03)), (q.uniform(.02, .05), .015, q.uniform(.015, .035))) for _ in range(2)]
    P = man(c); set_man(P, (.62, -.15, 0), -.25, (.35, 1.0), fwd=(-2.05, -1.35), headrot=(math.radians(-4), .08, .2), gaze=(-.9, -.3), mouth=(1.8, .3)); hd = P["head"]
    n = bundle(c, (.10, -.86, 1.02), (math.radians(78), .15, .1), 1.9); [ball(c, MOULD, (x, -.04 + 0, 0) if False else (x, y, .036), (r_, r_, .012), n) for x, y, r_ in ((-.10, .02, .04), (.09, -.03, .05), (.12, .035, .025), (-.06, -.04, .025))]
    for k in range(4):
        px, py, pz = -.18 + k * .19, -.86, 1.22
        for j in range(7): nx, nz = px + .045 * math.sin(j * 1.1 + k), pz + .055; rod(c, mat("whiff%d%d" % (k, j), (.45, .75, .15), .9, emit=.3), (px, py, pz), (nx, py, nz), .011); px, pz = nx, nz
    ld = bpy.data.lights.new("l", "POINT"); ld.energy = 14; ld.shadow_soft_size = .15; lo = bpy.data.objects.new("l", ld); c.objects.link(lo); lo.location = (fx, .5, 2.0)
    look((0, -5.2, 1.5), (0, 0, 1.08), 35, (.2, -.4, 1.1), 2.8); sunlight(-30, 42); shoot("milk"); clear(c); street.hide_render = False

# 13. The penny, with the house look
if want("penny"):
    c = group("pennyc"); coin(c, (0, -2.2, 2.3), .56, (math.radians(76), 0, .35), m=SHINY); P = man(c); set_man(P, (0, 1.2, 0), 0, (.9, .9), headrot=(math.radians(-22), 0, 0), gaze=(0, 1), mouth=(1.5, 1.6)); look((0, -5.4, 1.6), (0, 0, 1.45), 34, (0, -1.6, 2), 2.4); sunlight(-35, 38); shoot("penny"); clear(c)
