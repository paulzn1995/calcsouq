"""Local 3D render (Blender bpy, Cycles) for the fraud-refund thumbnail: a phone with a red alert, gold coins pouring out, an open padlock.
Free, no ElevenLabs credits. Setup: pip install bpy (Python 3.13). Usage: python thumb3d_fraud.py out.png [samples]"""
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
RED = mat("red", (1, .05, .02), .4, 0, 2.2); SCREEN = mat("screen", (.16, .008, .012), .15, 0, 1.1); WHITE = mat("white", (1, .95, .9), .4, 0, 6); BRASS = mat("brass", (.75, .42, .12), .28, 1)
# ---- phone: built flat in the XZ plane (faces -Y), then leaned back and turned
def rbox(c, s, m, r):
    o = box(c, s, m, 0); q = o.modifiers.new("b", "BEVEL"); q.width = r; q.segments = 8; q.limit_method = "ANGLE"
    for p in o.data.polygons: p.use_smooth = True
    return o
ph = [rbox((0, 0, 1.75), (1.72, .17, 3.5), CHROME, .08), rbox((0, -.03, 1.75), (1.64, .17, 3.42), DARK, .08), box((0, -.118, 1.75), (1.5, .012, 3.24), SCREEN, 0), cyl((0, -.13, 3.24), .045, .012, DARK, (math.pi / 2, 0, 0), 0)]
def tri(r, y, m, dep):  # upright warning triangle
    bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=r, depth=dep, location=(0, y, 2.2), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object
    bpy.ops.object.transform_apply(location=False, rotation=True)
    top = max(v.co.z for v in o.data.vertices); low = min(v.co.z for v in o.data.vertices)
    if sum(1 for v in o.data.vertices if v.co.z > top - .01) > 2:
        for v in o.data.vertices: v.co.z *= -1
        o.data.flip_normals()
    return put(o, m, .05)
ph += [tri(.62, -.16, RED, .08), box((0, -.215, 2.27), (.1, .03, .42), WHITE, .02), cyl((0, -.215, 1.98), .062, .03, WHITE, (math.pi / 2, 0, 0))]
parent(ph, (1.95, .3, .02), math.radians(-12)); ph[0].parent.rotation_euler[0] = math.radians(-9); ph[0].parent.scale = (1.3,) * 3
# ---- coins pouring out of the lower screen and spreading on the table
def coin(p, rot=(0, 0, 0)): cyl(p, .19, .05, GOLD, rot, .009)
for i in range(34):
    f = i / 33; x = 1.8 - .5 * f + rnd.uniform(-.42, .42); y = .1 - 1.55 * f + rnd.uniform(-.1, .1); z = max(.12, 1.25 - 1.5 * f ** 1.5 + rnd.uniform(-.1, .1))
    coin((x, y, z), (rnd.uniform(-1.1, 1.1), rnd.uniform(-1.1, 1.1), 0))
flat = []
for _ in range(4000):
    if len(flat) > 30: break
    q = (rnd.uniform(-.2, 2.8), rnd.uniform(-3.0, -1.0))
    if all(math.dist(q, f) > .4 for f in flat): flat.append(q); coin((*q, .027))
for (x, y, n) in [(1.0, -1.35, 5), (.5, -1.75, 3), (2.45, -1.75, 6)]:
    for i in range(n): coin((x + rnd.uniform(-.03, .03), y + rnd.uniform(-.03, .03), .08 + i * .052))
# ---- open padlock on the right
lk = [rbox((0, 0, .45), (1.0, .42, .85), BRASS, .09), cyl((0, -.22, .5), .11, .04, DARK, (math.pi / 2, 0, 0)), box((0, -.225, .34), (.07, .04, .24), DARK, 0)]
bpy.ops.mesh.primitive_torus_add(major_radius=.32, minor_radius=.075, location=(0, 0, 1.38), rotation=(math.pi / 2, 0, 0), major_segments=64, minor_segments=24); sh = bpy.context.object
bm = bmesh.new(); bm.from_mesh(sh.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -.01], context="VERTS"); bm.to_mesh(sh.data); bm.free()
for p in sh.data.polygons: p.use_smooth = True
put(sh, CHROME); lk += [sh, cyl((-.32, 0, 1.1), .075, .58, CHROME), cyl((.32, 0, 1.28), .075, .24, CHROME)]
parent(lk, (3.5, -1.35, 0), math.radians(-22)); lk[0].parent.scale = (.92,) * 3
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
