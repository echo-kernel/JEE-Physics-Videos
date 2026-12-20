"""CurioMotion Explains: cinematic hydroelectric dam scene.
Blender 3.6+; preview mode renders representative frames. Full rendering is explicit.
Set DAM_NARRATION_AUDIO to a WAV to derive the timeline duration from the actual voiceover.
"""
import bpy, math, os, wave, subprocess
from pathlib import Path
from mathutils import Vector
from math import sin, cos, pi
OUT=Path(os.environ.get("DAM_OUTPUT_DIR","output")); OUT.mkdir(parents=True,exist_ok=True)
FPS=int(os.environ.get("DAM_FPS","30")); DEFAULT=float(os.environ.get("DAM_DEFAULT_DURATION","90"))
AUDIO=os.environ.get("DAM_NARRATION_AUDIO","")
def audio_seconds(p):
    if not p or not Path(p).is_file(): return None
    try:
        with wave.open(p,"rb") as w: return w.getnframes()/w.getframerate()
    except (wave.Error, EOFError):
        pass
    # ffprobe supports MP3/M4A/AAC/OGG and other common formats when installed.
    try:
        result=subprocess.run(
            ["ffprobe","-v","error","-show_entries","format=duration",
             "-of","default=noprint_wrappers=1:nokey=1",str(p)],
            check=True,capture_output=True,text=True,timeout=20)
        seconds=float(result.stdout.strip())
        return seconds if seconds > 0 else None
    except (FileNotFoundError, subprocess.SubprocessError, ValueError):
        print("Audio duration unavailable; install ffmpeg/ffprobe or provide a valid WAV. Using default duration.")
        return None
DURATION=(audio_seconds(AUDIO) if AUDIO else None) or DEFAULT
END=max(2,math.ceil(DURATION*FPS))
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
engine=os.getenv("DAM_RENDER_ENGINE","BLENDER_EEVEE_NEXT").upper()
if engine=="CYCLES_CPU":
 s.render.engine="CYCLES";s.cycles.device="CPU";s.cycles.samples=int(os.getenv("DAM_CYCLES_SAMPLES","16"))
 s.cycles.use_denoising=True;s.cycles.denoiser="OPENIMAGEDENOISE";s.cycles.use_adaptive_sampling=True
elif engine in ("BLENDER_EEVEE_NEXT","BLENDER_EEVEE"):
 try:s.render.engine="BLENDER_EEVEE_NEXT"
 except Exception:s.render.engine="BLENDER_EEVEE"
else: raise ValueError("DAM_RENDER_ENGINE must be BLENDER_EEVEE_NEXT or CYCLES_CPU")
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=int(os.getenv("DAM_RESOLUTION_PERCENT","100"))
s.render.fps=FPS;s.frame_start=1;s.frame_end=END
s.render.image_settings.file_format="PNG";s.render.image_settings.color_mode="RGB";s.render.film_transparent=False
s.view_settings.view_transform="AgX"
w=bpy.data.worlds.new("Dam cinematic atmosphere");s.world=w;w.use_nodes=True
wn=w.node_tree.nodes;wn.clear()
bg=wn.new("ShaderNodeBackground");sky=wn.new("ShaderNodeTexSky")
sky.sky_type="NISHITA";sky.sun_elevation=math.radians(24);sky.sun_rotation=math.radians(135)
sky.air_density=1.1;sky.dust_density=1.2;sky.ozone_density=1.0
outw=wn.new("ShaderNodeOutputWorld");w.node_tree.links.new(sky.outputs["Color"],bg.inputs["Color"])
bg.inputs["Strength"].default_value=.32;w.node_tree.links.new(bg.outputs["Background"],outw.inputs["Surface"])
def mat(n,c,rough=.65,metal=0,emit=0,bump=0):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get("Principled BSDF")
 p.inputs["Base Color"].default_value=(*c,1);p.inputs["Roughness"].default_value=rough;p.inputs["Metallic"].default_value=metal
 e=p.inputs.get("Emission Color") or p.inputs.get("Emission")
 if e and emit:e.default_value=(*c,1);p.inputs["Emission Strength"].default_value=emit
 if bump:
  nodes=m.node_tree.nodes;links=m.node_tree.links
  tex_fine=nodes.new("ShaderNodeTexNoise");tex_fine.inputs["Scale"].default_value=28;tex_fine.inputs["Detail"].default_value=8;tex_fine.inputs["Roughness"].default_value=.72
  tex_mid=nodes.new("ShaderNodeTexNoise");tex_mid.inputs["Scale"].default_value=6;tex_mid.inputs["Detail"].default_value=10;tex_mid.inputs["Roughness"].default_value=.78
  mix=nodes.new("ShaderNodeMixRGB");mix.blend_type="MULTIPLY";mix.inputs[0].default_value=.38
  links.new(tex_mid.outputs["Fac"],mix.inputs[1]);links.new(tex_fine.outputs["Fac"],mix.inputs[2])
  b=nodes.new("ShaderNodeBump");b.inputs["Strength"].default_value=min(.42,bump*1.25);b.inputs["Distance"].default_value=.22
  links.new(mix.outputs["Color"],b.inputs["Height"]);links.new(b.outputs["Normal"],p.inputs["Normal"])
 return m
