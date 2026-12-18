import bpy
import math
import os
import random
from mathutils import Vector

# Cinematic Class 10 chemistry pilot: magnesium combustion in oxygen.
# Balanced equation: 2Mg + O2 -> 2MgO.
# MgO is an ionic solid; the final product is shown as a fine white oxide deposit,
# not as isolated MgO molecules.

random.seed(24)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
engines = scene.render.bl_rna.properties['engine'].enum_items.keys()
scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in engines else 'BLENDER_EEVEE'
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 288
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'
scene.render.film_transparent = False
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.render.image_settings.color_depth = '8'

# Studio world
world = bpy.data.worlds.new('Midnight laboratory') if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.003, 0.006, 0.014, 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.22

def principled(name, color, metallic=0.0, roughness=0.35, emission=None, strength=0.0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Metallic'].default_value = metallic
    bsdf.inputs['Roughness'].default_value = roughness
    if emission:
        socket = bsdf.inputs.get('Emission Color') or bsdf.inputs.get('Emission')
        if socket:
            socket.default_value = (*emission, 1)
        power = bsdf.inputs.get('Emission Strength')
        if power:
            power.default_value = strength
    return mat

steel = principled('Magnesium metal | brushed silver', (0.42, 0.49, 0.54), 0.88, 0.24)
dark = principled('Graphite ceramic work surface', (0.012, 0.018, 0.026), 0.32, 0.29)
white = principled('Hot magnesium oxide', (0.92, 0.94, 0.98), 0.08, 0.68)
textmat = principled('Typography', (0.82, 0.91, 1.0), 0.0, 0.4, (0.35, 0.55, 0.8), 0.35)
dimtext = principled('Secondary typography', (0.25, 0.46, 0.62), 0.0, 0.5, (0.05, 0.15, 0.25), 0.25)
flame = principled('White hot combustion', (1.0, 0.82, 0.48), 0.0, 0.22, (1.0, 0.82, 0.52), 18.0)
sparkmat = principled('Incandescent sparks', (1.0, 0.36, 0.06), 0.0, 0.25, (1.0, 0.18, 0.015), 9.0)
oxygenmat = principled('Oxygen molecules | muted red', (0.38, 0.025, 0.035), 0.15, 0.3, (0.14, 0.002, 0.004), 0.3)

# Work surface with a subtle machined edge
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.48))
table = bpy.context.object
table.name = 'Black ceramic laboratory platform'
table.dimensions = (15, 9, 0.8)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
table.data.materials.append(dark)
bev = table.modifiers.new('Soft machined edges', 'BEVEL')
bev.width = 0.18
bev.segments = 5
table.modifiers.new('Weighted corner normals', 'WEIGHTED_NORMAL')

# Magnesium ribbon: a real flattened, gently curled strip rather than atom balls.
path = [(-4.3, 0.0, 0.12), (-3.3, 0.0, 0.16), (-2.3, 0.0, 0.12),
        (-1.3, 0.0, 0.18), (-0.3, 0.0, 0.13), (0.7, 0.0, 0.17),
        (1.7, 0.0, 0.12), (2.7, 0.0, 0.16)]
verts = []
width = 0.22
thick = 0.045
for i, p in enumerate(path):
    prev = Vector(path[max(0, i-1)])
    nxt = Vector(path[min(len(path)-1, i+1)])
    tangent = (nxt - prev).normalized()
    side = Vector((-tangent.z, 0, tangent.x)).normalized()
    for w, h in [(-1,-1), (1,-1), (1,1), (-1,1)]:
        v = Vector(p) + side * width * 0.5 * w + Vector((0, thick * 0.5 * h, 0))
        verts.append(tuple(v))
faces = []
for i in range(len(path)-1):
    a = i*4
    b = (i+1)*4
    for j in range(4):
        faces.append((a+j, a+(j+1)%4, b+(j+1)%4, b+j))
faces.append((0,1,2,3))
a = (len(path)-1)*4
faces.append((a+3,a+2,a+1,a))
mesh = bpy.data.meshes.new('Ribbon strip geometry')
mesh.from_pydata(verts, [], faces)
mesh.materials.append(steel)
ribbon = bpy.data.objects.new('Curled magnesium ribbon', mesh)
scene.collection.objects.link(ribbon)
for poly in mesh.polygons:
    poly.use_smooth = True
bevel = ribbon.modifiers.new('Rounded ribbon edges', 'BEVEL')
bevel.width = 0.035
bevel.segments = 4
ribbon.modifiers.new('Polished normals', 'WEIGHTED_NORMAL')

