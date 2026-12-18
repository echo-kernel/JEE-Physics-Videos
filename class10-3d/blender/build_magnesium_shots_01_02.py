import bpy, math, os
from mathutils import Vector

# Shot 01–02 asset build. This file deliberately contains NO combustion effects.
OUT = os.environ.get("CLASS10_OUTPUT_DIR", os.path.abspath("output"))
os.makedirs(OUT, exist_ok=True)
for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.film_transparent = False
scene.render.image_settings.color_depth = "8"
scene.render.fps = 24
scene.view_settings.view_transform = "AgX" if "AgX" in bpy.context.scene.view_settings.bl_rna.properties["view_transform"].enum_items.keys() else "Standard"
scene.view_settings.look = "AgX - Medium High Contrast" if "AgX - Medium High Contrast" in scene.view_settings.bl_rna.properties["look"].enum_items.keys() else "Medium High Contrast"
scene.view_settings.exposure = -0.8
scene.view_settings.gamma = 1.0
scene.render.filepath = os.path.join(OUT, "shot01_establishing.png")
scene.camera = None
scene.world = bpy.data.worlds.new("Lab studio world") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.025,0.035,0.05,1)
scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.18

def mat(name, color, metallic=0.0, rough=0.4, noise=False):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    n=m.node_tree.nodes; l=m.node_tree.links; p=n.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1); p.inputs["Metallic"].default_value=metallic; p.inputs["Roughness"].default_value=rough
    if noise:
        tex=n.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value=185; tex.inputs["Detail"].default_value=2.0; tex.inputs["Roughness"].default_value=.72
        bump=n.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=.13; bump.inputs["Distance"].default_value=.018
        l.new(tex.outputs["Fac"],bump.inputs["Height"]); l.new(bump.outputs["Normal"],p.inputs["Normal"])
    return m

steel=mat("Mg ribbon | satin silver metal",(0.48,.53,.57),.92,.27,True)
ceramic=mat("Alumina ceramic tile | warm ivory",(.58,.55,.48),.08,.31,True)
bench=mat("Laboratory bench | charcoal phenolic",(.025,.035,.044),.18,.34,True)
stainless=mat("Stainless steel forceps",(.29,.34,.39),.88,.22,True)
rubber=mat("Instrument grip | dark polymer",(.035,.043,.05),.05,.62,True)
back=mat("Background | slate blue",(.045,.065,.085),.05,.7,True)

def cube(name, loc, dims, material, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name; o.dimensions=dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(material)
    if bevel:
        b=o.modifiers.new("Machined edge radius","BEVEL"); b.width=bevel; b.segments=4
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return o

def cylinder_between(name,a,b,r,material,vertices=32):
    a,b=Vector(a),Vector(b); d=b-a
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=r, depth=d.length, location=(a+b)/2)
    o=bpy.context.object; o.name=name; o.rotation_euler=d.to_track_quat("Z","Y").to_euler(); o.data.materials.append(material)
    bevel=o.modifiers.new("Soft tool edges","BEVEL"); bevel.width=min(r*.22,.012); bevel.segments=3
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

# Benchtop and raised ceramic work tile.
cube("Laboratory worktop",(0,0,-.34),(10,7,.55),bench,.10)
cube("Ceramic reaction tile",(0,0,.015),(3.25,1.65,.16),ceramic,.075)

# A thin, continuous, slightly curled ribbon: flattened strip, not a rod.
N=72; width=.105; thick=.009
centres=[]
for i in range(N):
    t=i/(N-1); x=-1.25+2.5*t
    y=.10*math.sin(t*math.pi*2.0)+.025*math.sin(t*math.pi*7)
    z=.1015+.0015*math.sin(t*math.pi*2.7)+.0005*math.sin(t*math.pi*9)  # sit on the ceramic tile without clipping
    centres.append(Vector((x,y,z)))
verts=[]
for i,c in enumerate(centres):
    tangent=(centres[min(i+1,N-1)]-centres[max(i-1,0)]).normalized()
    side=Vector((-tangent.y,tangent.x,0)).normalized()
    if side.length<.5: side=Vector((0,1,0))
    for w,h in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        verts.append(tuple(c+side*(width*.5*w)+Vector((0,0,thick*.5*h))))
faces=[]
for i in range(N-1):
    a=i*4; b=(i+1)*4
    for j in range(4): faces.append((a+j,a+(j+1)%4,b+(j+1)%4,b+j))
