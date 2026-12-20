import bpy, math, random, os
from mathutils import Vector
from math import sin, cos, pi
from pathlib import Path

# Standalone 30-second hydroelectric dam pilot. Blender background mode.
random.seed(23)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE_NEXT'
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=100
scene.render.fps=24
scene.frame_start=1
scene.frame_end=720
scene.render.image_settings.file_format='FFMPEG'
scene.render.ffmpeg.format='MPEG4'
scene.render.ffmpeg.codec='H264'
scene.render.ffmpeg.constant_rate_factor='MEDIUM'
scene.render.filepath='/tmp/hydroelectric-dam-pilot.mp4'
scene.render.image_settings.color_mode='RGB'
scene.render.film_transparent=False
scene.view_settings.view_transform='AgX'
scene.render.engine='BLENDER_EEVEE_NEXT'
scene.world.color=(0.055,0.075,0.11)
scene.render.image_settings.color_mode='RGB'

def mat(name,color,rough=.7,metal=0):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
 return m
rock=mat('Weathered mountain rock',(0.19,.22,.20))
grass=mat('Alpine vegetation',(0.075,.16,.095))
concrete=mat('Mass concrete',(0.42,.43,.41),.86)
dark=mat('Intake steel',(0.075,.10,.12),.32,.7)
steel=mat('Turbine steel',(0.35,.42,.48),.25,.8)
water=mat('Reservoir water',(.018,.19,.29),.2,.25)
waterout=mat('Tailrace water',(.025,.22,.32),.22,.2)
glow=mat('Electrical energy',(1,.58,.08),.25,.2)
glass=mat('Powerhouse glazing',(.035,.11,.16),.18,.3)

def cube(name,loc,scale,ma,bevel=0):
 bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(ma)
 if bevel:
  mod=o.modifiers.new('Soft machined edges','BEVEL'); mod.width=bevel; mod.segments=3
 o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
 return o
def cyl(name,a,b,r,ma,verts=48):
 mid=(Vector(a)+Vector(b))/2; d=Vector(b)-Vector(a)
 bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d.length, location=mid)
 o=bpy.context.object; o.name=name; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(ma); o.modifiers.new('Edge normals','WEIGHTED_NORMAL'); return o
def look(o,p): o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()

# Valley floor and two sculpted mountain shoulders.
def terrain(name,x0,x1,y0,y1,nx,ny,base,ma,peak):
 verts=[]; faces=[]
 for j in range(ny+1):
  y=y0+(y1-y0)*j/ny
  for i in range(nx+1):
   x=x0+(x1-x0)*i/nx
   ridge=max(0,1-abs(x)/peak[0])
   z=base + ridge*peak[1]*(.45+.55*sin((y+13)*.12)**2) + random.uniform(-.28,.28)
   if abs(x)<7: z*=.48
   verts.append((x,y,z))
 for j in range(ny):
  for i in range(nx):
   a=j*(nx+1)+i; faces.append((a,a+1,a+nx+2,a+nx+1))
 me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.materials.append(ma); ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob)
 for p in me.polygons:p.use_smooth=True
 return ob
terrain('Left mountain shoulder',-48,-7,-42,42,32,48,0,rock,(28,29))
terrain('Right mountain shoulder',7,48,-42,42,32,48,0,grass,(28,29))
cube('Valley bed',(0,0,-1),(18,90,2),grass)

# Curved gravity/arch dam wall, segmented with thick extruded profile.
verts=[]; faces=[]; N=48
for yoff in (-1.4,1.4):
 for z in (0,22):
  for i in range(N+1):
   x=-19+38*i/N
   y=1.5+0.014*x*x+yoff
   verts.append((x,y,z))
idx=lambda side,level,i: side*2*(N+1)+level*(N+1)+i
for i in range(N):
 faces += [(idx(0,0,i),idx(0,0,i+1),idx(0,1,i+1),idx(0,1,i)),
           (idx(1,0,i+1),idx(1,0,i),idx(1,1,i),idx(1,1,i+1)),
           (idx(0,1,i),idx(0,1,i+1),idx(1,1,i+1),idx(1,1,i))]
me=bpy.data.meshes.new('Dam monolithic concrete mesh'); me.from_pydata(verts,[],faces); me.materials.append(concrete)
dam=bpy.data.objects.new('Hydroelectric dam wall',me); bpy.context.collection.objects.link(dam)
bev=dam.modifiers.new('Concrete edge chamfers','BEVEL'); bev.width=.22; bev.segments=3
dam.modifiers.new('Dam weighted normals','WEIGHTED_NORMAL')

# Reservoir and downstream river surfaces.
cube('Deep reservoir',(0,-17,12),(31,30,.35),water)
cube('Downstream river',(0,22,1.1),(17,34,.25),waterout)
# Spillway crest, gates, piers and visible overflow chute (distinct from turbine route).
for x in (-12,-6,0,6,12):
 cube('Spillway gate pier',(x,-.15,18),(1.1,3,7),concrete,.15)
 cube('Spillway steel gate',(x,-.55,15.8),(4.7,.32,3.6),dark,.12)
# Intake tower and trash rack.
cube('Intake tower',(7,-7,14),(4,4,14),concrete,.3)
for z in (9,11,13,15):
 cube('Intake opening',(4.85,-7,z),(0.12,1.9,.8),dark,.03)
for i in range(11):
 cube('Trash rack bar',(4.72,-7.9+i*.18,12),(0.16,.055,5.6),steel,.02)
