"""Run with Blender -b -t 6 --python-exit-code 1 -P product.py -- OUTPUT [width] [frames]"""
import bpy as b, sys, math
from pathlib import Path
from mathutils import Vector
args=sys.argv[sys.argv.index("--")+1:]
out=Path(args[0]).resolve()
w=int(args[1]) if len(args)>1 else 360
n=int(args[2]) if len(args)>2 else 60
out.mkdir(parents=True,exist_ok=False)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=4 if w<720 else 32
s.cycles.use_denoising=True
s.cycles.max_bounces=3
s.render.resolution_x=w
s.render.resolution_y=round(w*16/9/2)*2
s.render.resolution_percentage=100
s.render.fps=30
s.frame_end=n
s.world=b.data.worlds.new('Studio')
s.world.color=(.15,.22,.28)
def mat(name,c,m=0,r=.28):
    a=b.data.materials.new(name)
    a.use_nodes=True
    p=a.node_tree.nodes.get('Principled BSDF')
    for k,v in [('Base Color',(*c,1)),('Metallic',m),('Roughness',r)]:p.inputs[k].default_value=v
    return a
jade=mat('Jade',(.008,.21,.19),.38)
gold=mat('Champagne',(.95,.62,.27),.82)
black=mat('Ink',(.012,.027,.039),.35)
white=mat('Ivory',(.96,.93,.75))
bg=mat('Lagoon',(.026,.092,.12),0,.55)
b.ops.object.empty_add()
rig=b.context.object
def lathe(profile,material,parent=True):
    N=96
    vs=[(r*math.cos(i*math.tau/N),r*math.sin(i*math.tau/N),z) for r,z in profile for i in range(N)]
    faces=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(profile)-1) for i in range(N)]
    mesh=b.data.meshes.new(material.name)
    mesh.from_pydata(vs,[],faces)
    o=b.data.objects.new(material.name,mesh)
    s.collection.objects.link(o)
    for p in mesh.polygons:p.use_smooth=True
    mesh.materials.append(material)
    if parent:o.parent=rig
def drum(r,z,h,a,parent=True):
    d=min(h*.2,.024)
    lathe([(0,z),(r-d,z),(r,z+d),(r,z+h-d),(r-d,z+h),(0,z+h)],a,parent)
lathe([(0,0),(.62,0),(.69,.03),(.72,.1),(.72,2.1),(.71,2.19),(.66,2.26),(.53,2.32),(.39,2.35),(.36,2.4),(0,2.4)],jade)
drum(.39,2.37,.14,gold)
drum(.43,2.51,.85,black)
drum(.432,3.23,.025,gold)
drum(.721,.28,.012,gold)
drum(1.46,-.34,.34,black,False)
drum(1.462,-.09,.018,gold,False)
drum(200,-.55,.21,bg,False)
for text,size,z,a in [('A U R A',.235,1.52,white),('N  /  0 1',.115,1.2,gold),('STUDIO',.09,.57,white)]:
    b.ops.object.text_add()
    obj=b.context.object
    obj.data.body=text
    obj.data.align_x=obj.data.align_y='CENTER'
    obj.data.size=size
    obj.data.materials.append(a)
    b.ops.object.convert(target='MESH')
    obj=b.context.object
    for v in obj.data.vertices:
        x,y,_=v.co
        v.co=(.724*math.sin(x/.724),-.724*math.cos(x/.724),z+y)
    obj.parent=rig
def aim(o,z=1.5):o.rotation_euler=(Vector((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,color,size in [((-4,-3,5),550,(1,.86,.67),3),((2,2,4),720,(.38,.9,1),2),((3,-4,3),220,(1,1,1),4)]:
    b.ops.object.light_add(type='AREA',location=pos)
    o=b.context.object
    aim(o)
    o.data.energy=power
    o.data.color=color
    o.data.shape='RECTANGLE'
    o.data.size=size*.38
    o.data.size_y=size*1.6
b.ops.object.camera_add(location=(0,-9,4.6))
s.camera=b.context.object
s.camera.data.lens=64
aim(s.camera)
for f,angle in [(1,-1.45),(n//2,0),(n,.7)]:
    rig.rotation_euler.z=angle
    rig.keyframe_insert(data_path='rotation_euler',frame=f)
s.render.filepath=str(out/'frame_')
s.render.image_settings.file_format='PNG'
s.frame_set(n//2)
b.ops.wm.save_as_mainfile(filepath=str(out/'product.blend'))
if '--preview' in args:
    for f in (1,n//2,n):
        s.frame_set(f)
        s.render.filepath=str(out/f'frame_{f:04}.png')
        b.ops.render.render(write_still=True)
else:b.ops.render.render(animation=True)
