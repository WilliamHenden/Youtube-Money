"""Rough opening pictures for the four other polished ideas. Usage: python stills.py OUT_DIR WIDTH SAMPLES"""
import sys, os, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scene.py")).read(); exec(src[:src.index("# ---------- shots ----------")])
GREENP = mat("notepaper", (.34, .62, .36), .7); GREEND = mat("noteink", (.05, .22, .09), .6); CREAM = mat("cream", (.93, .90, .76), .7); WOOD = mat("wood", (.38, .18, .07), .5, bump=.25, bscale=3)
RIND = mat("rind", (.90, .52, .12), .38, bump=.12, bscale=14); CUT = mat("cut", (1, .83, .45), .6, bump=.3, bscale=30); BEARD = mat("beard", (.9, .9, .92), .9, bump=.6, bscale=12); STEEL = mat("steel", (.72, .74, .78), .25, 1); DARK = mat("dark", (.06, .07, .10), .6)
HM = None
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
def clear(*colls):
    for c in colls: c.hide_render = True
q = random.Random(4)

# 1. A made-up hundred, torn exactly in half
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
look((0, -5.4, 1.55), (0, 1, 1.12), 34, (0, .2, 1.2), 2.2); sunlight(-10, 60, 1.2, sky=.35); shoot("cheese")
