import bpy, math, os, sys, random
from mathutils import Vector

# One independently renderable 1.5-second cinematic title shot.
args = sys.argv[sys.argv.index("--")+1:]
part = int(args[0])
outdir = args[1]
random.seed(700+part)
WORDS = [
("WHAT IF","PHYSICS HIT DIFFERENT"),("THE UNIVERSE","RUNS ON RULES"),
("EVERY MOVE","HAS A REASON"),("EVERY FORCE","LEAVES A MARK"),
("READY?","SEE IT IN MOTION"),("POSITION","IGNITES MOTION"),
("VELOCITY","PICKS UP SPEED"),("ACCELERATION","CHANGES EVERYTHING"),
("FORCE","DRIVES THE ACTION"),("F = ma","THE LAW OF MOTION"),
("SEE THE GRAPH","COME ALIVE"),("TRACK THE SLOPE","FEEL THE CHANGE"),
("FOLLOW THE CURVE","UNLOCK THE PATTERN"),("BUILD THE IDEA","PIECE BY PIECE"),
("THEN TAKE ON","JEE LEVEL PROBLEMS"),("BIG IDEAS","CINEMATICALLY EXPLAINED"),
("NO MORE ROTE","UNDERSTAND THE WHY"),("JEE MAIN","JEE ADVANCED"),
("CURIOMOTION","EXPLAINS"),("THINK BIG.","LEARN DIFFERENT.")
]
top, sub = WORDS[part-1]
scene=bpy.context.scene
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.meshes, bpy.data.cameras, bpy.data.lights):
    pass
scene.render.engine='BLENDER_EEVEE_NEXT'
scene.eevee.taa_render_samples=16
scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=100
scene.render.fps=30
scene.frame_start=1; scene.frame_end=45
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGB'
scene.view_settings.view_transform='AgX'
scene.world.color=(0.002,0.003,0.009)

def mat(name, color, metallic=0, rough=.3, emission=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*color,1)
    p.inputs['Metallic'].default_value=metallic; p.inputs['Roughness'].default_value=rough
    if emission:
        p.inputs['Emission Color'].default_value=(*color,1); p.inputs['Emission Strength'].default_value=emission
    return m
gold=mat('Brushed molten gold',(0.95,.48,.075),.82,.22,.12)
silver=mat('Cold titanium',(0.62,.78,.95),.88,.19,.08)
cyan=mat('Electric cyan',(0.015,.65,.95),.35,.22,2.2)
ember=mat('Hot amber',(1,.12,.012),.1,.25,3.0)
dark=mat('Obsidian',(0.003,.006,.018),.4,.28)
# World and atmospheric backdrop
world=scene.world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.0015,.003,.012,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.22
# Camera
bpy.ops.object.camera_add(location=(0,-17,0.15))
cam=bpy.context.object; cam.name='Cinematic camera'; cam.data.lens=52
cam.rotation_euler=(math.radians(90),0,0); scene.camera=cam
cam.location.x=0; cam.keyframe_insert(data_path='location',frame=1)
cam.location.x=.10; cam.keyframe_insert(data_path='location',frame=45)
# Lights
def area(name, loc, power, color, size):
    bpy.ops.object.light_add(type='AREA', location=loc)
    o=bpy.context.object; o.name=name; o.data.energy=power; o.data.color=color; o.data.shape='DISK'; o.data.size=size
    o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
area('Gold key',(-5,-7,5),1700,(1,.55,.19),7)
area('Blue rim',(5,-3,3),2100,(.08,.35,1),5)
area('Top strip',(0,1,6),2300,(.35,.75,1),4)
area('Red edge',(-5,1,-2),1100,(1,.045,.018),3)
# Deep background star field
star_mat=mat('Distant stars',(.12,.32,.65),0,.5,1.5)
for i in range(150):
    x=random.uniform(-16,16); z=random.uniform(-9,9); y=random.uniform(3,12)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.012,.035),location=(x,y,z))
    o=bpy.context.object; o.name='Star'; o.data.materials.append(star_mat)
