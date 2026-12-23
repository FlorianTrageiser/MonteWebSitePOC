"""Montessori-Material als 3D-Bilder (Blender/Cycles, transparenter Hintergrund).

Aufruf: python material.py <ausgabeordner> <arbeitsordner> [name ...]
Braucht: pip install bpy pillow. Im Arbeitsordner liegen globus.png und schrift.ttf.
Einheit: 1 = 1 cm. Maße und Farben folgen dem echten Material.
"""
import math
import os
import sys

import bpy
from mathutils import Vector

OUT, WORK = sys.argv[1], sys.argv[2]

PINK = "#ef8fb0"
BOARD_PINK, BOARD_BLUE = "#ea8fa8", "#2c6fb5"
BEAD = {1: "#d11f1f", 2: "#1f8f43", 3: "#f08cb0", 4: "#ffdc14", 6: "#9a7cc6", 10: "#f6c03a"}


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = 48
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = .03
    s.render.resolution_percentage = 65
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 8
    s.render.film_transparent = True
    s.render.threads_mode = "FIXED"
    s.render.threads = 2
    s.view_settings.view_transform = "Standard"
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    w = bpy.data.worlds.new("w")
    s.world = w
    w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links
    # Heller Raum: oben hell, unten warm, damit Glanz etwas zum Spiegeln hat
    co, sep, ramp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = .42, (.36, .27, .22, 1)
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = .75, (.75, .78, .85, 1)
    add = n.new("ShaderNodeMath")
    add.operation = "MULTIPLY_ADD"
    add.inputs[1].default_value = add.inputs[2].default_value = .5
    l.new(co.outputs["Generated"], sep.inputs[0])
    l.new(sep.outputs["Z"], add.inputs[0])
    l.new(add.outputs[0], ramp.inputs[0])
    l.new(ramp.outputs[0], n["Background"].inputs[0])
    n["Background"].inputs[1].default_value = .55


