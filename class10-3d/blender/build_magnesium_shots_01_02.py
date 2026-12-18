import bpy, bmesh, math, os
from mathutils import Vector

# Research-led rebuild: physically scaled Class X magnesium practical.
# Preview stills only. No ignition, combustion, animation, narration or video.
OUT = os.environ.get("CLASS10_OUTPUT_DIR", os.path.abspath("output"))
os.makedirs(OUT, exist_ok=True)

# Reset scene deterministically.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine="CYCLES"
scene.cycles.samples=32
scene.cycles.use_denoising=True
scene.render.threads_mode="FIXED"
scene.render.threads=2
scene.render.resolution_x=1280
scene.render.resolution_y=720
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGB"
scene.render.image_settings.color_depth="8"
scene.render.film_transparent=False
scene.view_settings.view_transform="AgX"
scene.view_settings.look="AgX - Medium High Contrast"
scene.view_settings.exposure=0.0
scene.view_settings.gamma=1.0
scene.render.image_settings.compression=15

# Metric scale: one Blender unit is one metre.
scene.unit_settings.system="METRIC"
scene.unit_settings.scale_length=1.0
scene.world=bpy.data.worlds.new("Neutral laboratory studio") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world.use_nodes=True
bg=scene.world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value=(.20,.23,.27,1)
bg.inputs["Strength"].default_value=.22

def mat(name,color,metal=0.0,rough=.4):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1)
    p.inputs["Metallic"].default_value=metal
    p.inputs["Roughness"].default_value=rough
    return m

def cube(name,loc,scale,material,bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(material)
    if bevel:
        b=o.modifiers.new("Manufactured edge radius","BEVEL"); b.width=bevel; b.segments=4
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return o

def beam(name,a,b,r,material,r2=None):
    a,b=Vector(a),Vector(b); d=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=r,radius2=(r if r2 is None else r2),depth=d.length,location=(a+b)/2)
    o=bpy.context.object; o.name=name; o.rotation_euler=d.to_track_quat("Z","Y").to_euler()
    o.data.materials.append(material)
    be=o.modifiers.new("Soft machined edges","BEVEL"); be.width=min(r,r if r2 is None else r2)*.18; be.segments=3
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

def cylinder(name,loc,r,depth,material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=depth,location=loc)
    o=bpy.context.object; o.name=name; o.data.materials.append(material)
    be=o.modifiers.new("Rounded edges","BEVEL"); be.width=min(r*.18,depth*.15); be.segments=3
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

# Materials.
mag=mat("Magnesium | clean silvery metal",(.62,.67,.71),1.0,.27)
mp=mag.node_tree.nodes.get("Principled BSDF")
if "Anisotropic IOR Level" in mp.inputs: mp.inputs["Anisotropic IOR Level"].default_value=.32
noise=mag.node_tree.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value=850; noise.inputs["Detail"].default_value=2
bump=mag.node_tree.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=.08; bump.inputs["Distance"].default_value=.000018
mag.node_tree.links.new(noise.outputs["Fac"],bump.inputs["Height"])
mag.node_tree.links.new(bump.outputs["Normal"],mp.inputs["Normal"])
steel=mat("Stainless steel laboratory tongs",(.48,.53,.58),.92,.23)
rubber=mat("Heat resistant dark grip",(.025,.03,.035),0,.72)
benchmat=mat("Laboratory laminate worktop",(.19,.205,.20),.05,.42)
ceramic=mat("White glazed watch glass ceramic? no - glass dish",(.7,.76,.8),0,.18)
burner_mat=mat("Bunsen burner brushed steel",(.28,.32,.36),.82,.28)
black=mat("Burner base enamel",(.025,.03,.034),.12,.34)
back=mat("Soft charcoal laboratory backdrop",(.045,.06,.072),0,.82)

# Worktop at a real tabletop height; objects rest on its top surface.
table_top=.78
cube("Laboratory worktop",(0,0,table_top-.035),(.85,.62,.07),benchmat,.012)
cube("Rear seamless backdrop",(0,.34,1.12),(.85,.025,.68),back,.012)

# Magnesium ribbon dimensions taken from manufacturer specifications: ~3.0 x 0.15 mm.
# Short Class X demonstration piece is 25 mm long (NCERT specifies 2-3 cm).
L=.025; W=.0030; T=.00015
N=64; across=6
verts=[]
for i in range(N+1):
    t=i/N
    x=-L/2+L*t
    y=.0010*math.sin(t*math.pi*2)+.00025*math.sin(t*math.pi*6)
    z=table_top+.013+.00025*math.sin(t*math.pi*3)
    for j in range(across+1):
        u=j/across*2-1
        curl=.00018*(abs(u)**5)
        verts.append((x,y+u*W/2,z+curl))
faces=[]
for i in range(N):
    for j in range(across):
        a=i*(across+1)+j; b=(i+1)*(across+1)+j
        faces.append((a,b,b+1,a+1))
me=bpy.data.meshes.new("25mm x 3mm x 0.15mm magnesium strip")
me.from_pydata(verts,[],faces); me.materials.append(mag); me.update()
ribbon=bpy.data.objects.new("Magnesium ribbon | 25mm practical sample",me); scene.collection.objects.link(ribbon)
for p in me.polygons: p.use_smooth=True
sol=ribbon.modifiers.new("Measured foil thickness","SOLIDIFY"); sol.thickness=T; sol.offset=-.5
bev=ribbon.modifiers.new("Very small foil edge radius","BEVEL"); bev.width=.000035; bev.segments=2

