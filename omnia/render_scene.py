import bpy,math,sys
from pathlib import Path
out=Path(sys.argv[sys.argv.index("--")+1]).resolve()
out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
def material(name,color,metal=0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF");p.inputs["Base Color"].default_value=(*color,1);p.inputs["Metallic"].default_value=metal
    return m
bpy.ops.mesh.primitive_plane_add(size=200)
bpy.context.object.data.materials.append(material("Ground",(.06,.09,.13)))
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,location=(0,0,1.2))
o=bpy.context.object;o.data.materials.append(material("Copper",(.7,.23,.08),.8))
for p in o.data.polygons:p.use_smooth=True
for loc,power,size in [((3,-4,6),1800,4),((-4,1,4),1200,3)]:
    bpy.ops.object.light_add(type="AREA",location=loc)
    l=bpy.context.object;l.data.energy=power;l.data.shape="DISK";l.data.size=size
    from mathutils import Vector
    l.rotation_euler=(Vector((0,0,1))-l.location).to_track_quat("-Z","Y").to_euler()
bpy.ops.object.camera_add(location=(5,-7,4))
c=bpy.context.object;c.rotation_euler=(Vector((0,0,1))-c.location).to_track_quat("-Z","Y").to_euler()
s=bpy.context.scene;s.camera=c;s.render.engine="CYCLES";s.cycles.samples=24;s.cycles.use_denoising=False
s.render.resolution_x=640;s.render.resolution_y=480;s.render.resolution_percentage=100
s.render.image_settings.file_format="PNG";s.render.filepath=str(out/"scene.png")
bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"))
bpy.ops.render.render(write_still=True)