concrete=mat("Weathered concrete",(.39,.43,.43),.88,bump=.2);rock=mat("Stratified rock",(.10,.15,.16),.94,bump=.35)
water=mat("Deep reservoir",(.008,.10,.17),.2,.2);cyan=mat("Moving water",(.015,.42,.58),.18,.1,.25)
steel=mat("Brushed steel",(.22,.31,.36),.27,.82);bark=mat("Pine bark",(.105,.047,.022),.96,0,bump=.12);copper=mat("Copper alloy",(.66,.25,.075),.3,.72)
dark=mat("Powerhouse interior",(.012,.025,.032),.5,.3);energy=mat("Electric energy",(.12,.82,.62),.25,.2,2)
white=mat("HUD white",(.9,.96,1),.3,0,.5);green=mat("Alpine vegetation",(.035,.105,.07),.9,bump=.2)
def edge(o,v=.1):
 b=o.modifiers.new("Edge chamfers","BEVEL");b.width=v;b.segments=3;o.modifiers.new("Weighted normals","WEIGHTED_NORMAL");return o
def cube(n,loc,dim,m,bev=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.dimensions=dim
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 if bev:edge(o,bev)
 return o
def pipe(n,a,b,r,m):
 a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=d.length,location=(a+b)/2)
 o=bpy.context.object;o.name=n;o.rotation_euler=d.to_track_quat("Z","Y").to_euler();o.data.materials.append(m);edge(o,min(.06,r*.12));return o