# Hollow watch glass: a revolved, physically shallow dish with inner and outer surfaces.
glass=bpy.data.materials.new("Borosilicate watch glass | optical glass")
glass.diffuse_color=(.65,.76,.83,.18); glass.use_nodes=True
gp=glass.node_tree.nodes.get("Principled BSDF")
gp.inputs["Base Color"].default_value=(.78,.86,.92,1)
gp.inputs["Metallic"].default_value=0
gp.inputs["Roughness"].default_value=.045
if "Transmission" in gp.inputs: gp.inputs["Transmission"].default_value=1.0
if "IOR" in gp.inputs: gp.inputs["IOR"].default_value=1.47
def watch_glass():
    # Cross-section travels from underside centre out over rim and back along inner bowl.
    profile=[(.001,.001),(.010,.0012),(.022,.003),(.034,.0065),(.041,.009),
             (.042,.010),(.0405,.010),(.039,.0085),(.032,.0058),(.020,.0030),(.008,.0018),(.001,.0017)]
    seg=128; vs=[]; fs=[]
    for r,z in profile:
        for k in range(seg):
            a=2*math.pi*k/seg
            vs.append((.025+r*math.cos(a),.015+r*math.sin(a),table_top+z))
    for q in range(len(profile)-1):
        for k in range(seg):
            a=q*seg+k; b=q*seg+(k+1)%seg
            c=(q+1)*seg+(k+1)%seg; d=(q+1)*seg+k
            fs.append((a,b,c,d))
    mesh=bpy.data.meshes.new("Watch glass lathed wall section"); mesh.from_pydata(vs,[],fs); mesh.materials.append(glass); mesh.update()
    bm=bmesh.new(); bm.from_mesh(mesh); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(mesh); bm.free()
    ob=bpy.data.objects.new("Shallow borosilicate watch glass",mesh); scene.collection.objects.link(ob)
    for p in mesh.polygons: p.use_smooth=True
    return ob
dish=watch_glass()

# Realistic scissor-style laboratory tongs, positioned to grip the ribbon's left end.
pivot=(-.060,-.010,table_top+.038)
cylinder("Tongs central pivot",pivot,.0032,.003,steel)
beam("Tongs upper handle",(-.145,-.020,table_top+.050),(-.060,-.010,table_top+.038),.0025,steel,.0020)
beam("Tongs lower handle",(-.145,-.035,table_top+.050),(-.060,-.010,table_top+.038),.0025,steel,.0020)
beam("Tongs upper jaw",(-.060,-.010,table_top+.038),(-.012,-.001,table_top+.014),.0018,steel,.0009)
beam("Tongs lower jaw",(-.060,-.010,table_top+.038),(-.012,.004,table_top+.014),.0018,steel,.0009)
beam("Upper grip sleeve",(-.150,-.020,table_top+.050),(-.128,-.024,table_top+.048),.0035,rubber,.0032)
beam("Lower grip sleeve",(-.150,-.035,table_top+.050),(-.128,-.033,table_top+.048),.0035,rubber,.0032)

# Bunsen burner, unlit: included as authentic experiment context, not as a flame effect.
cylinder("Bunsen burner weighted base",(.13,.085,table_top+.006),.026,.012,black)
cylinder("Bunsen burner collar",(.13,.085,table_top+.018),.009,.012,burner_mat)
cylinder("Bunsen burner barrel",(.13,.085,table_top+.060),.0048,.075,burner_mat)
cylinder("Air intake ring",(.13,.085,table_top+.040),.006,.006,steel)

# Reflection cards: visible only through controlled light/reflection, no featureless blown-out tile.
def aim(obj,target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()
def area(name,loc,target,power,size_x,size_y,color):
    bpy.ops.object.light_add(type="AREA",location=loc); o=bpy.context.object; o.name=name
    o.data.energy=power; o.data.shape="RECTANGLE"; o.data.size=size_x; o.data.size_y=size_y
    o.data.color=color; aim(o,target); return o
hero=(0,0,table_top+.01)
area("Large overhead softbox",(-.10,-.16,1.28),hero,65,.38,.22,(.82,.89,1.0))
area("Narrow silver edge strip",(.08,.02,1.02),hero,38,.28,.035,(1.0,.96,.88))
area("Soft front fill",(.18,-.22,.94),hero,12,.22,.16,(.78,.86,1.0))
area("Back rim softbox",(-.18,.18,1.12),hero,28,.25,.06,(1.0,.88,.72))

def camera(name,loc,target,lens,focus_obj,fstop):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.name=name
    c.data.lens=lens; c.data.sensor_width=36
    aim(c,target)
    c.data.dof.use_dof=True; c.data.dof.focus_object=focus_obj; c.data.dof.aperture_fstop=fstop
    scene.camera=c; return c

# Shot 01: context-first, ribbon and tongs readable; watch glass and unlit burner establish NCERT setup.
cam1=camera("SHOT 01 | NCERT practical establishing",(.19,-.43,1.08),(.0,.025,.805),50,ribbon,8.0)
scene.render.filepath=os.path.join(OUT,"shot01_establishing.png")
bpy.ops.render.render(write_still=True)

# Shot 02: true macro scale of the 3mm ribbon; focus plane follows the metal surface.
cam2=camera("SHOT 02 | True-scale magnesium macro",(.035,-.105,.835),(0,0,table_top+.013),100,ribbon,11.0)
scene.camera=cam2
scene.render.filepath=os.path.join(OUT,"shot02_surface_detail.png")
bpy.ops.render.render(write_still=True)

scene.camera=cam1
scene.render.filepath="//preview/"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"magnesium_shots_01_02.blend"))
print("SHOT_ASSET_BUILD_OK: metric 3mm magnesium ribbon, NCERT apparatus, Cycles stills only.")