# Oxidation glow follows the ribbon; the light source and hot region intensify over time.
def uv_sphere(name, loc, scale, material, segments=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=20, radius=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(material)
    for f in obj.data.polygons:
        f.use_smooth = True
    return obj

hot = uv_sphere('Brilliant white combustion core', (-0.4, -0.05, 0.42), (0.24, 0.2, 0.18), flame, 48)
for frame, scale in [(1, (0.001,)*3), (55, (0.001,)*3), (92, (0.6,0.55,0.8)), (145, (1.0,0.85,1.25)), (205, (0.7,0.65,0.9)), (288, (0.001,)*3)]:
    hot.scale = scale
    hot.keyframe_insert(data_path='scale', frame=frame)

# Flame plume: layered translucent-looking hot lobes, animated and softly emissive.
for i in range(9):
    z = 0.52 + i*0.22
    x = -0.45 + math.sin(i*0.9)*0.12
    size = 0.36 - i*0.022
    lobemat = flame if i < 3 else sparkmat
    puff = uv_sphere('Flame plume lobe %02d' % i, (x, 0.02, z), (size, size*0.72, size*1.5), lobemat, 24)
    for f, s in [(1,0.001), (65,0.001), (100,1.0), (145,1.0 + 0.12*math.sin(i)), (205,0.65), (250,0.001), (288,0.001)]:
        puff.scale = (size*s, size*0.72*s, size*1.5*s)
        puff.keyframe_insert(data_path='scale', frame=f)

# Sparks: many fine incandescent fragments with individual ballistic paths.
for i in range(95):
    start = Vector((-0.4 + random.uniform(-0.18,0.18), random.uniform(-0.12,0.12), random.uniform(0.25,0.8)))
    direction = Vector((random.uniform(-1.7,1.7), random.uniform(-0.6,0.6), random.uniform(0.35,2.3)))
    length = random.uniform(0.7, 2.4)
    end = start + direction.normalized()*length
    radius = random.uniform(0.012, 0.035)
    spark = uv_sphere('Molten spark %03d' % i, start, (radius, radius, radius*random.uniform(1.5,3.5)), sparkmat, 12)
    delay = random.randint(72, 118)
    for f, loc, sc in [(1, start, 0.001), (delay, start, 0.001), (delay+15, start, 1.0), (delay+62, end, 0.45), (delay+85, end, 0.001)]:
        spark.location = loc
        spark.scale = (radius*sc, radius*sc, radius*2.2*sc)
        spark.keyframe_insert(data_path='location', frame=f)
        spark.keyframe_insert(data_path='scale', frame=f)

# Oxygen molecules drift into the hot zone and fade as the reaction proceeds.
for i in range(16):
    x = random.uniform(-4.8, 4.0)
    z = random.uniform(0.7, 2.7)
    y = random.uniform(-0.7, 0.7)
    center = Vector((x,y,z))
    offset = Vector((0.12,0,0))
    for j, pos in enumerate((center-offset, center+offset)):
        atom = uv_sphere('Oxygen O2 molecule %02d atom %d' % (i,j), pos, (0.105,0.105,0.105), oxygenmat, 20)
        atom.keyframe_insert(data_path='location', frame=1)
        atom.location = Vector((-0.4,y,0.6)) + Vector((random.uniform(-0.2,0.2),0,random.uniform(-0.1,0.4)))
        atom.keyframe_insert(data_path='location', frame=170)
        atom.scale = (0.001,)*3
        atom.keyframe_insert(data_path='scale', frame=170)

# Fine white oxide residue appears on the ceramic surface after combustion.
for i in range(160):
    x = random.gauss(-0.2, 1.05)
    y = random.uniform(-0.48, 0.48)
    z = 0.035 + random.uniform(0,0.045)
    r = random.uniform(0.012,0.045)
    grain = uv_sphere('Magnesium oxide powder grain %03d' % i, (x,y,z), (r,r*0.8,r*0.45), white, 12)
    grain.scale = (0.001,)*3
    grain.keyframe_insert(data_path='scale', frame=1)
    grain.scale = (1,1,1)
    grain.keyframe_insert(data_path='scale', frame=235)

# Subtle heat shimmer rings expanding from reaction point.
ringmat = principled('Heat wave copper', (0.45,0.12,0.025), 0.2, 0.3, (0.6,0.08,0.01), 1.8)
for i in range(4):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.45+i*0.18, minor_radius=0.012, major_segments=64, minor_segments=8, location=(-0.4,0.05,0.42+i*0.03))
    ring = bpy.context.object
    ring.name = 'Expanding heat ripple %d' % i
    ring.data.materials.append(ringmat)
    ring.scale = (0.001,)*3
    ring.keyframe_insert(data_path='scale', frame=1)
    ring.scale = (1.8,1.8,0.7)
    ring.keyframe_insert(data_path='scale', frame=155+i*8)
    ring.scale = (2.3,2.3,0.7)
    ring.keyframe_insert(data_path='scale', frame=205+i*8)