def ball(n,loc,scale,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def terrain_height(x,y,side):
 # Shared deterministic surface function: terrain mesh and vegetation use identical height.
 u=max(0.0,min(1.0,(abs(x)-24.0)/34.0))
 ridge=1.5+(1-u)*(4.5+6.0*(.5+.5*sin(y*.13+side)*cos(y*.08)))
 detail=.28*sin(x*.19+side)*cos(y*.17)+.16*sin(y*.37+x*.11)
 return ridge+detail
def terrain(name,side):
 v=[];f=[];nx,ny=36,48
 for j in range(ny+1):
  y=-42+84*j/ny
  for i in range(nx+1):
   u=i/nx;x=side*(24+34*u);z=terrain_height(x,y,side)
   v.append((x,y,z))
 for j in range(ny):
  for i in range(nx):
   a=j*(nx+1)+i;f.append((a,a+1,a+nx+2,a+nx+1))
 me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.materials.append(rock);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
 for p in me.polygons:p.use_smooth=True
 o.modifiers.new("Rock thickness","SOLIDIFY").thickness=3;o.modifiers.new("Terrain smoothing","SUBSURF").levels=1
terrain("Left mountain", -1);terrain("Right mountain",1);cube("Valley floor",(0,0,-1),(52,84,2),rock,.3)
# Thick curved arch/gravity dam mesh.
N=80;v=[];f=[]
for yo in (-1.8,1.8):
 for z in (0,22):
  for i in range(N+1):
   x=-26+52*i/N;v.append((x,1+.018*x*x+yo,z))
ix=lambda side,lev,i:side*2*(N+1)+lev*(N+1)+i
for i in range(N):
 f.extend([(ix(0,0,i),ix(0,0,i+1),ix(0,1,i+1),ix(0,1,i)),(ix(1,0,i+1),ix(1,0,i),ix(1,1,i),ix(1,1,i+1)),(ix(0,1,i),ix(0,1,i+1),ix(1,1,i+1),ix(1,1,i))])
f.extend([(ix(0,0,0),ix(0,1,0),ix(1,1,0),ix(1,0,0)),(ix(0,0,N),ix(1,0,N),ix(1,1,N),ix(0,1,N))])
me=bpy.data.meshes.new("Curved concrete wall");me.from_pydata(v,[],f);me.materials.append(concrete);o=bpy.data.objects.new("Hydroelectric dam wall",me);bpy.context.collection.objects.link(o);edge(o,.18)
# Curved crest service deck follows the dam wall centreline at every x.
road_v=[];road_f=[]
for i in range(N+1):
 x=-26+52*i/N;yc=1+.018*x*x
 road_v.extend([(x,yc-2.15,22.18),(x,yc+2.15,22.18),(x,yc-2.15,22.52),(x,yc+2.15,22.52)])
 if i:
  a=(i-1)*4;b=i*4
  road_f.extend([(a,b,b+1,a+1),(a+2,a+3,b+3,b+2),(a,a+2,b+2,b),(a+1,b+1,b+3,a+3)])
road_mesh=bpy.data.meshes.new("Curved crest roadway");road_mesh.from_pydata(road_v,[],road_f);road_mesh.materials.append(mat("Asphalt",(.075,.085,.085),.92,bump=.16))
road_obj=bpy.data.objects.new("Dam crest curved service road",road_mesh);bpy.context.collection.objects.link(road_obj);edge(road_obj,.06)
# Guardrail posts and rails trace the curved crest rather than crossing it in a straight line.
for side_y in (-1.9,1.9):
 for i in range(0,N+1,4):
  x=-26+52*i/N;yc=1+.018*x*x+side_y
  pipe("Crest railing post",(x,yc,22.5),(x,yc,23.65),.045,steel)
 for i in range(N):
  x1=-26+52*i/N;x2=-26+52*(i+1)/N
  y1=1+.018*x1*x1+side_y;y2=1+.018*x2*x2+side_y
  pipe("Curved crest handrail",(x1,y1,23.65),(x2,y2,23.65),.055,steel)

cube("Reservoir",(0,-17,12),(32,31,.28),water,.08);cube("Tailrace",(0,23,1.1),(18,34,.22),water,.08)
# Intake and connected pressure conduit.
cube("Intake tower",(7,-8,14),(4.2,4.2,14),concrete,.3);cube("Intake mouth",(4.82,-8,12),(.18,2.3,2.2),dark,.03)
for i in range(13):cube("Trash rack",(4.68,-9.05+i*.175,12),(.16,.055,5.2),steel,.02)
cube("Intake gate",(4.55,-8,10.1),(.2,2.5,.35),copper,.03)
pa=(5.1,-8,10.5);pb=(5.1,9.5,4.2);pipe("Penstock pressure pipe",pa,pb,1.28,steel);pipe("Water in penstock",pa,pb,.88,cyan)
for t in (.2,.45,.7,.9):
 p=Vector(pa).lerp(Vector(pb),t);pipe("Penstock saddle",(p.x-1.5,p.y,p.z-1.2),(p.x+1.5,p.y,p.z-1.2),.12,dark)
# Powerhouse cutaway, turbine runner + blades parented to spinning hub, generator.
cube("Powerhouse foundation",(5,14,1.8),(18,14,1.1),concrete,.2);cube("Powerhouse rear wall",(5,20,6),(18,.7,8),concrete,.15)
cube("Powerhouse left pier",(-4,14,6),(.8,11,8),concrete,.12);cube("Powerhouse right pier",(14,14,6),(.8,11,8),concrete,.12)
for x in (0,5,10):
 pipe("Turbine casing",(x,10,4),(x,14,4),1.45,steel)
 pivot=bpy.data.objects.new("Turbine rotating assembly",None);bpy.context.collection.objects.link(pivot);pivot.location=(x,12.3,4)
 hub=pipe("Turbine hub",(x,12,4),(x,12.65,4),.34,copper);hub.parent=pivot;hub.matrix_parent_inverse=pivot.matrix_world.inverted()
 for j in range(9):
  a=2*pi*j/9;b=cube("Runner blade",(x+cos(a)*.78,12.32,4+sin(a)*.78),(.95,.18,.22),copper,.07);b.rotation_euler[1]=-a;b.parent=pivot;b.matrix_parent_inverse=pivot.matrix_world.inverted()
 # Runner plane is XZ and the shaft points along Y: spin around Y.
 pivot.rotation_euler=(0,0,0);pivot.keyframe_insert(data_path="rotation_euler",frame=1);pivot.rotation_euler[1]=2*pi*18;pivot.keyframe_insert(data_path="rotation_euler",frame=END)
 for fc in pivot.animation_data.action.fcurves:
  for k in fc.keyframe_points:k.interpolation="LINEAR"
 pipe("Drive shaft",(x,12.7,4),(x,16.2,4),.22,steel)
 # Hollow stator: two visible steel end rings and an open central bore.
 bpy.ops.mesh.primitive_torus_add(major_radius=1.02,minor_radius=.16,major_segments=64,minor_segments=12,location=(x,17.3,5.2),rotation=(math.pi/2,0,0))
 stator_front=bpy.context.object;stator_front.name="Open stator front ring";stator_front.data.materials.append(steel)
 bpy.ops.mesh.primitive_torus_add(major_radius=1.02,minor_radius=.16,major_segments=64,minor_segments=12,location=(x,18.05,5.2),rotation=(math.pi/2,0,0))
 stator_back=bpy.context.object;stator_back.name="Open stator rear ring";stator_back.data.materials.append(steel)
 for ang in range(8):
  a=2*pi*ang/8
  pipe("Stator bridge",(x+1.02*cos(a),17.3,5.2+1.02*sin(a)),(x+1.02*cos(a),18.05,5.2+1.02*sin(a)),.085,steel)
 rotor=pipe("Generator rotor",(x,16.5,5.2),(x,18,5.2),.56,copper)
 rotor_axis=bpy.data.objects.new("Generator rotor axis",None);bpy.context.collection.objects.link(rotor_axis)
 rotor_axis.location=(x,17.25,5.2);rotor.parent=rotor_axis;rotor.matrix_parent_inverse=rotor_axis.matrix_world.inverted()
 rotor_axis.rotation_euler=(0,0,0);rotor_axis.keyframe_insert(data_path="rotation_euler",frame=1)
 rotor_axis.rotation_euler[1]=2*pi*18;rotor_axis.keyframe_insert(data_path="rotation_euler",frame=END)
 for fc in rotor_axis.animation_data.action.fcurves:
  for k in fc.keyframe_points:k.interpolation="LINEAR"
 for j in range(12):
  a=2*pi*j/12;ball("Stator winding",(x+1.05*cos(a),17.3,5.2+1.05*sin(a)),(.14,.16,.16),copper)
pipe("Draft tube",(5,14,3.5),(5,21,1.3),.72,steel)
# Independent spillway route and animated water ribbons.
for x in (-12,-6,0,6,12):
 cube("Spillway pier",(x,-.3,18),(1,3.2,7),concrete,.1);cube("Spillway gate",(x,-.65,15.7),(4.7,.28,3.4),steel,.08)
cube("Spillway chute",(16,6,9),(3.5,17,.55),concrete,.12)
for i in range(12):
 ob=cube("Spillway water",(16,-1+i*1.35,9.35-i*.32),(2.7,1.25,.13),cyan,.06)
 # A short repeating travel cycle; phase offsets create a continuous staggered stream.
 phase=i*4;start=1+phase;stop=start+45
 ob.keyframe_insert(data_path="location",frame=start);ob.location.y+=1.25;ob.keyframe_insert(data_path="location",frame=stop)
 for fc in ob.animation_data.action.fcurves:
  for k in fc.keyframe_points:k.interpolation="LINEAR"
  fc.modifiers.new(type="CYCLES")
# Transformer bank, pylon crossarms and actual connecting conductors.
for x in (0,5,10):
 cube("Step-up transformer",(x,23,3),(2.5,2.2,3.5),steel,.15)
 for j in range(7):cube("Cooling fin",(x-1.35+j*.45,23,3),(.09,2.35,2.6),copper,.02)
 for j in range(3):pipe("Transformer bushing",(x-.7+j*.7,23,4.8),(x-.7+j*.7,23,5.65),.12,white)
for x in (-15,17):
 cube("Pylon footing",(x,29,1.5),(2.2,2.2,3),dark,.15)
 for z in (5,9,13,17):
  pipe("Pylon leg",(x-.9,29,z-2),(x+.9,29,z+2),.12,steel)
  pipe("Pylon crossarm",(x-4,29,z),(x+4,29,z),.1,steel)
for z in (12,15,18):
 pipe("High-voltage cable",(-15,29,z),(17,29,z),.045,energy)
 for j in range(5):
  p=ball("Travelling power pulse",(-15,29,z),(.16,.16,.16),energy)
  # Every pulse travels the same distance in the same time; phase is staggered.
  start=1+j*12;stop=start+180
  p.keyframe_insert(data_path="location",frame=start);p.location.x=17;p.keyframe_insert(data_path="location",frame=stop)
  for fc in p.animation_data.action.fcurves:
   for k in fc.keyframe_points:k.interpolation="LINEAR"
   fc.modifiers.new(type="CYCLES")
# Sparse conifers on the mountain shoulders.
# Irregular multi-tier conifers scattered only on the outer mountain shoulders.
import random
rng=random.Random(24017)
for side in (-1,1):
 for i in range(72):
  x=side*(28+rng.random()*27);y=rng.uniform(-39,39);h=rng.uniform(2.0,4.8)
  ground=terrain_height(x,y,side)
  trunk=pipe("Pine trunk",(x,y,ground),(x,y,ground+h*.48),.12,bark)
  for tier in range(3):
   th=h*(.48+tier*.17);rad=h*(.23-tier*.035)
   bpy.ops.mesh.primitive_cone_add(vertices=9,radius1=rad,radius2=.03,depth=h*.48,location=(x,y,ground+th))
   crown=bpy.context.object;crown.name="Layered pine crown";crown.rotation_euler[2]=rng.uniform(0,2*pi);crown.data.materials.append(green)
# Animated camera target prevents the camera from drifting off subject.
bpy.ops.object.empty_add(type="SPHERE");target=bpy.context.object;target.name="Animated camera focus"
bpy.ops.object.camera_add(location=(48,-68,42));cam=bpy.context.object;cam.name="Cinematic camera";cam.data.lens=48;s.camera=cam
tr=cam.constraints.new("TRACK_TO");tr.target=target;tr.track_axis="TRACK_NEGATIVE_Z";tr.up_axis="UP_Y"
shots=[(1,(48,-68,42),(0,0,9)),(int(END*.18),(36,-54,31),(0,-5,12)),(int(END*.36),(24,-27,22),(5,-7,12)),(int(END*.54),(18,22,12),(5,13,5)),(int(END*.72),(12,22,11),(5,17,5)),(int(END*.88),(30,31,20),(5,25,7)),(END,(43,-52,34),(0,2,10))]
for fr,pos,focus in shots:
 cam.location=pos;cam.keyframe_insert(data_path="location",frame=fr);target.location=focus;target.keyframe_insert(data_path="location",frame=fr)
for ob in (cam,target):
 for fc in ob.animation_data.action.fcurves:
  for k in fc.keyframe_points:k.interpolation="BEZIER"
# Lighting and subtle compositor glow.
bpy.ops.object.light_add(type="SUN",location=(0,-25,45));sun=bpy.context.object;sun.data.energy=2;sun.rotation_euler=(math.radians(28),math.radians(-25),math.radians(-32))
def area(n,loc,power,size,focus):
 bpy.ops.object.light_add(type="AREA",location=loc);a=bpy.context.object;a.name=n;a.data.energy=power;a.data.shape="DISK";a.data.size=size;a.rotation_euler=(Vector(focus)-a.location).to_track_quat("-Z","Y").to_euler()
area("Reservoir softbox",(0,-35,32),4200,26,(0,0,8));area("Powerhouse rim",(8,18,22),2800,16,(5,14,5));area("Dam fill",(-25,-8,24),1800,18,(0,0,10))
s.use_nodes=True;nd=s.node_tree.nodes;nd.clear();rl=nd.new("CompositorNodeRLayers");gl=nd.new("CompositorNodeGlare");gl.glare_type="FOG_GLOW";gl.quality="HIGH";gl.threshold=1.4;gl.size=7;co=nd.new("CompositorNodeComposite");s.node_tree.links.new(rl.outputs["Image"],gl.inputs["Image"]);s.node_tree.links.new(gl.outputs["Image"],co.inputs["Image"])
# HUDs: safe camera-space placement; constant interpolation and exact non-overlapping windows.
def hud(text,start,stop,y,size):
 cu=bpy.data.curves.new("HUD font","FONT");cu.body=text;cu.size=size
 ob=bpy.data.objects.new("HUD "+text,cu);bpy.context.collection.objects.link(ob);ob.parent=cam;ob.location=(-8.8,y,-24);ob.data.materials.append(white)
 ob.hide_render=True;ob.keyframe_insert(data_path="hide_render",frame=1);ob.hide_render=False;ob.keyframe_insert(data_path="hide_render",frame=start);ob.hide_render=True;ob.keyframe_insert(data_path="hide_render",frame=min(END,stop+1))
 for fc in ob.animation_data.action.fcurves:
  for k in fc.keyframe_points:k.interpolation="CONSTANT"
labels=[(0,.13,"HYDROELECTRIC POWER","From stored water to electricity"),(.13,.27,"01  THE RESERVOIR","Water stored at height contains potential energy"),(.27,.40,"02  CONTROLLED INTAKE","Screens stop debris; gates regulate flow"),(.40,.56,"03  PENSTOCK & TURBINE","Pressure drives water through the runner"),(.56,.70,"04  GENERATOR","Electromagnetic induction produces current"),(.70,.85,"05  POWER TO THE GRID","A transformer raises voltage for transmission"),(.85,1,"06  SPILLWAY SAFETY","Excess water follows a separate bypass route")]
for a,b,h,sub in labels:
 st=max(1,int(a*END));en=max(st+1,int(b*END));hud(h,st,en,3.3,.55);hud(sub,st,en,2.55,.28)
# Load optional narration. Actual duration is used above; no fake word-level sync is claimed.
if AUDIO and Path(AUDIO).is_file():
 try:
  snd=bpy.data.sounds.load(str(Path(AUDIO)),check_existing=True);sp=bpy.data.speakers.new("Hindi narration");sp.sound=snd
  ob=bpy.data.objects.new("Hindi narration",sp);s.collection.objects.link(ob)
 except Exception as e:print("Narration load warning:",e)
bpy.ops.file.pack_all()
s.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=str(OUT/"how_a_dam_works.blend"))
mode=os.getenv("DAM_RENDER_MODE","preview").lower()
if mode=="preview":
 frames=sorted(set([1,int(END*.18),int(END*.36),int(END*.54),int(END*.72),int(END*.88),END]))
 for fr in frames:s.frame_set(fr);s.render.filepath=str(OUT/f"preview_{fr:05d}.png");bpy.ops.render.render(write_still=True)
elif mode=="build":
 print(f"Scene build complete: {OUT / 'how_a_dam_works.blend'}; {END} frames at {FPS} fps. Rendering is delegated to separate workers.")
elif mode=="full":
 s.frame_start=int(os.getenv("DAM_FRAME_START","1"));s.frame_end=min(END,int(os.getenv("DAM_FRAME_END",str(END))));s.render.filepath=str(OUT/"frame_");bpy.ops.render.render(animation=True)
else:raise ValueError("DAM_RENDER_MODE must be build, preview or full")