faces.extend([(0,1,2,3),((N-1)*4+3,(N-1)*4+2,(N-1)*4+1,(N-1)*4)])
mesh=bpy.data.meshes.new("Continuous formed magnesium strip mesh"); mesh.from_pydata(verts,[],faces); mesh.materials.append(steel)
ribbon=bpy.data.objects.new("Magnesium ribbon | thin continuous strip",mesh); scene.collection.objects.link(ribbon)
for f in mesh.polygons: f.use_smooth=True
bev=ribbon.modifiers.new("Fine rolled ribbon edges","BEVEL"); bev.width=.004; bev.segments=3
ribbon.modifiers.new("Ribbon weighted normals","WEIGHTED_NORMAL")

# Forceps enter from frame edge; tapered-looking two stainless arms with dark grips.
cylinder_between("Forceps arm A",(-1.9,-.36,.34),(-1.02,-.08,.115),.022,stainless)
cylinder_between("Forceps arm B",(-1.9,-.48,.34),(-1.02,-.13,.115),.022,stainless)
cylinder_between("Forceps grip A",(-2.05,-.40,.37),(-1.72,-.35,.32),.033,rubber)
cylinder_between("Forceps grip B",(-2.05,-.53,.37),(-1.72,-.47,.32),.033,rubber)
# Small realistic tool hinge.
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=.055, location=(-1.92,-.445,.35))
hinge=bpy.context.object; hinge.name="Forceps hinge"; hinge.data.materials.append(stainless)

# Minimal out-of-focus lab backdrop, no decorative clutter.
cube("Vertical laboratory backdrop",(0,2.65,1.45),(10,.18,3.6),back,.06)
# A restrained glass beaker silhouette in background, kept away from hero subject.
glass=bpy.data.materials.new("Clear borosilicate glass"); glass.diffuse_color=(.25,.38,.44,.22); glass.use_nodes=True
gp=glass.node_tree.nodes.get("Principled BSDF"); gp.inputs["Base Color"].default_value=(.25,.38,.44,1); gp.inputs["Metallic"].default_value=.05; gp.inputs["Roughness"].default_value=.12
if "Transmission" in gp.inputs: gp.inputs["Transmission"].default_value=.72
if "IOR" in gp.inputs: gp.inputs["IOR"].default_value=1.47
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=.25, depth=.72, location=(2.2,1.55,.55))
beaker=bpy.context.object; beaker.name="Out-of-focus borosilicate beaker"; beaker.data.materials.append(glass)
bev=beaker.modifiers.new("Rounded glass rim","BEVEL"); bev.width=.035; bev.segments=4
# Open top impression via torus rim.
bpy.ops.mesh.primitive_torus_add(major_radius=.245, minor_radius=.018, major_segments=64, minor_segments=12, location=(2.2,1.55,.92))
rim=bpy.context.object; rim.name="Beaker rim"; rim.data.materials.append(glass)

def aim(obj, point):
    obj.rotation_euler=(Vector(point)-obj.location).to_track_quat("-Z","Y").to_euler()
def area(name,loc,power,color,size,target):
    bpy.ops.object.light_add(type="AREA", location=loc); o=bpy.context.object; o.name=name; o.data.energy=power; o.data.color=color; o.data.shape="DISK"; o.data.size=size; aim(o,target)
    return o
area("Large cool key softbox",(-2.8,-3.6,4.8),260,(.72,.84,1),4.2,(0,0,0))
area("Long silver rim strip",(1.2,1.1,3.5),360,(.84,.91,1),2.4,(0,0,.1))
area("Warm fill card",(-3.8,.2,2.0),110,(1,.72,.48),3.0,(0,0,0))
area("Top reflection card",(0,-.2,5.0),150,(1,1,1),3.0,(0,0,0))

def camera(name,loc,target,lens,focus,aperture):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.name=name; c.data.lens=lens; aim(c,target)
    c.data.dof.use_dof=True; c.data.dof.focus_object=focus; c.data.dof.aperture_fstop=aperture
    scene.camera=c; return c

# Shot 01: establish the ribbon, tile and lab context.
cam1=camera("SHOT 01 | Establishing macro", (3.8,-6.8,3.5),(0,0,.08),52,ribbon,6.3)
scene.render.filepath=os.path.join(OUT,"shot01_establishing.png")
bpy.ops.render.render(write_still=True)

# Shot 02: grazing macro angle along the brushed strip; narrower focus plane.
cam2=camera("SHOT 02 | Surface detail",(2.8,-3.8,1.75),(0,0,.12),62,ribbon,5.6)
scene.render.filepath=os.path.join(OUT,"shot02_surface_detail.png")
bpy.ops.render.render(write_still=True)

# Save editable native scene with both shot cameras and all non-combustion assets.
scene.camera=cam1
scene.render.filepath="//preview/"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"magnesium_shots_01_02.blend"))
print("SHOT_ASSET_BUILD_OK: shots 01 and 02 rendered; no combustion assets created.")

# Preview policy: render only the two approved still frames; no animation or combustion pass.
