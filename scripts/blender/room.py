# Wohnraum-Kulisse für die Renders: Eichentisch, Leinenläufer, Fenster mit
# Sonnenlicht und Vorhang, Sideboard, Regal, Bild, große Zimmerpflanze.
# Koordinaten in Metern, z=0 ist die Tischplatte, die Kamera blickt Richtung +y.
import bpy, math, random
from mathutils import Vector

FLOOR = -0.75          # Fußboden unter der Tischplatte
BACK = 2.4             # Rückwand
LEFT = -1.8            # Fensterwand
RIGHT = 2.4
TOP = 1.9              # Raumhöhe über der Tischplatte (Decke offen)


def _box(name, x0, x1, y0, y1, z0, z1, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0+x1)/2, (y0+y1)/2, (z0+z1)/2))
    o = bpy.context.object; o.name = name; o.scale = (x1-x0, y1-y0, z1-z0)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new('bev', 'BEVEL'); b.width = bevel; b.segments = 3
        bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    return o


def _cyl(name, x, y, z0, z1, r, mat, verts=48, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r if r2 is None else r2,
                                    depth=z1-z0, location=(x, y, (z0+z1)/2))
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    return o


def _principled(name, col, rough=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    return m, m.node_tree.nodes, m.node_tree.links, b


def mat_oak(name='Eiche', c1=(0.36, 0.22, 0.11), c2=(0.58, 0.40, 0.22), rough=0.38, scale=(1, 14, 1)):
    m, n, l, b = _principled(name, c1, rough)
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 6
    wv = n.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value = 9
    wv.inputs['Detail'].default_value = 10; wv.inputs['Roughness'].default_value = 0.7
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].color = (*c2, 1)
    cr.color_ramp.elements[0].position = 0.25
    l.new(tc.outputs['Object'], mp.inputs['Vector']); l.new(mp.outputs['Vector'], wv.inputs['Vector'])
    l.new(mp.outputs['Vector'], nz.inputs['Vector'])
    mx = n.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[2].default_value = 0.0
    l.new(wv.outputs['Fac'], mx.inputs[0]); l.new(nz.outputs['Fac'], mx.inputs[1])
    l.new(mx.outputs[0], cr.inputs['Fac']); l.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.05
    l.new(mx.outputs[0], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_plaster(col=(0.70, 0.66, 0.60)):
    m, n, l, b = _principled('Putz', col, 0.92)
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 60; nz.inputs['Detail'].default_value = 10
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (col[0]*0.93, col[1]*0.93, col[2]*0.93, 1)
    cr.color_ramp.elements[1].color = (*col, 1)
    l.new(nz.outputs['Fac'], cr.inputs['Fac']); l.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.08
    l.new(nz.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_linen(col=(0.28, 0.22, 0.15)):
    m, n, l, b = _principled('Leinen', col, 0.95)
    tc = n.new('ShaderNodeTexCoord')
    w1 = n.new('ShaderNodeTexWave'); w1.inputs['Scale'].default_value = 900; w1.bands_direction = 'X'
    w2 = n.new('ShaderNodeTexWave'); w2.inputs['Scale'].default_value = 900; w2.bands_direction = 'Y'
    for w in (w1, w2): w.inputs['Distortion'].default_value = 1.5; l.new(tc.outputs['Object'], w.inputs['Vector'])
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 25; l.new(tc.outputs['Object'], nz.inputs['Vector'])
    ad = n.new('ShaderNodeMath'); ad.operation = 'ADD'; l.new(w1.outputs['Fac'], ad.inputs[0]); l.new(w2.outputs['Fac'], ad.inputs[1])
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (col[0]*0.85, col[1]*0.85, col[2]*0.85, 1)
    cr.color_ramp.elements[1].color = (*col, 1); l.new(nz.outputs['Fac'], cr.inputs['Fac'])
    l.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25; bp.inputs['Distance'].default_value = 0.0005
    l.new(ad.outputs[0], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_curtain():
    m = bpy.data.materials.new('Vorhang'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links
    out = n['Material Output']; n.remove(n['Principled BSDF'])
    d = n.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value = (0.85, 0.82, 0.76, 1)
    t = n.new('ShaderNodeBsdfTranslucent'); t.inputs['Color'].default_value = (0.95, 0.9, 0.8, 1)
    tr = n.new('ShaderNodeBsdfTransparent')
    m1 = n.new('ShaderNodeMixShader'); m1.inputs[0].default_value = 0.6; l.new(d.outputs[0], m1.inputs[1]); l.new(t.outputs[0], m1.inputs[2])
    m2 = n.new('ShaderNodeMixShader'); m2.inputs[0].default_value = 0.35; l.new(m1.outputs[0], m2.inputs[1]); l.new(tr.outputs[0], m2.inputs[2])
    l.new(m2.outputs[0], out.inputs['Surface'])
    return m


def mat_emit(col, strength):
    m = bpy.data.materials.new('Licht'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links
    n.remove(n['Principled BSDF']); e = n.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = (*col, 1); e.inputs['Strength'].default_value = strength
    l.new(e.outputs[0], n['Material Output'].inputs['Surface'])
    return m


def mat_outside():
    m = bpy.data.materials.new('Draussen'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links
    n.remove(n['Principled BSDF']); e = n.new('ShaderNodeEmission'); e.inputs['Strength'].default_value = 2.2
    tc = n.new('ShaderNodeTexCoord'); sx = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sx.inputs[0])
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 6; nz.inputs['Detail'].default_value = 3
    l.new(tc.outputs['Generated'], nz.inputs['Vector'])
    ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 0.25
    l.new(nz.outputs['Fac'], ad.inputs[0]); l.new(sx.outputs[0], ad.inputs[2])
    cr = n.new('ShaderNodeValToRGB'); e2 = cr.color_ramp.elements
    e2[0].position = 0.45; e2[0].color = (0.12, 0.2, 0.08, 1); e2[1].position = 0.62; e2[1].color = (0.75, 0.85, 1.0, 1)
    x = e2.new(0.53); x.color = (0.3, 0.42, 0.18, 1)
    l.new(ad.outputs[0], cr.inputs['Fac']); l.new(cr.outputs['Color'], e.inputs['Color'])
    l.new(e.outputs[0], n['Material Output'].inputs['Surface'])
    return m


def mat_print():
    # abstraktes Bild im Rahmen (unscharf im Hintergrund)
    m, n, l, b = _principled('Bild', (0.8, 0.75, 0.65), 0.8)
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 2
    cr = n.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.42; e[0].color = (0.80, 0.74, 0.62, 1); e[1].position = 0.6; e[1].color = (0.20, 0.30, 0.22, 1)
    x = e.new(0.5); x.color = (0.62, 0.32, 0.18, 1)
    l.new(nz.outputs['Fac'], cr.inputs['Fac']); l.new(cr.outputs['Color'], b.inputs['Base Color'])
    return m


def _curtain(x, y0, y1, z0, z1, mat):
    nx, nz = 60, 6
    V = []; F = []
    for j in range(nz+1):
        for i in range(nx+1):
            t = i/nx; y = y0+(y1-y0)*t
            V.append((x+0.035*math.sin(t*math.pi*9)+0.01*math.sin(t*31), y, z0+(z1-z0)*j/nz))
    for j in range(nz):
        for i in range(nx):
            a = j*(nx+1)+i; F.append((a, a+1, a+nx+2, a+nx+1))
    me = bpy.data.meshes.new('vorhang'); me.from_pydata(V, [], F); me.update()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('vorhang', me); bpy.context.collection.objects.link(o); o.data.materials.append(mat)
    return o


def _books(x0, y0, z0, n, rnd, depth=0.2, lean_last=True):
    cols = [(0.45, 0.12, 0.08), (0.12, 0.2, 0.28), (0.72, 0.66, 0.55), (0.2, 0.3, 0.2), (0.55, 0.42, 0.25),
            (0.08, 0.08, 0.09), (0.6, 0.5, 0.42), (0.32, 0.18, 0.25)]
    x = x0
    for i in range(n):
        w = rnd.uniform(0.018, 0.04); h = rnd.uniform(0.19, 0.27)
        m, *_ = _principled('Buch', rnd.choice(cols), rnd.uniform(0.5, 0.8))
        _box('buch', x, x+w, y0, y0+depth*rnd.uniform(0.8, 1.0), z0, z0+h, m, bevel=0.002)
        x += w+0.002
    return x


def build_room(pot_mats=None, runner=True, wall_col=(0.56, 0.52, 0.46), bg_plant=True):
    rnd = random.Random(11)
    sc = bpy.context.scene
    oak = mat_oak()
    # Tisch: massive Eichenplatte mit Beinen
    _box('tischplatte', -1.0, 1.0, -0.48, 0.52, -0.035, 0.0, oak, bevel=0.004)
    leg = mat_oak('Eiche_Bein', scale=(14, 1, 1))
    for x in (-0.92, 0.92):
        for y in (-0.40, 0.44):
            _box('bein', x-0.03, x+0.03, y-0.03, y+0.03, FLOOR, -0.035, leg, bevel=0.003)
    if runner:
        _box('laeufer', -0.75, 0.75, -0.21, 0.19, 0.0, 0.0018, mat_linen(), bevel=0.0008)
    # Boden, Wände
    from scene import mat_wood_floor
    bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, FLOOR)); bpy.context.object.data.materials.append(mat_wood_floor())
    rug, *_ = _principled('Teppich', (0.42, 0.36, 0.30), 1.0)
    _box('teppich', -1.6, 1.6, -1.6, 1.7, FLOOR, FLOOR+0.008, rug, bevel=0.003)
    wall = mat_plaster(wall_col)
    _box('rueckwand', LEFT-0.2, RIGHT+0.2, BACK, BACK+0.15, FLOOR, TOP, wall)
    _box('wand_rechts', RIGHT, RIGHT+0.15, -4, BACK, FLOOR, TOP, wall)
    _box('sockelleiste', LEFT, RIGHT, BACK-0.015, BACK, FLOOR, FLOOR+0.08, mat_plaster((0.85, 0.84, 0.8)))
    # Fensterwand mit Öffnung y -0.5..1.5, z 0.05..1.6
    wy0, wy1, wz0, wz1 = -0.5, 1.5, 0.05, 1.6
    _box('wand_l1', LEFT-0.25, LEFT, -4, wy0, FLOOR, TOP, wall)
    _box('wand_l2', LEFT-0.25, LEFT, wy1, BACK, FLOOR, TOP, wall)
    _box('wand_l3', LEFT-0.25, LEFT, wy0, wy1, FLOOR, wz0, wall)
    _box('wand_l4', LEFT-0.25, LEFT, wy0, wy1, wz1, TOP, wall)
    frame, *_ = _principled('Fensterrahmen', (0.86, 0.86, 0.84), 0.4)
    fx0, fx1 = LEFT-0.17, LEFT-0.11
    for (a, b) in ((wy0, wy0+0.06), (wy1-0.06, wy1), ((wy0+wy1)/2-0.03, (wy0+wy1)/2+0.03)):
        _box('rahmen_v', fx0, fx1, a, b, wz0, wz1, frame)
    for (a, b) in ((wz0, wz0+0.06), (wz1-0.06, wz1), (1.05, 1.1)):
        _box('rahmen_h', fx0, fx1, wy0, wy1, a, b, frame)
    _box('fensterbank', LEFT-0.1, LEFT+0.12, wy0-0.05, wy1+0.05, wz0-0.02, wz0, frame, bevel=0.003)
    # Draußen: unscharfer Garten und Himmel hinter dem Fenster
    bpy.ops.mesh.primitive_plane_add(size=1, location=(LEFT-2.5, 0.5, 0.8), rotation=(0, math.radians(90), 0))
    o = bpy.context.object; o.scale = (6, 9, 1); o.data.materials.append(mat_outside())
    cur = mat_curtain()
    _curtain(LEFT+0.08, 1.05, 1.75, wz0-0.4, TOP, cur)
    _curtain(LEFT+0.08, -0.95, -0.35, wz0-0.4, TOP, cur)
    # Sideboard an der Rückwand mit Lampe, Vase, Büchern
    walnut = mat_oak('Nussbaum', (0.13, 0.075, 0.04), (0.2, 0.12, 0.07), 0.45)
    _box('sideboard', -0.45, 1.15, BACK-0.42, BACK-0.02, FLOOR+0.12, FLOOR+0.72, walnut, bevel=0.006)
    for x in (-0.4, 1.1):
        _box('sb_fuss', x-0.015, x+0.015, BACK-0.35, BACK-0.3, FLOOR, FLOOR+0.12, walnut)
    top = FLOOR+0.72
    ceramic, *_ = _principled('Keramik', (0.82, 0.78, 0.7), 0.3)
    _cyl('lampenfuss', 0.85, BACK-0.22, top, top+0.32, 0.06, ceramic, r2=0.035)
    _cyl('schirm', 0.85, BACK-0.22, top+0.30, top+0.52, 0.17, mat_emit((1.0, 0.78, 0.5), 2.5), r2=0.13)
    terra, *_ = _principled('Terrakotta', (0.55, 0.25, 0.14), 0.7)
    _cyl('vase', 0.2, BACK-0.2, top, top+0.28, 0.07, terra, r2=0.04)
    _books(0.42, BACK-0.3, top, 6, rnd)
    # Bild über dem Sideboard
    black, *_ = _principled('Rahmen', (0.03, 0.03, 0.03), 0.5)
    _box('bildrahmen', 0.05, 0.75, BACK-0.025, BACK, top+0.55, top+1.25, black)
    _box('bild', 0.09, 0.71, BACK-0.03, BACK-0.02, top+0.59, top+1.21, mat_print())
    # Regal rechts
    white, *_ = _principled('Regal', (0.82, 0.8, 0.76), 0.6)
    for k in range(5):
        z = FLOOR+0.05+k*0.42
        _box('regalboden', 1.35, 2.15, BACK-0.32, BACK-0.02, z, z+0.025, white)
        if k < 4:
            _books(1.4, BACK-0.3, z+0.025, rnd.randint(9, 16), rnd)
    for x in (1.33, 2.15):
        _box('regalseite', x, x+0.025, BACK-0.32, BACK-0.02, FLOOR, FLOOR+1.75, white)
    # große Zimmerpflanze im Terrakottatopf neben dem Sideboard
    if bg_plant and pot_mats is not None:
        from scene import plant
        _cyl('kuebel', -1.3, BACK-0.45, FLOOR, FLOOR+0.38, 0.2, terra, r2=0.17)
        plant(-1.3/0.001, (BACK-0.45)/0.001, (FLOOR+0.36)/0.001, 7, 420, 280, 1100, pot_mats, seed=99)
    # Becher und Bücherstapel auf dem Tisch (hinten links, unscharf)
    _cyl('tasse', -0.55, 0.3, 0.0, 0.09, 0.04, ceramic)
    _box('buch1', -0.82, -0.6, 0.12, 0.42, 0.0, 0.025, _principled('B1', (0.2, 0.3, 0.22), 0.7)[0], bevel=0.002)
    _box('buch2', -0.8, -0.62, 0.15, 0.40, 0.025, 0.045, _principled('B2', (0.7, 0.62, 0.5), 0.7)[0], bevel=0.002)

    # Licht: Sonne durchs Fenster (später Nachmittag), Himmelslicht im Fenster, Umgebung
    d = Vector((-0.78, 0.40, 0.40)).normalized()
    bpy.ops.object.light_add(type='SUN', location=(0, 0, 2)); s = bpy.context.object
    s.data.energy = 6.0; s.data.angle = math.radians(1.5); s.data.color = (1.0, 0.86, 0.68)
    s.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    bpy.ops.object.light_add(type='AREA', location=(LEFT-0.3, (wy0+wy1)/2, (wz0+wz1)/2)); a = bpy.context.object
    a.data.shape = 'RECTANGLE'; a.data.size = wy1-wy0; a.data.size_y = wz1-wz0; a.data.energy = 220
    a.data.color = (0.82, 0.9, 1.0); a.rotation_euler = (0, math.radians(90), 0)
    a.rotation_euler = Vector((1, 0, 0)).to_track_quat('-Z', 'Y').to_euler()
    w = sc.world; nt = w.node_tree
    env = nt.nodes.new('ShaderNodeTexEnvironment')
    import os
    env.image = bpy.data.images.load(os.path.join(bpy.utils.system_resource('DATAFILES'), 'studiolights', 'world', 'interior.exr'))
    bg = nt.nodes['Background']; nt.links.new(env.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.2
