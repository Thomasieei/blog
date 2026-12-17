import bpy, math, sys
from pathlib import Path
from mathutils import Vector
out=Path(sys.argv[-1]).resolve(); out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
def mat(name,color,metal=0,rough=.35):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 p=m.node_tree.nodes.get("Principled BSDF"); p.inputs["Base Color"].default_value=(*color,1); p.inputs["Metallic"].default_value=metal; p.inputs["Roughness"].default_value=rough
 return m
gold=mat("Brass",(.55,.24,.055),.8); stone=mat("Slate",(.035,.06,.09),.2); blue=mat("Azure",(.04,.35,.65),.5)
def cylinder(radius,depth,z,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=radius,depth=depth,location=(0,0,z)); o=bpy.context.object; o.data.materials.append(m); mod=o.modifiers.new("Rounded edges","BEVEL"); mod.width=.05; mod.segments=3; o.modifiers.new("Normals","WEIGHTED_NORMAL"); return o
cylinder(3,.3,-.15,stone); cylinder(1.45,.35,.175,gold); cylinder(1.25,.25,.475,stone)
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=.65,location=(0,0,1.8)); orb=bpy.context.object; orb.data.materials.append(blue)
for p in orb.data.polygons:p.use_smooth=True
for i in range(3):
 bpy.ops.mesh.primitive_torus_add(major_radius=1.05+i*.13,minor_radius=.035,major_segments=64,minor_segments=12,location=(0,0,1.8)); o=bpy.context.object; o.data.materials.append(gold)
 for f in (1,48,96):
  t=(f-1)/95; o.rotation_euler=(.5+i*.7+t*math.pi, i*.7+t*.7, t*math.pi*2); o.keyframe_insert(data_path="rotation_euler",frame=f)
for f in (1,48,96):
 orb.location.z=1.8+.18*math.sin((f-1)/95*math.pi); orb.keyframe_insert(data_path="location",frame=f)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.31)); bpy.context.object.data.materials.append(stone)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
for pos,power,color,size in [((4,-4,6),1300,(1,.72,.4),4),((-4,1,4),1600,(.25,.55,1),3),((1,5,5),1800,(.5,.8,1),3)]:
 bpy.ops.object.light_add(type="AREA",location=pos); l=bpy.context.object;l.data.energy=power;l.data.color=color;l.data.shape="DISK";l.data.size=size;aim(l,(0,0,1))
bpy.ops.object.camera_add(); c=bpy.context.object;s.camera=c;c.data.lens=45
for f in (1,48,96):
 a=-1.1+(f-1)/95*.65;c.location=(6*math.cos(a),6*math.sin(a),3.2);aim(c,(0,0,1.1));c.keyframe_insert(data_path="location",frame=f);c.keyframe_insert(data_path="rotation_euler",frame=f)
s.world.color=(.08,.08,.08);s.render.engine="CYCLES";s.cycles.samples=12;s.cycles.use_denoising=False
s.render.resolution_x=640;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.fps=24;s.frame_start=1;s.frame_end=96;s.render.image_settings.file_format="PNG";s.render.filepath=str(out/"frame_")
bpy.ops.wm.save_as_mainfile(filepath=str(out/"observatory.blend"))
bpy.ops.render.render(animation=True)
