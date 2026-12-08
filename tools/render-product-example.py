"""Studio render of a coiled power cable (example product image for Taseer prototype)."""

import bpy, math
from mathutils import Vector

OUT = "/home/claude/render/product-example.png"

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


# ---------------- materials ----------------
def mat(name, color, rough, metal=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.25
    return m


sheath = mat("sheath", (0.008, 0.008, 0.009), 0.5, coat=0.5)
copper = mat("copper", (0.95, 0.52, 0.32), 0.22, metal=1.0)
backdrop_m = mat("backdrop", (0.86, 0.88, 0.875), 0.85)
core_cols = {
    "brown": (0.18, 0.07, 0.03),
    "black": (0.03, 0.03, 0.03),
    "grey": (0.35, 0.36, 0.36),
    "blue": (0.04, 0.12, 0.42),
}
core_m = {k: mat(k, c, 0.38, coat=0.2) for k, c in core_cols.items()}

# ---------------- cable coil (helix + tail) ----------------
R_CABLE = 0.075
R_COIL = 1.05
TURNS = 5.4
PITCH = R_CABLE * 2.05
pts = []
steps = int(TURNS * 64)
for i in range(steps + 1):
    t = i / 64 * 2 * math.pi
    r = R_COIL + 0.012 * math.sin(t * 3.1)  # slight irregularity, hand-wound feel
    pts.append(
        Vector((r * math.cos(t), r * math.sin(t), R_CABLE + PITCH * t / (2 * math.pi)))
    )
# tail: leave the top loop and drop toward the floor in front-right
last = pts[-1]
t_end = steps / 64 * 2 * math.pi
tangent = Vector((-math.sin(t_end), math.cos(t_end), 0)).normalized()
toward_cam = Vector((0.75, -1.0, 0)).normalized()
for i in range(1, 61):
    s = i / 60
    d = (tangent * (1 - s) + toward_cam * s).normalized()
    p = pts[-1] + d * 0.045
    p.z = max(R_CABLE, pts[-1].z - 0.012 * (1 + 2 * s))
    pts.append(p)
for i in range(1, 26):
    p = pts[-1] + toward_cam * 0.05
    p.z = max(R_CABLE, p.z - 0.02)
    pts.append(p)
tail_end = pts[-1]
tail_dir = (pts[-1] - pts[-2]).normalized()

curve = bpy.data.curves.new("coil", "CURVE")
curve.dimensions = "3D"
curve.bevel_depth = R_CABLE
curve.bevel_resolution = 10
curve.use_fill_caps = True
sp = curve.splines.new("POLY")
sp.points.add(len(pts) - 1)
for p, v in zip(sp.points, pts):
    p.co = (*v, 1)
coil = bpy.data.objects.new("coil", curve)
coil.data.materials.append(sheath)
scene.collection.objects.link(coil)


# ---------------- stripped end: 4 insulated cores + copper tips ----------------
def cylinder(name, radius, depth, loc, direction, material):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=depth, location=loc
    )
    o = bpy.context.active_object
    o.name = name
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(direction)
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    return o


side = tail_dir.cross(Vector((0, 0, 1))).normalized()
up = side.cross(tail_dir).normalized()
offsets = [("brown", 1, 1), ("black", -1, 1), ("grey", -1, -1), ("blue", 1, -1)]
r_core = R_CABLE * 0.42
for name, a, b in offsets:
    base = tail_end + side * (a * r_core * 0.95) + up * (b * r_core * 0.95)
    ins_len = 0.16
    cylinder(
        f"core_{name}",
        r_core,
        ins_len,
        base + tail_dir * (ins_len / 2),
        tail_dir,
        core_m[name],
    )
    cu_len = 0.07
    cylinder(
        f"cu_{name}",
        r_core * 0.62,
        cu_len,
        base + tail_dir * (ins_len + cu_len / 2),
        tail_dir,
        copper,
    )

# ---------------- seamless studio backdrop ----------------
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
floor = bpy.context.active_object
floor.data.materials.append(backdrop_m)
bpy.ops.mesh.primitive_cylinder_add(
    vertices=96, radius=6, depth=30, location=(0, 9, 6), rotation=(0, math.pi / 2, 0)
)
wall = bpy.context.active_object
wall.data.materials.append(backdrop_m)
bpy.ops.object.shade_smooth()


# ---------------- lights ----------------
def area(name, loc, size, energy, color=(1, 1, 1)):
    l = bpy.data.lights.new(name, "AREA")
    l.size = size
    l.energy = energy
    l.color = color
    o = bpy.data.objects.new(name, l)
    o.location = loc
    scene.collection.objects.link(o)
    d = Vector((0, 0, 0.5)) - Vector(loc)
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((0, 0, -1)).rotation_difference(d)


area("key", (-3.0, -2.2, 5.5), 3.0, 900, (1.0, 0.98, 0.95))
area("fill", (5.0, -3.5, 2.2), 5.0, 220, (0.92, 0.96, 1.0))
area("rim", (1.5, 4.5, 4.0), 2.5, 600)

world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.9, 0.92, 0.92, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.22
scene.world = world

# ---------------- camera ----------------
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 58
cam = bpy.data.objects.new("cam", cam_d)
cam.location = (3.4, -6.9, 4.4)
scene.collection.objects.link(cam)
target = Vector((0.75, -0.95, 0.32))
cam.rotation_mode = "QUATERNION"
cam.rotation_quaternion = (target - cam.location).to_track_quat("-Z", "Y")
scene.camera = cam

# ---------------- render ----------------
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 110
scene.cycles.use_denoising = True
scene.render.resolution_x = 1000
scene.render.resolution_y = 1000
scene.render.film_transparent = False
try:
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("rendered", OUT)
