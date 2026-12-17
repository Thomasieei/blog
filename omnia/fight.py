import bpy, math, random
from mathutils import Vector
from math import sin,cos,pi
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
s=bpy.context.scene
def mat(n,c,m=0,r=.4):
 a=bpy.data.materials.new(n); a.diffuse_color=(*c,1); a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*c,1); p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
 return a
steel=mat('Steel',(.22,.27,.32),.75); blue=mat('Cobalt',(.025,.15,.38),.65); red=mat('Crimson',(.42,.035,.025),.65); black=mat('Undersuit',(.025,.028,.035)); gold=mat('Brass',(.55,.28,.08),.7); floor=mat('Basalt',(.07,.08,.09))
def ball(n,p,scale,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=p);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m)
 for f in o.data.polygons:f.use_smooth=True
 return o
def cube(n,p,scale,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m);return o
def rod(n,m,r):
 bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=r,depth=1);o=bpy.context.object;o.name=n;o.data.materials.append(m)
 for f in o.data.polygons:f.use_smooth=True
 return o
def place(o,a,b,f):
 a,b=Vector(a),Vector(b);d=b-a;o.location=(a+b)/2;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.scale.z=d.length
 for k in ('location','rotation_quaternion','scale'):o.keyframe_insert(k,frame=f)
def pos(o,p,f):
 o.location=p;o.keyframe_insert('location',frame=f)
cube('Arena',(0,0,-.17),(18,18,.3),floor)
for i in range(16):
 a=i*2*pi/16
 cube('Pillar',(6*cos(a),6*sin(a),2),( .55,.55,4),floor)
for i in range(-5,6):
 cube('Floor seam',(i,0,-.012),(.018,12,.012),steel)
 cube('Floor seam',(0,i,-.011),(12,.018,.012),steel)
fighters=[]
for name,m in [('Azure',blue),('Ember',red)]:
 o={'body':ball(name+' cuirass',(0,0,0),(.28,.39,.43),m),'hips':ball(name+' hips',(0,0,0),(.22,.29,.19),black),'head':ball(name+' helmet',(0,0,0),(.19,.21,.24),steel),'visor':ball(name+' visor',(0,0,0),(.07,.17,.065),black)}
 for side in (-1,1):
  for part,r,ma in [('upperarm',.105,m),('forearm',.115,steel),('thigh',.14,m),('shin',.12,steel)]:o[part,side]=rod(name+part,ma,r)
  for part,sc,ma in [('shoulder',(.15,.16,.15),m),('hand',(.11,.10,.12),steel),('foot',(.21,.115,.085),black),('knee',(.13,.13,.12),gold)]:o[part,side]=ball(name+part,(0,0,0),sc,ma)
 fighters.append(o)
def pulse(t,c,w):return max(0,1-abs(t-c)/w)**2
for f in range(1,193):
 t=(f-1)/24
 for j,o in enumerate(fighters):
  d=1 if j==0 else -1
  attack=sum(pulse(t,c,.48) for c in ([1.2,3.3,5.5,6.8] if j==0 else [2.2,4.3,6.1]))
  hit=sum(pulse(t,c,.32) for c in ([2.2,4.3,6.1] if j==0 else [1.2,3.3,5.5,6.8]))
  x=-d*(.88+.20*cos(t*1.6)) + d*.30*attack-d*.22*hit
  z=.99+.035*sin(t*7+j)-.12*hit
  def P(a,b,c):return (x+d*a,b,z+c)
  pos(o['hips'],P(0,0,0),f);pos(o['body'],P(.08*attack-.1*hit,0,.39),f);pos(o['head'],P(.10*attack-.16*hit,0,.91),f);pos(o['visor'],P(.27+.10*attack-.16*hit,0,.94),f)
  for side in (-1,1):
   sh=P(.02,side*.34,.62); hip=P(0,side*.16,0)
   ext=attack if side==(-1 if j==0 else 1) else 0
   elbow=P(.12+.28*ext,side*(.42-.14*ext),.34+.23*ext)
   hand=P(.38+.45*ext,side*(.23-.12*ext),.61+.28*ext)
   foot=(x-d*.16+side*d*.24,side*.23,.10)
   knee=P(.16+side*.12,side*.20,-.44)
   for part,a,b in [('upperarm',sh,elbow),('forearm',elbow,hand),('thigh',hip,knee),('shin',knee,foot)]:place(o[part,side],a,b,f)
   for part,p in [('shoulder',sh),('hand',hand),('foot',foot),('knee',knee)]:pos(o[part,side],p,f)
def light(p,c,power,size):
 bpy.ops.object.light_add(type='AREA',location=p);o=bpy.context.object;o.data.energy=power;o.data.color=c;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(-o.location+Vector((0,0,1))).to_track_quat('-Z','Y').to_euler()
light((0,-4,6),(.75,.85,1),1700,5);light((-4,2,4),(.2,.45,1),1600,3);light((4,2,4),(1,.25,.08),1800,3)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.lens=43
for f in range(1,193):
 t=(f-1)/24;cam.location=(1.1*sin(t*.4),-5.8+.35*sin(t*.8),2.6);cam.rotation_euler=(Vector((0,0,1.05))-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=False;s.render.resolution_x=640;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.fps=24;s.frame_start=1;s.frame_end=192;s.world.color=(.12,.12,.12);s.render.filepath='//frame_';s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath='out/fight.blend');bpy.ops.render.render(animation=True)
