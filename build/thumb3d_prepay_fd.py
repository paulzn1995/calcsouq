"""Local 3D render (Blender bpy, Cycles) for the prepay-or-FD thumbnail: a tiled-roof house beside an open safe with gold.
Free, no ElevenLabs credits. Setup: pip install bpy (Python 3.13). Usage: python thumb3d_prepay_fd.py out.png [samples]"""
import bpy, bmesh, math, random, sys
from mathutils import Vector
out = sys.argv[1]; smp = int(sys.argv[2]) if len(sys.argv) > 2 else 160
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; rnd = random.Random(4)
def mat(n, col, rough=.5, metal=0, emit=0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    return m
WALL = mat("wall", (.82, .74, .62), .8); WOOD = mat("wood", (.16, .06, .025), .4); TILE = mat("tile", (.42, .085, .035), .55)
GLOW = mat("glow", (1, .55, .18), .5, 0, 5); GOLD = mat("gold", (1, .62, .13), .2, 1); STEEL = mat("steel", (.16, .19, .23), .32, .9)
DARK = mat("dark", (.02, .025, .035), .5, .5); CHROME = mat("chrome", (.75, .77, .8), .15, 1); FLOOR = mat("floor", (.018, .03, .05), .16, .1); GRASS = mat("grass", (.035, .12, .03), .9)
def put(o, m, bev=0):
    o.data.materials.append(m)
    if bev: q = o.modifiers.new("b", "BEVEL"); q.width = bev; q.segments = 3
    return o
def box(c, s, m, bev=.02, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.scale = s; bpy.ops.object.transform_apply(location=False, rotation=False); return put(o, m, bev)
def cyl(c, r, h, m, rot=(0, 0, 0), bev=.01, v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=c, rotation=rot, vertices=v); o = bpy.context.object
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return put(o, m, bev)
def parent(objs, loc, rz):
    e = bpy.data.objects.new("e", None); sc.collection.objects.link(e)
    for o in objs: o.parent = e
    e.location = loc; e.rotation_euler = (0, 0, rz)
before = set(sc.objects)
# ---- house (front faces -Y)
box((0, 0, .08), (3.9, 3.0, .16), GRASS, .05); box((0, 0, .2), (3.3, 2.4, .14), mat("plinth", (.35, .33, .3), .8)); box((0, .1, .95), (2.8, 1.8, 1.4), WALL)
def slab_roof(w, d, z, h):  # gable roof with rows of rounded tiles
    L = math.hypot(d / 2, h); a = math.atan2(h, d / 2)
    for s in (-1, 1):
        box((0, .1 + s * d / 4, z + h / 2), (w, L, .07), TILE, .01, (-s * a, 0, 0))
        for i in range(int(w / .115)):
            x = -w / 2 + .06 + i * .115
            for j in range(9):
                f = (j + .5) / 9; y = .1 + s * d / 2 * f; zz = z + h * (1 - f) + .045
                cyl((x, y, zz), .052, L / 9 * 1.12, TILE, (math.pi / 2 - s * a + (-.05 * s), 0, 0), 0, 12)
    cyl((0, .1, z + h + .06), .075, w, TILE, (0, math.pi / 2, 0), .01, 24)
    for s in (-1, 1):
        me = bpy.data.meshes.new("g"); x = s * (w / 2 - .22); me.from_pydata([(x, .1 - d / 2 + .25, z), (x, .1 + d / 2 - .25, z), (x, .1, z + h - .12)], [], [(0, 1, 2)]); o = bpy.data.objects.new("g", me); sc.collection.objects.link(o); put(o, WALL)
slab_roof(3.3, 2.7, 1.62, 1.0)
box((0, -.82, .72), (.55, .08, 1.0), WOOD); cyl((.18, -.88, .72), .03, .04, GOLD, (math.pi / 2, 0, 0))
for x in (-.85, .85):
    box((x, -.8, .98), (.62, .06, .62), WOOD); box((x, -.825, .98), (.5, .05, .5), GLOW, 0)
    box((x, -.86, .98), (.04, .03, .5), WOOD, 0); box((x, -.86, .98), (.5, .03, .04), WOOD, 0)
for y in (-.2, .5): box((1.4, y, .98), (.06, .4, .55), WOOD); box((1.425, y, .98), (.05, .3, .45), GLOW, 0)
for x in (-1.3, -.45, .45, 1.3): cyl((x, -1.08, .9), .06, 1.3, WOOD, bev=.01, v=24)
house = [o for o in sc.objects if o not in before]; parent(house, (-.15, .5, 0), math.radians(-24)); before = set(sc.objects)
# ---- open safe (front faces -Y)
W, D, Hh, t = 1.75, 1.3, 1.9, .13
for c, s in [((0, D / 2, Hh / 2), (W, t, Hh)), ((-W / 2, 0, Hh / 2), (t, D, Hh)), ((W / 2, 0, Hh / 2), (t, D, Hh)), ((0, 0, t / 2), (W, D, t)), ((0, 0, Hh), (W + t, D + t, t)), ((0, .08, Hh / 2), (W - t, D - .2, .05))]: box(c, s, STEEL, .03)
def bar(x, y, z, rz=0):
    o = box((x, y, z), (.42, .2, .13), GOLD, .015, (0, 0, rz))
    for v in o.data.vertices:
        if v.co.z > 0: v.co.x *= .84; v.co.y *= .72
for lvl, z in ((0, .2), (1, 1.05)):
    for k, n in enumerate((3, 2, 1) if lvl == 0 else (3, 2)):
        for i in range(n): bar((i - (n - 1) / 2) * .46, -.2, z + k * .132); bar((i - (n - 1) / 2) * .46, .08, z + k * .132)
dr = [box((.85, 0, Hh / 2), (1.65, .14, 1.75), STEEL, .03), cyl((.85, -.1, 1.05), .3, .05, CHROME, (math.pi / 2, 0, 0)), cyl((.85, -.16, 1.05), .09, .16, CHROME, (math.pi / 2, 0, 0))]
for a in range(0, 180, 60): dr.append(cyl((.85, -.2, 1.05), .025, .78, CHROME, (0, math.radians(a), 0), v=20))
e = bpy.data.objects.new("door", None); sc.collection.objects.link(e)
for o in dr: o.parent = e
e.location = (W / 2 + .05, -D / 2 - .02, 0); e.rotation_euler = (0, 0, math.radians(-38))
safe = [o for o in sc.objects if o not in before and o.parent is None]; parent(safe, (2.95, -.2, 0), math.radians(-10))
# ---- coins between and in front
def coin(x, y, z, rot=(0, 0, 0)): cyl((x, y, z), .17, .045, GOLD, rot, .008)
for (x, y, n) in [(1.05, -1.75, 9), (1.45, -1.95, 6), (.7, -2.05, 4), (1.95, -2.2, 3)]:
    for i in range(n): coin(x + rnd.uniform(-.015, .015), y + rnd.uniform(-.015, .015), .025 + i * .047)
flat = [(1.05, -1.75), (1.45, -1.95), (.7, -2.05), (1.95, -2.2)]
while len(flat) < 15:  # scattered coins that never overlap
    q = (rnd.uniform(.2, 3.4), rnd.uniform(-2.9, -2.0))
    if all(math.dist(q, f) > .37 for f in flat): flat.append(q); coin(*q, .025)
bpy.ops.mesh.primitive_plane_add(size=80); put(bpy.context.object, FLOOR)
# ---- light + camera
def area(loc, tgt, size, power, col):
    l = bpy.data.lights.new("a", "AREA"); l.size = size; l.energy = power; l.color = col; o = bpy.data.objects.new("a", l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
area((-4, -6, 6), (1, 0, .8), 3, 620, (1, .86, .68)); area((7, -4, 4), (2.5, 0, 1), 2.5, 330, (.55, .75, 1)); area((1, 6, 5), (1, 0, 1), 4, 700, (.3, .65, 1)); area((2.6, -3.6, 2.6), (2.95, 0, .7), 1, 90, (1, .8, .5))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.012, .03, .06, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.2
c = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", c); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (1.35, -11.2, 3.1); cam.rotation_euler = (Vector((1.35, 0, .95)) - cam.location).to_track_quat("-Z", "Y").to_euler(); c.lens = 30; c.shift_x = -.265; c.shift_y = .07
c.dof.use_dof = True; c.dof.focus_distance = 10.2; c.dof.aperture_fstop = 4
sc.render.engine = "CYCLES"; sc.cycles.samples = smp; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
pct = 100 if smp > 60 else 50
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1280, 720, pct; sc.render.filepath = out; bpy.ops.render.render(write_still=True)
