import bpy
import math
from mathutils import Vector

# Class 10 Science — Chapter 1 pilot
# Balanced reaction: 2Mg + O2 -> 2MgO
# The two MgO pairs are formula-unit teaching visuals; MgO is an ionic lattice.

# Reset scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.cameras, bpy.data.lights):
    pass

scene = bpy.context.scene
available_engines = scene.render.bl_rna.properties['engine'].enum_items.keys()\nscene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in available_engines else 'BLENDER_EEVEE'
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 240
scene.render.image_settings.file_format = 'PNG'
scene.render.film_transparent = False
scene.view_settings.view_transform = 'AgX'

# World / background
world = bpy.data.worlds.new('Deep navy studio') if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.008, 0.018, 0.04, 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.35

def principled(name, color, metallic=0.0, roughness=0.3, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Metallic'].default_value = metallic
    bsdf.inputs['Roughness'].default_value = roughness
    if emission:
        if 'Emission Color' in bsdf.inputs:
            bsdf.inputs['Emission Color'].default_value = (*emission, 1)
            bsdf.inputs['Emission Strength'].default_value = emission_strength
    return mat

mg_mat = principled('Magnesium — cool metallic silver', (0.35, 0.72, 0.86), 0.72, 0.22, (0.04, 0.2, 0.28), 0.35)
o_mat = principled('Oxygen — vivid red', (0.9, 0.055, 0.07), 0.25, 0.24, (0.32, 0.005, 0.008), 0.22)
bond_mat = principled('Bond — soft cyan', (0.12, 0.55, 0.72), 0.45, 0.28, (0.02, 0.18, 0.3), 0.5)
floor_mat = principled('Backdrop floor', (0.012, 0.028, 0.055), 0.25, 0.42)
white_mat = principled('Typography white', (0.82, 0.92, 1.0), 0.0, 0.45, (0.5, 0.7, 1.0), 0.5)
muted_mat = principled('Typography muted', (0.3, 0.55, 0.7), 0.0, 0.5, (0.08, 0.2, 0.3), 0.35)

# Floor
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.15))
floor = bpy.context.object
floor.name = 'Studio floor'
floor.data.materials.append(floor_mat)

def add_text(name, body, location, size, material, align='CENTER'):
    curve = bpy.data.curves.new(name, 'FONT')
    curve.body = body
    curve.size = size
    curve.align_x = align
    curve.extrude = 0.001
    obj = bpy.data.objects.new(name, curve)
    scene.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (math.radians(90), 0, 0)
    obj.data.materials.append(material)
    return obj

add_text('Main title', 'CHEMICAL REACTIONS', (0, -2.1, 5.2), 0.62, white_mat)
add_text('Chapter label', 'CLASS 10 SCIENCE  /  CHAPTER 01', (0, -2.1, 4.65), 0.22, muted_mat)
add_text('Equation', '2Mg  +  O₂      →      2MgO', (0, -2.1, -0.15), 0.52, white_mat)
add_text('Conservation note', 'SAME ATOMS  •  NEW ARRANGEMENT  •  MASS IS CONSERVED', (0, -2.1, -0.72), 0.19, muted_mat)

# Atom objects and labels
def make_atom(symbol, material, radius, start, finish, name):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=radius, location=start)
    atom = bpy.context.object
    atom.name = name
    atom.data.materials.append(material)
    for p in atom.data.polygons:
        p.use_smooth = True
    bevel = atom.modifiers.new('Micro surface polish', 'BEVEL')
    bevel.width = 0.015
    bevel.segments = 2
    label = add_text(name + ' label', symbol, (0, 0, 0), 0.25, white_mat)
    label.parent = atom
    label.location = (0, -radius - 0.055, -0.08)
    label.rotation_euler = (math.radians(90), 0, 0)
    # Gentle cinematic scale pulse
    atom.location = start
    atom.keyframe_insert(data_path='location', frame=1)
    atom.keyframe_insert(data_path='location', frame=65)
    atom.location = finish
    atom.keyframe_insert(data_path='location', frame=155)
    atom.keyframe_insert(data_path='location', frame=240)
    atom.scale = (1, 1, 1)
    atom.keyframe_insert(data_path='scale', frame=1)
    atom.scale = (1.045, 1.045, 1.045)
    atom.keyframe_insert(data_path='scale', frame=120)
    atom.scale = (1, 1, 1)
    atom.keyframe_insert(data_path='scale', frame=180)
    return atom

def make_bond(name, a, b, material, radius=0.075):
    mid = (a + b) / 2
    direction = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=direction.length, location=mid)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(material)
    obj.rotation_mode = 'QUATERNION'
    obj.rotation_quaternion = direction.to_track_quat('Z', 'Y')
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj

# Reactants on the left: two Mg atoms and one O2 pair.
mg1_start = Vector((-4.5, 0, 1.55))
mg2_start = Vector((-4.5, 0, 0.05))
o1_start = Vector((-1.55, 0, 1.0))
o2_start = Vector((-0.45, 0, 1.0))

# Products on the right: two MgO formula-unit pairs.
mg1_end = Vector((2.0, 0, 1.55))
mg2_end = Vector((2.0, 0, 0.05))
o1_end = Vector((2.95, 0, 1.55))
o2_end = Vector((2.95, 0, 0.05))

mg1 = make_atom('Mg', mg_mat, 0.48, mg1_start, mg1_end, 'Magnesium atom 1')
mg2 = make_atom('Mg', mg_mat, 0.48, mg2_start, mg2_end, 'Magnesium atom 2')
o1 = make_atom('O', o_mat, 0.43, o1_start, o1_end, 'Oxygen atom 1')
o2 = make_atom('O', o_mat, 0.43, o2_start, o2_end, 'Oxygen atom 2')

# O=O bond fades during rearrangement; Mg-O links appear as formula-unit guides.
o_bond = make_bond('Oxygen molecule bond', o1_start, o2_start, bond_mat, 0.085)
o_bond.scale = (1, 1, 1)
o_bond.keyframe_insert(data_path='scale', frame=1)
o_bond.keyframe_insert(data_path='scale', frame=75)
o_bond.scale = (0.001, 0.001, 0.001)
o_bond.keyframe_insert(data_path='scale', frame=115)

b1 = make_bond('MgO formula unit bond 1', mg1_end, o1_end, bond_mat, 0.085)
b2 = make_bond('MgO formula unit bond 2', mg2_end, o2_end, bond_mat, 0.085)
for bond in (b1, b2):
    bond.scale = (0.001, 0.001, 0.001)
    bond.keyframe_insert(data_path='scale', frame=1)
    bond.keyframe_insert(data_path='scale', frame=100)
    bond.scale = (1, 1, 1)
    bond.keyframe_insert(data_path='scale', frame=145)
    bond.keyframe_insert(data_path='scale', frame=240)

# Section labels
add_text('Reactants label', 'REACTANTS', (-3.0, -2.0, 2.65), 0.25, muted_mat)
add_text('Products label', 'PRODUCTS', (2.45, -2.0, 2.65), 0.25, muted_mat)

# Camera
bpy.ops.object.camera_add(location=(0, -18, 6.3))
camera = bpy.context.object
camera.name = 'Hero camera'
target = Vector((0, 0, 1.7))
camera.rotation_euler = (target - camera.location).to_track_quat('-Z', 'Y').to_euler()
camera.data.lens = 48
scene.camera = camera

# Lighting
def area_light(name, location, energy, color, size, target=(0, 0, 1)):
    bpy.ops.object.light_add(type='AREA', location=location)
    light = bpy.context.object
    light.name = name
    light.data.energy = energy
    light.data.color = color
    light.data.shape = 'DISK'
    light.data.size = size
    light.rotation_euler = (Vector(target) - light.location).to_track_quat('-Z', 'Y').to_euler()

area_light('Large cool key', (-5, -7, 9), 1700, (0.55, 0.78, 1.0), 7)
area_light('Warm rim', (5, 2, 6), 2100, (1.0, 0.28, 0.16), 5)
area_light('Front softbox', (0, -8, 2), 850, (0.45, 0.8, 1.0), 6)

# Subtle compositor glow for emissive highlights
scene.use_nodes = True
nodes = scene.node_tree.nodes
nodes.clear()
rl = nodes.new('CompositorNodeRLayers')
glare = nodes.new('CompositorNodeGlare')
glare.glare_type = 'FOG_GLOW'
glare.threshold = 1.5
glare.quality = 'MEDIUM'
comp = nodes.new('CompositorNodeComposite')
scene.node_tree.links.new(rl.outputs['Image'], glare.inputs['Image'])
scene.node_tree.links.new(glare.outputs['Image'], comp.inputs['Image'])

# Smooth animation interpolation
for obj in scene.objects:
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for key in fc.keyframe_points:
                key.interpolation = 'BEZIER'

# Render settings: preview-quality 1080p pilot, 10 seconds.
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 240
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = '//frames/frame_'
scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items.keys() else 'BLENDER_EEVEE'
scene.render.resolution_percentage = 100
scene.render.image_settings.color_mode = 'RGBA'
scene.render.film_transparent = False

# Save native scene if output path supplied by CLI environment.
import os
out_dir = os.environ.get('CLASS10_OUTPUT_DIR', os.path.abspath('output'))
os.makedirs(out_dir, exist_ok=True)
scene.render.filepath = os.path.join(out_dir, 'class10_chemistry_pilot_')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, 'class10_chemistry_pilot.blend'))