# Camera: dramatic three-quarter macro view with a slow push-in.
bpy.ops.object.camera_add(location=(6.8,-11.5,6.1))
camera = bpy.context.object
camera.name = 'Cinematic macro camera'
camera.data.lens = 52
scene.camera = camera
def aim(obj, point):
    obj.rotation_euler = (Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()
aim(camera, (-0.5,0,0.8))
camera.keyframe_insert(data_path='location', frame=1)
camera.keyframe_insert(data_path='rotation_euler', frame=1)
camera.location = (4.5,-9.2,4.3)
aim(camera, (-0.35,0,0.9))
camera.keyframe_insert(data_path='location', frame=288)
camera.keyframe_insert(data_path='rotation_euler', frame=288)

# Lighting: large softboxes, crisp rim, plus animated combustion light.
def area(name, loc, power, color, size, target):
    bpy.ops.object.light_add(type='AREA', location=loc)
    light = bpy.context.object
    light.name = name
    light.data.energy = power
    light.data.color = color
    light.data.shape = 'DISK'
    light.data.size = size
    aim(light, target)
    return light
area('Cool overhead softbox', (-3,-4,8), 1800, (0.55,0.72,1.0), 6, (0,0,0))
area('Silver edge strip', (3,2,5), 2400, (0.65,0.82,1.0), 3, (0,0,0))
area('Warm laboratory bounce', (-5,1,3), 900, (1.0,0.35,0.12), 4, (0,0,0))
bpy.ops.object.light_add(type='POINT', location=(-0.4,-0.2,1.1))
firelight = bpy.context.object
firelight.name = 'Pulsing combustion illumination'
firelight.data.energy = 0
firelight.data.color = (1.0,0.72,0.38)
firelight.data.shadow_soft_size = 1.1
for f, e in [(1,0),(65,0),(100,1800),(135,3200),(175,1800),(220,0),(288,0)]:
    firelight.data.energy = e
    firelight.data.keyframe_insert(data_path='energy', frame=f)

# Camera-facing educational titles, deliberately restrained.
def label(body, loc, size, material):
    curve = bpy.data.curves.new('Title typography', 'FONT')
    curve.body = body
    curve.size = size
    curve.extrude = 0.001
    obj = bpy.data.objects.new(body, curve)
    scene.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = camera.rotation_euler
    obj.data.materials.append(material)
    return obj
label('MAGNESIUM  /  COMBUSTION IN OXYGEN', (-4.8,-1.4,4.0), 0.28, textmat)
label('2Mg  +  O2    ->    2MgO', (-4.8,-1.4,3.55), 0.24, dimtext)
label('A bright white flame forms magnesium oxide.', (-4.8,-1.4,3.18), 0.15, textmat)

# Subtle cinematic bloom.
scene.use_nodes = True
nodes = scene.node_tree.nodes
nodes.clear()
rl = nodes.new('CompositorNodeRLayers')
glare = nodes.new('CompositorNodeGlare')
glare.glare_type = 'FOG_GLOW'
glare.threshold = 2.0
glare.quality = 'HIGH'
comp = nodes.new('CompositorNodeComposite')
scene.node_tree.links.new(rl.outputs['Image'], glare.inputs['Image'])
scene.node_tree.links.new(glare.outputs['Image'], comp.inputs['Image'])

# Render settings and native editable scene.
for obj in scene.objects:
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for key in fc.keyframe_points:
                key.interpolation = 'BEZIER'
scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in engines else 'BLENDER_EEVEE'
scene.eevee.taa_render_samples = 64 if hasattr(scene, 'eevee') else 64
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 288
scene.render.filepath = '//frames/'
scene.render.image_settings.file_format = 'PNG'
scene.camera.data.dof.use_dof = True
scene.camera.data.dof.focus_object = ribbon
scene.camera.data.dof.aperture_fstop = 5.6
out_dir = os.environ.get('CLASS10_OUTPUT_DIR', os.path.abspath('output'))
os.makedirs(out_dir, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, 'class10_chemistry_pilot.blend'))
print('Saved cinematic magnesium combustion scene.')