# Main extruded title, oriented toward camera
curve=bpy.data.curves.new('Extruded trailer lettering','FONT')
curve.body=top; curve.align_x='CENTER'; curve.align_y='CENTER'
curve.size=1.12 if len(top)<14 else .78
curve.extrude=.12; curve.bevel_depth=.025; curve.bevel_resolution=3
title=bpy.data.objects.new('3D hero title',curve); scene.collection.objects.link(title)
title.location=(0,0,0); title.rotation_euler=(math.radians(90),0,0); title.data.materials.append(gold if part%3 else silver)
# Smaller line
c2=bpy.data.curves.new('Subtitle lettering','FONT'); c2.body=sub; c2.align_x='CENTER'; c2.align_y='CENTER'
c2.size=.47 if len(sub)<22 else .34; c2.extrude=.055; c2.bevel_depth=.012; c2.bevel_resolution=2
subtitle=bpy.data.objects.new('Subtitle',c2); scene.collection.objects.link(subtitle)
subtitle.location=(0,-.02,-1.25); subtitle.rotation_euler=(math.radians(90),0,0); subtitle.data.materials.append(cyan)
# Hero title fires toward camera: perspective scale + slight rotation settle
title.location=(0,5,0); title.scale=(.34,.34,.34); title.rotation_euler[1]=math.radians(-9)
title.keyframe_insert(data_path='location',frame=1); title.keyframe_insert(data_path='scale',frame=1); title.keyframe_insert(data_path='rotation_euler',frame=1)
title.location=(0,0,0); title.scale=(1,1,1); title.rotation_euler[1]=0
title.keyframe_insert(data_path='location',frame=16); title.keyframe_insert(data_path='scale',frame=16); title.keyframe_insert(data_path='rotation_euler',frame=16)
title.location=(0,-.18,0); title.scale=(1.045,1.045,1.045)
title.keyframe_insert(data_path='location',frame=19); title.keyframe_insert(data_path='scale',frame=19)
title.location=(0,0,0); title.scale=(1,1,1)
title.keyframe_insert(data_path='location',frame=25); title.keyframe_insert(data_path='scale',frame=25)
subtitle.location.x=-8; subtitle.keyframe_insert(data_path='location',frame=14)
subtitle.location.x=0; subtitle.keyframe_insert(data_path='location',frame=23)
# Metallic impact ring: torus around the title, quickly expands and fades
bpy.ops.mesh.primitive_torus_add(major_radius=1.1,minor_radius=.025,major_segments=64,minor_segments=8,location=(0,-.3,0))
ring=bpy.context.object; ring.name='Expanding shock ring'; ring.data.materials.append(cyan)
ring.rotation_euler=(math.radians(90),0,0); ring.scale=(.15,.15,.15); ring.keyframe_insert(data_path='scale',frame=14)
ring.scale=(3.8,3.8,3.8); ring.keyframe_insert(data_path='scale',frame=30)
# Radial hot sparks with individual animated trajectories
for i in range(85):
    a=random.random()*math.tau; elev=random.uniform(-1.15,1.15)
    direction=Vector((math.cos(a)*math.cos(elev),random.uniform(-.2,.3),math.sin(a)*math.cos(elev)))
    start=Vector((0,-.35,0))+direction*.45
    end=Vector((0,-.35,0))+direction*random.uniform(2.4,5.8)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.018,.045),location=start)
    p=bpy.context.object; p.name='Impact spark'; p.data.materials.append(ember if i%3 else gold)
    p.location=start; p.keyframe_insert(data_path='location',frame=14)
    p.location=end; p.keyframe_insert(data_path='location',frame=random.randint(23,35))
# Thin flying debris shards
for i in range(18):
    a=random.random()*math.tau
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-.1,0))
    o=bpy.context.object; o.name='Flying debris shard'
    o.dimensions=(random.uniform(.025,.07),.035,random.uniform(.18,.55))
    o.data.materials.append(gold if i%2 else silver)
    o.location=(math.cos(a)*.5,-.1,math.sin(a)*.5); o.rotation_euler=(a,0,a)
    o.keyframe_insert(data_path='location',frame=14); o.keyframe_insert(data_path='rotation_euler',frame=14)
    o.location=(math.cos(a)*random.uniform(3,5),-.2,math.sin(a)*random.uniform(2,4))
    o.rotation_euler.rotate_axis('Z',random.uniform(-4,4))
    o.keyframe_insert(data_path='location',frame=32); o.keyframe_insert(data_path='rotation_euler',frame=32)
# Soft vignette via large dark plane behind the lettering
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,8,0), rotation=(math.radians(90),0,0))
back=bpy.context.object; back.name='Infinite dark backdrop'; back.data.materials.append(dark)
# Smooth interpolation and output
for obj in scene.objects:
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='BEZIER'
scene.render.filepath=os.path.join(outdir,'frame_')
os.makedirs(outdir,exist_ok=True)
scene.render.image_settings.file_format='PNG'
# Render on CPU-friendly Eevee; each matrix job owns one 45-frame shot.
bpy.ops.render.render(animation=True)
