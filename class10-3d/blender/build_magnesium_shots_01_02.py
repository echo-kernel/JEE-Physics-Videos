import bpy, math, os
from mathutils import Vector

# Rebuild of Shots 01-02. Still previews only: no combustion, animation or audio.
OUT = os.environ.get("CLASS10_OUTPUT_DIR", os.path.abspath("output"))
os.makedirs(OUT, exist_ok=True)
for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x, scene.render.resolution_y = 1280, 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.image_settings.color_depth = "8"
scene.render.fps = 24
scene.view_settings.view_transform = "AgX" if "AgX" in scene.view_settings.bl_rna.properties["view_transform"].enum_items.keys() else "Standard"
scene.view_settings.look = "AgX - Medium High Contrast" if "AgX - Medium High Contrast" in scene.view_settings.bl_rna.properties["look"].enum_items.keys() else "Medium High Contrast"
scene.view_settings.exposure = -0.25
scene.view_settings.gamma = 1.0
scene.render.image_settings.color_mode = "RGBA"
scene.render.film_transparent = False
scene.render.filepath = os.path.join(OUT, "shot01_establishing.png")
scene.camera = None
scene.world = bpy.data.worlds.new("Neutral studio environment") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (.22,.25,.29,1)
scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = .32

def principled(name, color, metallic=0, rough=.4):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1)
    p.inputs["Metallic"].default_value=metallic
    p.inputs["Roughness"].default_value=rough
    return m

# Brushed metal: fine directional roughness variation, not coarse bump noise.
steel=principled("Magnesium | brushed satin silver",(.56,.61,.65),.88,.29)
nt=steel.node_tree; p=nt.nodes.get("Principled BSDF")
tex=nt.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value=420; tex.inputs["Detail"].default_value=2
mapping=nt.nodes.new("ShaderNodeTexCoord")
sep=nt.nodes.new("ShaderNodeSeparateXYZ")
nt.links.new(mapping.outputs["Generated"],sep.inputs[0])
wave=nt.nodes.new("ShaderNodeTexWave"); wave.wave_type="BANDS"; wave.bands_direction="X"; wave.inputs["Scale"].default_value=165; wave.inputs["Distortion"].default_value=2.0
bump=nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=.045; bump.inputs["Distance"].default_value=.006
nt.links.new(wave.outputs["Color"],bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"],p.inputs["Normal"])
roughr=nt.nodes.new("ShaderNodeMapRange"); roughr.inputs["From Min"].default_value=0; roughr.inputs["From Max"].default_value=1; roughr.inputs["To Min"].default_value=.23; roughr.inputs["To Max"].default_value=.34
nt.links.new(tex.outputs["Fac"],roughr.inputs["Value"]); nt.links.new(roughr.outputs["Result"],p.inputs["Roughness"])

ceramic=principled("Matte alumina reaction tile",(.37,.36,.33),.02,.48)
bench=principled("Dark phenolic laboratory worktop",(.027,.036,.044),.12,.32)
stainless=principled("Polished stainless steel forceps",(.48,.54,.59),.92,.2)
rubber=principled("Black instrument grip polymer",(.018,.022,.027),.0,.72)
back=principled("Deep neutral laboratory background",(.055,.071,.083),.0,.78)

def cube(name,loc,dims,material,bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material)
    if bevel:
        b=o.modifiers.new("Small manufactured edge radius","BEVEL"); b.width=bevel; b.segments=5
        o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

def tapered_beam(name,a,b,r1,r2,material,verts=24):
    a,b=Vector(a),Vector(b); d=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=d.length, location=(a+b)/2)
    o=bpy.context.object; o.name=name; o.rotation_euler=d.to_track_quat("Z","Y").to_euler(); o.data.materials.append(material)
    bevel=o.modifiers.new("Precision softened edges","BEVEL"); bevel.width=min(r1,r2)*.22; bevel.segments=3
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

def cylinder(name,loc,radius,depth,material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=radius,depth=depth,location=loc)
    o=bpy.context.object; o.name=name; o.data.materials.append(material)
    b=o.modifiers.new("Rounded machined edges","BEVEL"); b.width=.012; b.segments=3
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

# Dark work surface; smaller, less overexposed ceramic tile.
cube("Laboratory bench",(0,0,-.34),(10,7,.55),bench,.10)
cube("Ceramic reaction tile",(0,0,.015),(2.75,1.35,.16),ceramic,.055)

# Formed thin magnesium ribbon, with gentle bends and slight edge curl.
N=100; width=.095; thick=.008
centres=[]
for i in range(N):
    t=i/(N-1); x=-1.10+2.20*t
    y=.075*math.sin(t*math.pi*2)+.018*math.sin(t*math.pi*8)
    z=.101+.002*math.sin(t*math.pi*3)
    centres.append(Vector((x,y,z)))
verts=[]
for i,c in enumerate(centres):
    tangent=(centres[min(i+1,N-1)]-centres[max(i-1,0)]).normalized()
    side=Vector((-tangent.y,tangent.x,0)).normalized()
    for j in range(9):
        u=j/8*2-1
        # very slight raised edges, like a formed thin strip
        edge_lift=.003*(abs(u)**5)
        verts.append(tuple(c+side*(width*.5*u)+Vector((0,0,edge_lift))))
faces=[]
for i in range(N-1):
    for j in range(8):
        a=i*9+j; b=(i+1)*9+j
        faces.append((a,a+1,b+1,b))