# Large visible penstock runs from intake to turbine hall.
cyl('Penstock outer steel',(5,-8,10),(5,9,4.2),1.35,dark,64)
cyl('Penstock water conduit',(5,-8,10),(5,9,4.2),.91,waterout,48)
# Powerhouse cutaway, turbine-generator equipment.
cube('Powerhouse foundation',(5,14,2),(17,13,1.2),concrete,.25)
cube('Powerhouse rear wall',(5,19,6),(17,.7,8),concrete,.15)
cube('Powerhouse side wall left',(-3,14,6),(.7,10,8),concrete,.15)
cube('Powerhouse side wall right',(13,14,6),(.7,10,8),concrete,.15)
for x in (0,5,10):
 cyl('Turbine casing',(x,10,4),(x,14,4),1.35,steel)
 cyl('Turbine shaft',(x,13,4),(x,16,4),.28,steel,32)
 bpy.ops.mesh.primitive_torus_add(major_radius=1.0,minor_radius=.18,major_segments=48,minor_segments=12,location=(x,14.5,4),rotation=(pi/2,0,0))
 bpy.context.object.name='Turbine runner'; bpy.context.object.data.materials.append(glow)
 cube('Generator housing',(x,16.8,5.3),(2.7,2.5,2.4),steel,.25)
 cyl('Generator rotor',(x,16.8,5.3),(x,18.4,5.3),.55,glow)
# Transformers and power transmission pylons.
for x in (1,5,9):
 cube('Step-up transformer',(x,22,3),(2.3,2,3.2),steel,.18)
 for z in (2.4,3.1,3.8):
  cyl('Transformer cooling fin',(x-1.1,22,z),(x+1.1,22,z),.055,dark,16)
for x in (-13,17):
 cube('Transmission pylon base',(x,27,2),(2,2,4),dark)
 for z in (6,10,14):
  cyl('Transmission tower mast',(x,27,z),(x,27,z+2),.12,steel,16)
  cyl('Transmission crossarm',(x-4,27,z),(x+4,27,z),.10,steel,16)
for z in (13,17):
 cyl('High voltage conductor',(-13,27,z),(17,27,z),.045,glow,12)

# Terrain details: rock outcrops and tree clusters along slopes.
for _ in range(180):
 x=random.choice([-1,1])*random.uniform(10,37); y=random.uniform(-35,36)
 z=random.uniform(2,10)
 bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=random.uniform(.35,.9), radius2=0, depth=random.uniform(1.5,4), location=(x,y,z))
 o=bpy.context.object; o.name='Mountain pine'; o.data.materials.append(grass)
# Label plaques in scene, kept restrained and readable.
def label(body,loc,size=1.0):
 cu=bpy.data.curves.new('Label','FONT'); cu.body=body; cu.size=size; cu.extrude=.008
 ob=bpy.data.objects.new(body,cu); bpy.context.collection.objects.link(ob); ob.location=loc; ob.data.materials.append(glow); ob.rotation_euler=(pi/2,0,0)
label('RESERVOIR',( -12,-2,18),1.1)
label('INTAKE',(8,-10,20),.85)
label('PENSTOCK',(7,4,8),.8)
label('TURBINE  →  GENERATOR',(1,13,9),.85)
label('POWER TO THE GRID',(1,23,8),.8)

# Animated water surface shader.
for ma in (water,waterout):
 p=ma.node_tree.nodes.get('Principled BSDF')
 p.inputs['Roughness'].default_value=.2
 p.inputs['Metallic'].default_value=.22
# Camera path: establishing view, intake approach, powerhouse cutaway, grid reveal.
bpy.ops.object.camera_add(location=(48,-64,37)); cam=bpy.context.object; cam.name='Cinematic dam camera'; cam.data.lens=42; scene.camera=cam
keys=[(1,(48,-64,37),(0,1,8)),(180,(32,-44,26),(0,0,10)),(360,(20,-24,18),(4,5,8)),(540,(23,4,13),(5,15,5)),(720,(31,20,17),(3,17,7))]
for f,pos,target in keys:
 cam.location=pos; look(cam,target); cam.keyframe_insert(data_path='location',frame=f); cam.keyframe_insert(data_path='rotation_euler',frame=f)
# Lighting and atmosphere.
bpy.ops.object.light_add(type='SUN',location=(0,-20,45)); sun=bpy.context.object; sun.data.energy=2.2; sun.rotation_euler=(math.radians(28),math.radians(-25),math.radians(-32))
bpy.ops.object.light_add(type='AREA',location=(0,-35,30)); area=bpy.context.object; area.data.energy=4500; area.data.shape='DISK'; area.data.size=25; look(area,(0,0,8))
bpy.ops.object.light_add(type='AREA',location=(5,20,18)); fill=bpy.context.object; fill.data.energy=2200; fill.data.size=18; look(fill,(5,10,4))
scene.use_nodes=True
# Set cinematic color and render.
scene.render.image_settings.file_format='FFMPEG'
scene.render.ffmpeg.format='MPEG4'; scene.render.ffmpeg.codec='H264'; scene.render.ffmpeg.constant_rate_factor='MEDIUM'
# Render a deterministic frame slice; GitHub Actions runs 20 slices concurrently.
chunk_index = int(os.environ.get('DAM_CHUNK_INDEX', '0'))
frame_start = int(os.environ.get('DAM_FRAME_START', '1'))
frame_end = int(os.environ.get('DAM_FRAME_END', '720'))
scene.frame_start = frame_start
scene.frame_end = frame_end
scene.render.filepath = f'/tmp/dam-part-{chunk_index:02d}.mp4'
scene.frame_set(frame_start)
if chunk_index == 0:
 bpy.ops.wm.save_as_mainfile(filepath='/tmp/hydroelectric-dam-pilot.blend')
bpy.ops.render.render(animation=True)
