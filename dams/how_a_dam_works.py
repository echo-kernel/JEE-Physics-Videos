import bpy, math, os
from mathutils import Vector
# CurioMotion Explains | How a Hydroelectric Dam Works
# Deterministic, self-contained Blender scene. No external assets required.
OUT=os.environ.get("DAM_OUTPUT_DIR","output")
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
for d in bpy.data.materials: bpy.data.materials.remove(d)
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE_NEXT'
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.fps=24; scene.frame_start=1; scene.frame_end=1440
scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGB'
scene.render.filepath=os.path.join(OUT,"frame_")
scene.world.color=(0.025,0.04,0.07)
scene.view_settings.view_transform='AgX'
scene.render.image_settings.color_mode='RGB'
def mat(name,color,metal=0,rough=.5,emission=0):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 p=m.node_tree.nodes.get("Principled BSDF"); p.inputs["Base Color"].default_value=(*color,1); p.inputs["Metallic"].default_value=metal; p.inputs["Roughness"].default_value=rough
 if emission: p.inputs["Emission Color"].default_value=(*color,1); p.inputs["Emission Strength"].default_value=emission
 return m
concrete=mat("Weathered pale concrete",(0.48,.52,.53),.12,.82)
rock=mat("Mountain slate",(0.12,.19,.22),.05,.92)
water=mat("Deep reservoir blue",(.012,.19,.32),.18,.23)
water2=mat("Turbine water cyan",(.02,.48,.68),.25,.2,0.35)
steel=mat("Machined steel",(.25,.32,.38),.82,.27)
gold=mat("Generator copper",(.72,.31,.08),.65,.3)
green=mat("Power energy",(.22,.88,.63),.1,.3,1.2)
white=mat("Technical white",(.88,.94,.96),0,.4,1.0)
dark=mat("Dark equipment",(.025,.045,.06),.6,.4)
def cube(name,loc,scale,ma,bevel=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(ma)
 if bevel:
  mod=o.modifiers.new("Edge highlights","BEVEL"); mod.width=bevel; mod.segments=3
  o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
 return o
def cyl(name,loc,r,depth,ma,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=depth,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.data.materials.append(ma); o.modifiers.new("Machined edges","BEVEL").width=.06; o.modifiers.new("Normals","WEIGHTED_NORMAL"); return o
def uv(name,loc,scale,ma):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=loc); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(ma); bpy.ops.object.shade_smooth(); return o
def text_obj(body,loc,size,ma,rot=(math.pi/2,0,0)):
 c=bpy.data.curves.new("Label","FONT"); c.body=body; c.size=size; c.extrude=.001
 o=bpy.data.objects.new(body,c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.data.materials.append(ma); return o
# Terrain base and mountain masses
cube("Valley foundation",(0,0,-1),(28,18,1),rock)
for i,(x,y,sx,sy,sz) in enumerate([(-10,1,5,7,5),(-7,6,5,5,6),(8,5,6,7,6),(12,-1,4,8,5),(-12,-5,4,5,4),(7,-7,5,4,4)]):
 uv("Rock mountain %02d"%i,(x,y,sz*.25),(sx,sy,sz),rock)
# Dam curved-like main wall, wedge cross section
verts=[(-5,-2,0),(5,-2,0),(5,-1.15,6),(-5,-1.15,6),(-5,-.15,0),(5,-.15,0),(5,-.65,6),(-5,-.65,6)]
faces=[(0,1,2,3),(4,7,6,5),(0,4,5,1),(3,2,6,7),(0,3,7,4),(1,5,6,2)]
me=bpy.data.meshes.new("Dam monolith mesh"); me.from_pydata(verts,[],faces); me.materials.append(concrete); dam=bpy.data.objects.new("Massive concrete dam",me); bpy.context.collection.objects.link(dam)
# Reservoir surface behind dam
cube("Reservoir surface", (0,2,3.15),(25,10,.18),water)
# downstream river
cube("Downstream river",(0,-7,.12),(25,7,.12),water2)
# Intake tower, trash rack and gate
cube("Intake tower",(-2.8,0,3.1),(.8,.8,5.3),steel,.08)
for z in [1.4,1.8,2.2,2.6,3.0,3.4,3.8,4.2]:
 cube("Intake screen bar",(-2.35,-.47,z),(.08,.08,.32),gold,.015)
cube("Control gate",(-2.8,-.65,1.1),(1.0,.16,.5),gold,.04)
# Penstock: horizontal pipe to powerhouse, cylinders along x axis
cyl("Penstock main",(-.2,-3.3,1.25),.48,5.8,steel,(0,math.pi/2,0))
# powerhouse
cube("Powerhouse building",(3.4,-5.0,1.0),(5.0,3.0,2.0),concrete,.15)
cube("Powerhouse open cutaway",(3.4,-3.43,1.2),(4.1,.08,1.4),dark)
# Turbine runner and shaft
cyl("Turbine casing",(1.35,-3.55,1.25),.78,.55,steel,(math.pi/2,0,0))
cyl("Turbine hub",(1.35,-3.9,1.25),.25,.28,gold,(math.pi/2,0,0))
for a in range(8):
 ang=a*math.tau/8
 blade=cube("Turbine runner blade",(1.35+math.cos(ang)*.43,-4.08,1.25+math.sin(ang)*.43),(.55,.09,.13),gold,.04)
 blade.rotation_euler[1]=-ang
cyl("Drive shaft",(2.35,-4.15,1.25),.16,1.9,steel,(0,math.pi/2,0))
# Generator body, rotor, stator
cube("Generator stator",(3.5,-4.15,1.25),(1.5,1.15,1.3),dark,.12)
cyl("Generator rotor",(3.5,-4.15,1.25),.38,1.35,gold,(0,math.pi/2,0))
for i in range(12):
 a=i*math.tau/12
 uv("Stator coil",(3.5,-4.15+math.cos(a)*.53,1.25+math.sin(a)*.53),(.11,.13,.13),gold)
# Transformer and grid
cube("Transformer tank",(5.9,-5.0,1.0),(1.4,1.2,1.5),steel,.1)
for i in range(5):
 cube("Transformer cooling fin",(5.15+i*.3,-5.0,1.0),(.08,1.35,1.35),gold,.025)
# pylons
for x in [8.1,11.5]:
 cube("Transmission pylon mast",(x,-5,3.3),(.16,.16,5.6),steel)
 for z,w in [(4.8,2.4),(3.8,1.8),(2.8,1.3)]:
  cube("Pylon crossarm",(x,-5,z),(w,.13,.13),steel)
# Spillway chute on one side with lip
cube("Spillway channel",(4.7,-1.8,2.9),(1.0,3.6,.18),concrete,.05)
# flowing water ribbons represented by animated turquoise segments
for i in range(9):
 o=cube("Spillway water sheet",(4.7,-.3-i*.38,2.78-i*.12),(.82,.42,.055),water2,.04)
 o.keyframe_insert(data_path="location",frame=1)
 o.location.y-=.8; o.keyframe_insert(data_path="location",frame=1440)
# River water flow markers
for i in range(12):
 o=uv("Flow particle",(i*1.55-8.5,-7,.28),(.16,.12,.07),white)
 o.keyframe_insert(data_path="location",frame=1); o.location.x+=1.6; o.keyframe_insert(data_path="location",frame=1440)
# Lights
def area(name,loc,power,size,target):
 bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object; l.name=name; l.data.energy=power; l.data.shape='DISK'; l.data.size=size; l.rotation_euler=(Vector(target)-l.location).to_track_quat('-Z','Y').to_euler()
area("Large soft key",(-8,-10,16),2400,12,(0,0,0))
area("Cool reservoir rim",(1,8,12),1900,10,(0,0,1))
area("Powerhouse fill",(8,-8,8),1100,7,(2,-4,1))
# Camera with documentary overview angle
bpy.ops.object.camera_add(location=(18,-25,17)); cam=bpy.context.object; cam.name="Documentary camera"; cam.data.lens=45; cam.rotation_euler=(Vector((0,-1,1.2))-cam.location).to_track_quat('-Z','Y').to_euler(); scene.camera=cam
# Cinematic camera move across 60 seconds
cam.location=(18,-25,17); cam.keyframe_insert(data_path="location",frame=1)
cam.location=(12,-20,12); cam.keyframe_insert(data_path="location",frame=360)
cam.location=(7,-15,9); cam.keyframe_insert(data_path="location",frame=720)
cam.location=(16,-19,13); cam.keyframe_insert(data_path="location",frame=1080)
cam.location=(18,-25,17); cam.keyframe_insert(data_path="location",frame=1440)
for fc in cam.animation_data.action.fcurves:
 for k in fc.keyframe_points: k.interpolation='BEZIER'
# Camera-facing titles anchored in camera space
def overlay(body,frame,size=0.48,sub=False):
 c=bpy.data.curves.new("Title","FONT"); c.body=body; c.size=size; c.extrude=0
 o=bpy.data.objects.new("Overlay "+body,c); bpy.context.collection.objects.link(o); o.parent=cam
 o.location=(-8.3, (3.5 if not sub else 2.85), -22)
 o.data.materials.append(white)
 o.keyframe_insert(data_path="hide_render",frame=1)
 o.hide_render=True; o.keyframe_insert(data_path="hide_render",frame=frame-1)
 o.hide_render=False; o.keyframe_insert(data_path="hide_render",frame=frame)
 o.keyframe_insert(data_path="hide_render",frame=1440)
def title(body,start,end,sub=""):
 overlay(body,start,.52,False)
 if sub: overlay(sub,start,.27,True)
 # hide title after segment
 for ob in list(bpy.data.objects):
  if ob.name=="Overlay "+body or (sub and ob.name=="Overlay "+sub):
   ob.hide_render=False; ob.keyframe_insert(data_path="hide_render",frame=start)
   ob.hide_render=True; ob.keyframe_insert(data_path="hide_render",frame=end)
title("HOW A HYDROELECTRIC DAM WORKS",1,240,"From stored water to electricity")
title("01  STORE WATER",241,480,"A reservoir stores water at an elevated level")
title("02  CONTROLLED INTAKE",481,720,"Screens and gates regulate the flow")
title("03  TURBINE + GENERATOR",721,960,"Moving water spins a runner and generator")
title("04  ELECTRICITY TO THE GRID",961,1200,"A transformer raises voltage for transmission")
title("05  SPILLWAY SAFETY",1201,1440,"Excess water bypasses the turbine safely")
# Output
scene.render.image_settings.file_format='PNG'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"dam_explainer.blend"))