mesh=bpy.data.meshes.new("Thin formed ribbon surface"); mesh.from_pydata(verts,[],faces); mesh.materials.append(steel)
ribbon=bpy.data.objects.new("Magnesium ribbon | formed thin strip",mesh); scene.collection.objects.link(ribbon)
for poly in mesh.polygons: poly.use_smooth=True
solid=ribbon.modifiers.new("Metal foil thickness","SOLIDIFY"); solid.thickness=.008; solid.offset=-.5
bevel=ribbon.modifiers.new("Soft rolled edges","BEVEL"); bevel.width=.002; bevel.segments=3

# Forceps: tapered metal arms, visible gripping tips, pivot and textured grip sleeves.
tapered_beam("Forceps upper arm",(-1.55,-.28,.29),(-.92,-.09,.115),.027,.010,stainless)
tapered_beam("Forceps lower arm",(-1.55,-.48,.29),(-.92,-.16,.115),.027,.010,stainless)
tapered_beam("Upper gripping jaw",(-.92,-.09,.115),(-.78,-.015,.108),.010,.004,stainless)
tapered_beam("Lower gripping jaw",(-.92,-.16,.115),(-.78,-.075,.108),.010,.004,stainless)
tapered_beam("Upper dark grip",(-1.78,-.32,.34),(-1.48,-.27,.29),.042,.035,rubber)
tapered_beam("Lower dark grip",(-1.78,-.52,.34),(-1.48,-.47,.29),.042,.035,rubber)
cylinder("Forceps pivot",(-1.57,-.40,.30),.055,.045,stainless)

# Proper hollow beaker mesh: outer wall, inner wall, base and open rim.
glass=bpy.data.materials.new("Borosilicate glass | clear"); glass.diffuse_color=(.55,.72,.82,.22); glass.use_nodes=True
gp=glass.node_tree.nodes.get("Principled BSDF")
gp.inputs["Base Color"].default_value=(.65,.78,.86,1)
gp.inputs["Roughness"].default_value=.08
if "Transmission" in gp.inputs: gp.inputs["Transmission"].default_value=.92
if "IOR" in gp.inputs: gp.inputs["IOR"].default_value=1.47
def make_beaker():
    seg=96; rings=[(.205,.025),(.225,.045),(.225,.68),(.217,.70),(.197,.70),(.198,.075),(.18,.055),(.02,.055)]
    vs=[]; fs=[]
    for r,z in rings:
        for k in range(seg):
            a=2*math.pi*k/seg
            vs.append((2.05+r*math.cos(a),1.28+r*math.sin(a),z))
    for q in range(len(rings)-1):
        for k in range(seg):
            a=q*seg+k; b=q*seg+(k+1)%seg
            c=(q+1)*seg+(k+1)%seg; d=(q+1)*seg+k
            fs.append((a,b,c,d))
    me=bpy.data.meshes.new("Hollow beaker walls and base"); me.from_pydata(vs,[],fs); me.materials.append(glass)
    ob=bpy.data.objects.new("Hollow borosilicate beaker",me); scene.collection.objects.link(ob)
    for poly in me.polygons: poly.use_smooth=True
    return ob
beaker=make_beaker()

# Restrained laboratory background and lighting cards.
cube("Laboratory rear wall",(0,2.7,1.45),(10,.18,3.6),back,.06)
def aim(o,p): o.rotation_euler=(Vector(p)-o.location).to_track_quat("-Z","Y").to_euler()
def area(name,loc,power,color,size,target):
    bpy.ops.object.light_add(type="AREA",location=loc); o=bpy.context.object; o.name=name
    o.data.energy=power; o.data.color=color; o.data.shape="RECTANGLE"; o.data.size=size; o.data.size_y=size*.42; aim(o,target)
    return o
area("Large cool key softbox",(-2.6,-3.2,4.0),420,(.78,.87,1),3.6,(0,0,0))
area("Long metal reflection strip",(1.1,.5,3.0),520,(.92,.96,1),2.6,(0,0,.1))
area("Warm bounce card",(-3.0,.0,1.7),130,(1,.78,.58),2.4,(0,0,0))
area("Top softbox",(0,-.4,4.7),180,(1,1,1),3.2,(0,0,0))

def camera(name,loc,target,lens,focus,aperture):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.name=name; c.data.lens=lens
    aim(c,target); c.data.dof.use_dof=True; c.data.dof.focus_object=focus; c.data.dof.aperture_fstop=aperture
    scene.camera=c; return c

# Shot 01: wider context, ribbon is the visual hero; tile no longer dominates.
cam1=camera("SHOT 01 | Laboratory establishing", (3.5,-6.4,3.0),(0,.05,.12),48,ribbon,8.0)
scene.render.filepath=os.path.join(OUT,"shot01_establishing.png")
bpy.ops.render.render(write_still=True)

# Shot 02: grazing macro view with complete ribbon and controlled crop.
cam2=camera("SHOT 02 | Magnesium surface macro",(1.65,-3.2,1.05),(0,0,.10),75,ribbon,7.1)
scene.render.filepath=os.path.join(OUT,"shot02_surface_detail.png")
bpy.ops.render.render(write_still=True)

scene.camera=cam1
scene.render.filepath="//preview/"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"magnesium_shots_01_02.blend"))
print("SHOT_ASSET_BUILD_OK: rebuilt two stills; no combustion, animation or audio.")