def mat(name, color, rough=.4, metal=0, coat=0, sub=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = .08
    if sub:
        b.inputs["Subsurface Weight"].default_value = sub
        b.inputs["Subsurface Radius"].default_value = (.3, .15, .05)
    return m


def bump(m, scale, strength, dist=.02):
    n, l = m.node_tree.nodes, m.node_tree.links
    co, no, bu = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeBump")
    no.inputs["Scale"].default_value = scale
    no.inputs["Detail"].default_value = 4
    bu.inputs["Strength"].default_value = strength
    bu.inputs["Distance"].default_value = dist
    l.new(co.outputs["Object"], no.inputs["Vector"])
    l.new(no.outputs[0], bu.inputs["Height"])
    l.new(bu.outputs[0], n["Principled BSDF"].inputs["Normal"])
    return m


def wood(name="buche", light="#e9c597", dark="#c9955d", axis=0, scale=1.0, rough=.38):
    """Lackierte Buche mit feiner Maserung entlang der Achse."""
    m = mat(name, light, rough, coat=.25)
    n, l = m.node_tree.nodes, m.node_tree.links
    co, mp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeMapping")
    s = [2.2 * scale] * 3
    s[axis] = .12 * scale
    mp.inputs["Scale"].default_value = s
    big, fine, ramp, mix = n.new("ShaderNodeTexNoise"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeValToRGB"), n.new("ShaderNodeMath")
    big.inputs["Scale"].default_value, big.inputs["Detail"].default_value, big.inputs["Distortion"].default_value = .8, 5, .6
    fine.inputs["Scale"].default_value, fine.inputs["Detail"].default_value = 5, 6
    mix.operation = "MULTIPLY_ADD"
    mix.inputs[1].default_value = .45
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = .52, lin(dark)
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = .86, lin(light)
    l.new(co.outputs["Object"], mp.inputs[0])
    l.new(mp.outputs[0], big.inputs["Vector"])
    l.new(mp.outputs[0], fine.inputs["Vector"])
    l.new(fine.outputs[0], mix.inputs[0])
    l.new(big.outputs[0], mix.inputs[2])
    l.new(mix.outputs[0], ramp.inputs[0])
    l.new(ramp.outputs[0], n["Principled BSDF"].inputs["Base Color"])
    return m


def put(o, m, smooth=False, bevel=0):
    o.data.materials.clear()
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
    if bevel:
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = bevel, 3
        b.limit_method = "ANGLE"
    return o


def box(x, y, z, w, d, h, m, bevel=.08, rot=0):
    """Quader, z ist die Unterseite."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2), rotation=(0, 0, rot))
    o = bpy.context.object
    o.scale = (w, d, h)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return put(o, m, bevel=bevel)


def cyl(x, y, z, r, h, m, bevel=.05, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r, depth=h, location=(x, y, z + h / 2), rotation=rot)
    o = put(bpy.context.object, m, bevel=bevel)
    for p in o.data.polygons:
        p.use_smooth = len(p.vertices) == 4
    return o


def ball(x, y, z, r, m, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=(x, y, z))
    return put(bpy.context.object, m, True)


def lathe(profile, m, loc=(0, 0, 0), steps=128):
    """Drehkörper aus (radius, höhe)-Punkten."""
    v, f, k = [], [], len(profile)
    for i in range(steps):
        a = 2 * math.pi * i / steps
        v += [(r * math.cos(a), r * math.sin(a), z) for r, z in profile]
    for i in range(steps):
        j = (i + 1) % steps
        f += [(i * k + q, j * k + q, j * k + q + 1, i * k + q + 1) for q in range(k - 1)]
    me = bpy.data.meshes.new("l")
    me.from_pydata(v, [], f)
    me.validate()
    o = bpy.data.objects.new("l", me)
    o.location = loc
    bpy.context.collection.objects.link(o)
    return put(o, m, True)


def light(loc, size, power, color=(1, 1, 1), target=(0, 0, 4)):
    d = bpy.data.lights.new("a", "AREA")
    d.size, d.energy, d.color = size, power, color
    o = bpy.data.objects.new("a", d)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.collection.objects.link(o)


def shoot(name, w, h, size, look, elev=14, floor=True, samples=None, ortho=True):
    """Kamera von vorn, leicht von oben. size = sichtbare Höhe oder Breite (größere Seite) in cm."""
    s = bpy.context.scene
    k = size / 20
    light((-22 * k + look[0], -24 * k, 34 * k), 14 * k, 9500 * k * k, (1, .95, .88), look)
    light((30 * k + look[0], -18 * k, 14 * k), 18 * k, 2300 * k * k, (.85, .92, 1), look)
    light((4 * k + look[0], 26 * k, 26 * k), 12 * k, 4200 * k * k, (1, 1, 1), look)
    if floor:  # Regalbrett: für die Kamera unsichtbar, gibt aber Schatten und warmes Licht zurück
        bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, 0))
        p = put(bpy.context.object, mat("brett", "#e3bd8b", .6))
        p.visible_camera = False
    c = bpy.data.cameras.new("c")
    o = bpy.data.objects.new("c", c)
    bpy.context.collection.objects.link(o)
    e = math.radians(elev)
    dist = size * 5
    d = Vector((0, -math.cos(e), math.sin(e)))
    o.location = Vector(look) + d * dist
    o.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    c.clip_end = 5000
    c.sensor_fit = "AUTO"
    if ortho:
        c.type, c.ortho_scale = "ORTHO", size
    else:
        c.lens = 36 * dist / size
    s.camera = o
    s.render.resolution_x, s.render.resolution_y = w, h
    if w <= 96 or name.startswith("brett"):
        s.render.resolution_percentage = 100
    if samples:
        s.cycles.samples = samples
    s.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)


# ---------------------------------------------------------------- Material

def turm():
    """Rosa Turm: zehn Würfel von 10 cm bis 1 cm Kantenlänge."""
    m = bump(mat("rosa", PINK, .5, coat=.06), 6, .04)
    z = 0
    for i in range(10, 0, -1):
        box(0, 0, z, i, i, i, m, .07, math.radians(-30 + [0, .8, -.6, .5, -1, .7, -.4, 1.2, -1, .6][10 - i]))
        z += i
    shoot("turm", 420, 1200, 60, (0, 0, 27.6), ortho=False)


def perlen():
    """Goldenes Perlenmaterial: Tausenderkubus, Hunderterquadrat, Zehnerstab, Einerperle."""
    m = mat("gold", BEAD[10], .14, metal=.15, coat=1)
    wire = mat("draht", "#c9a24a", .25, metal=1)
    r = .375
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r * .985)
    src = put(bpy.context.object, m, True)
    src.location = (0, 0, -500)

    def grid(nx, ny, nz, loc, rot):
        e = bpy.data.objects.new("g", None)
        bpy.context.collection.objects.link(e)
        for x in range(nx):
            for y in range(ny):
                for z in range(nz):
                    if nx == ny == nz == 10 and 0 < x < 9 and 0 < y < 9 and 0 < z < 9:
                        continue
                    o = bpy.data.objects.new("p", src.data)
                    o.parent = e
                    o.location = ((x - (nx - 1) / 2) * 2 * r, (y - (ny - 1) / 2) * 2 * r, z * 2 * r + r)
                    bpy.context.collection.objects.link(o)
        if nx > 1:  # jeder Zehnerstab hat seinen Draht mit Öse
            for y in range(ny):
                for z in range(nz):
                    if 0 < y < ny - 1 and 0 < z < nz - 1:
                        continue
                    for sx in (-1, 1):
                        bpy.ops.mesh.primitive_torus_add(major_radius=.09, minor_radius=.03, major_segments=20, minor_segments=8,
                                                         rotation=(math.pi / 2, 0, 0))
                        t = put(bpy.context.object, wire, True)
                        t.parent = e
                        t.location = (sx * (nx * r + .05), (y - (ny - 1) / 2) * 2 * r, z * 2 * r + r)
        e.location, e.rotation_euler = loc, (0, 0, rot)

    a = math.radians(-28)
    grid(10, 10, 10, (-4.6, 3, 0), a)
    grid(10, 10, 1, (6.6, 2.4, 0), a)
    grid(10, 1, 1, (3.2, -4.6, 0), math.radians(-12))
    grid(1, 1, 1, (9.6, -5.2, 0), 0)
    shoot("perlen", 1400, 900, 24, (1.2, 0, 3.2), elev=16, ortho=False)


def zylinder():
    """Einsatzzylinder: Block aus Buche, zehn Zylinder mit Knauf von 10 x 10 bis 55 x 55 mm."""
    beech, end = wood(axis=0), wood("stirn", "#dcb27e", "#bd8850", axis=2)
    root = bpy.data.objects.new("r", None)
    bpy.context.collection.objects.link(root)
    d = [1 + .5 * i for i in range(10)]
    gap, L = 1.15, sum(d) + 1.15 * 11
    H, D = 6.6, 8.2
    block = box(0, 0, 0, L, D, H, beech, .15)
    x = -L / 2 + gap
    out = {5: (3.5, -8.5), 8: (13.5, -8.8)}
    for i, di in enumerate(d):
        cx = x + di / 2
        x += di + gap
        hole = cyl(cx, 0, H - di, di / 2 + .06, di + 1, end, 0)
        b = block.modifiers.new("h", "BOOLEAN")
        b.object, b.solver = hole, "EXACT"
        hole.hide_render = True
        hole.parent = root
        px, py, pz = (*out[i], 0) if i in out else (cx, 0, H - di)
        parts = [cyl(px, py, pz + .01, di / 2, di, end, .06)]
        knob = [(0, 0), (.32, 0), (.26, .35), (.3, .55), (.62, .85), (.72, 1.2), (.62, 1.55), (.32, 1.78), (0, 1.84)]
        parts.append(lathe(knob, end, (px, py, pz + di)))
        for p in parts:
            p.parent = root
    # Fase erst nach dem Bohren
    block.modifiers.move(0, len(block.modifiers) - 1)
    block.parent = root
    root.rotation_euler = (0, 0, math.radians(-22))
    shoot("zylinder", 1700, 800, 52, (1, 0, 3), elev=16, ortho=False)


def buchstaben():
    """Sandpapierbuchstaben: Konsonant auf Rosa, Vokal auf Blau, in einer Leiste aus Buche."""
    font = bpy.data.fonts.load(os.path.join(WORK, "schrift.ttf"))
    sand = bump(mat("sand", "#ead9b8", .95), 26, .9, .05)
    lean = math.radians(-9)
    for ch, col, x, w in (("m", BOARD_PINK, -8.2, 14.5), ("a", BOARD_BLUE, 7.6, 12.5)):
        e = bpy.data.objects.new("e", None)
        bpy.context.collection.objects.link(e)
        b = box(0, 0, 0, w, .7, 18, bump(mat("brett" + ch, col, .4, coat=.2), 5, .03), .12)
        t = bpy.data.curves.new("t", "FONT")
        t.body, t.font, t.size, t.extrude, t.bevel_depth, t.offset = ch, font, 20, .05, .02, .1
        t.align_x = "CENTER"
        o = bpy.data.objects.new("t", t)
        t.materials.append(sand)
        o.rotation_euler = (math.pi / 2, 0, 0)
        o.location = (0, -.4, 5.4)
        bpy.context.collection.objects.link(o)
        for q in (b, o):
            q.parent = e
        e.location, e.rotation_euler = (x, .2, .9), (lean, 0, 0)
    w = wood(axis=0)
    box(0, -1.0, 0, 34, 1.5, 2.2, w, .18)
    box(0, 1.9, 0, 34, 1.8, 2.2, w, .18)
    box(0, .4, 0, 33.6, 2, .9, w, .05)
    shoot("buchstaben", 1400, 860, 37, (0, 0, 9.6), elev=14, ortho=False)


def globus():
    """Globus der Erdteile in den Montessori-Farben auf einem Buchenfuß."""
    m = mat("welt", "#ffffff", .34, coat=.35)
    n, l = m.node_tree.nodes, m.node_tree.links
    tex = n.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(WORK, "globus.png"))
    co = n.new("ShaderNodeTexCoord")
    l.new(co.outputs["UV"], tex.inputs[0])
    l.new(tex.outputs[0], n["Principled BSDF"].inputs["Base Color"])
    R, cz = 9, 14.6
    s = ball(0, 0, 0, R, m, 128)
    tilt = math.radians(23.4)
    e = bpy.data.objects.new("achse", None)
    bpy.context.collection.objects.link(e)
    # Kugel: Länge 0 zeigt nach -x; drehen, bis Europa und Afrika vorn stehen
    s.rotation_euler = (0, 0, math.radians(90 - 180 - 30))
    s.parent = e
    steel = mat("stahl", "#d5d9de", .22, metal=1)
    for z in (R + .35, -R - .35):
        c = cyl(0, 0, z - .45, .28, .9, steel, .04)
        c.parent = e
    beech = wood(axis=0)
    # Halbbogen aus Holz, rechts um die Kugel
    k, prof = 72, [(-.35, -.55), (.35, -.55), (.35, .55), (-.35, .55)]
    v, f = [], []
    for i in range(k + 1):
        a = -math.pi / 2 - .1 + (math.pi + .2) * i / k
        for dr, dy in prof:
            v.append(((R + 1.15 + dr) * math.cos(a), dy, (R + 1.15 + dr) * math.sin(a)))
    for i in range(k):
        f += [(i * 4 + q, i * 4 + (q + 1) % 4, i * 4 + 4 + (q + 1) % 4, i * 4 + 4 + q) for q in range(4)]
    f += [(3, 2, 1, 0), tuple(k * 4 + q for q in range(4))]
    me = bpy.data.meshes.new("bogen")
    me.from_pydata(v, [], f)
    arc = bpy.data.objects.new("bogen", me)
    bpy.context.collection.objects.link(arc)
    put(arc, beech, bevel=.12)
    arc.parent = e
    e.location, e.rotation_euler = (0, 0, cz), (0, tilt, 0)
    lathe([(0, 0), (6.2, 0), (6.4, .2), (6.4, .8), (6.1, 1.1), (3.2, 1.5), (1.5, 2.1), (1.0, 3.0), (.95, 4.6), (0, 4.7)], beech)
    shoot("globus", 900, 1040, 29, (1, 0, 11.7), elev=13, ortho=False)


def glocken():
    """Glocken: gleich große Metallglocken, weiße Sockel für Stammtöne, schwarzer für den Halbton."""
    metal = mat("glocke", "#dfe2e4", .13, metal=1)
    stem = mat("stiel", "#c9ccd0", .2, metal=1)
    white, black = mat("weiss", "#f3efe6", .35, coat=.3), mat("schwarz", "#17151a", .3, coat=.4)
    prof = [(0, 6.2), (.9, 6.1), (1.9, 5.7), (2.7, 5.0), (3.2, 4.1), (3.5, 3.1), (3.7, 2.2), (4.0, 1.5), (4.35, 1.05), (4.4, .9),
            (4.25, .92), (3.8, 1.4), (3.5, 2.1), (3.3, 3.0), (3.0, 4.0), (2.5, 4.8), (1.8, 5.45), (.9, 5.85), (0, 5.95)]
    for i, (x, m) in enumerate(((-15.6, white), (-5.2, black), (5.2, white), (15.6, white))):
        box(x, 0, 0, 8.6, 10.5, 1.9, m, .18)
        cyl(x, 0, 1.9, .42, 9.4, stem, .02)
        lathe([(0, 0), (1, 0), (1, .25), (.5, .5), (0, .5)], stem, (x, 0, 1.9))
        b = lathe(prof, metal, (x, 0, 6.6))
        sm = b.modifiers.new("s", "SUBSURF")
        sm.levels = sm.render_levels = 2
        ball(x, 0, 12.95, .5, stem)
    shoot("glocken", 1500, 640, 43, (0, 0, 6.4), elev=13, ortho=False)


def perle(n):
    """Eine Perle als nahtlose Kachel für Perlenstäbchen."""
    cyl(-1, 0, -.045, .045, 6, mat("draht", "#a9a9a6", .3, metal=1), 0, (0, math.pi / 2, 0)).location = (0, 0, 0)
    ball(0, 0, 0, .485, mat("perle", BEAD[n], .15, metal=.15 if n == 10 else 0, coat=1, sub=0 if n == 10 else .1), 64)
    light((-6, -30, 10), 30, 9000, target=(0, 0, 0))
    shoot(f"perle-{n}", 96, 96, 1, (0, 0, 0), elev=0, floor=False, samples=64)


def brett():
    """Regalbrett aus Birke, von vorn und leicht von oben."""
    box(0, 0, -6, 130, 22, 6, wood("birke", "#f0d3a6", "#d8ab72", axis=0, scale=.55), .25)
    shoot("brett", 2400, 176, 120, (0, -11, -1.6), elev=14, floor=False, samples=64)


def brett_tief():
    """Tieferes Brett für die Köpfe der Unterseiten, damit das Material ganz darauf steht."""
    box(0, 0, -4, 130, 22, 4, wood("birke", "#f0d3a6", "#d8ab72", axis=0, scale=.55), .25)
    shoot("brett-tief", 2400, 226, 120, (0, 0, -2), elev=20, floor=False, samples=64)


ALL = {"turm": turm, "perlen": perlen, "zylinder": zylinder, "buchstaben": buchstaben, "globus": globus, "glocken": glocken, "brett": brett, "brett-tief": brett_tief,
       **{f"perle-{n}": (lambda n=n: perle(n)) for n in BEAD}}

for name in sys.argv[3:] or ALL:
    reset()
    ALL[name]()
    print("fertig", name, flush=True)
