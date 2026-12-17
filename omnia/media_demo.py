import subprocess,sys
from pathlib import Path
from parallel_graph import run
def main(root):
    root=Path(root).resolve(); root.mkdir(parents=True,exist_ok=True)
    def cmd(*args): subprocess.run(args,cwd=root,check=True,timeout=300)
    def animation():
        script=root/"animate.py"
        script.write_text("""import bpy,sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cube_add()
o=bpy.context.object
for f,x in [(1,-1),(12,1),(24,-1)]:
 o.location.x=x
 o.keyframe_insert(data_path='location',frame=f)
bpy.context.scene.frame_end=24
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
""")
        cmd("blender","-b","--python-exit-code","1","--python",str(script),"--",str(root/"animation.blend"))
    def voice(): cmd("espeak-ng","-v","fr","-w","voice.wav","Bonjour. OMNIA teste sa chaîne de production.")
    def video():
        cmd("ffmpeg","-y","-f","lavfi","-i","testsrc2=size=640x360:rate=24","-i","voice.wav","-t","3","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","demo.mp4")
        cmd("ffmpeg","-v","error","-xerror","-i","demo.mp4","-f","null","-")
    def game():
        (root/"project.godot").write_text('config_version=5\n[application]\nconfig/name="OMNIA Demo"\n')
        (root/"game.gd").write_text('extends SceneTree\nfunc _initialize():\n\tvar position = Vector2(0,0)\n\tposition += Vector2(3,4)\n\tassert(position.length() == 5)\n\tquit(0)\n')
        cmd("godot","--headless","--path",str(root),"--script","game.gd")
    tasks={"animation":([],animation,["animation.blend"]),"voice":([],voice,["voice.wav"]),"video":(["voice"],video,["demo.mp4"]),"game":([],game,["project.godot","game.gd"])}
    print("EXECUTED",run(root,"media-v1",tasks,2))
    assert not run(root,"media-v1",tasks,2)
if __name__=="__main__": main(sys.argv[1])
