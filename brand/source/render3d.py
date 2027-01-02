import bpy,sys,numpy as np
from mathutils import Vector
S=sys.argv[sys.argv.index('--')+1]+'/'
z=np.load(S+'relief.npz');a,b=z['a'].astype(float),z['b'].astype(float);h,w=a.shape
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES'
try:
    pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.get_devices()
    for v in pr.devices: v.use=v.type=='OPTIX'
    sc.cycles.device='GPU'
except Exception as e: print('cpu',e)
sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.render.resolution_x,sc.render.resolution_y=int(z['W']),int(z['H']);sc.view_settings.view_transform='Standard'
red=b>a;H=np.where(red,b*.80,a*.62);H=np.maximum(H,-14)/100
j,i=np.mgrid[0:h,0:w];co=np.stack([(i-w/2)/100,(h/2-j)/100,H],-1).reshape(-1,3).astype('f4')
k=np.arange(h*w).reshape(h,w);q=np.stack([k[1:,:-1],k[1:,1:],k[:-1,1:],k[:-1,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('L');me.vertices.add(len(co));me.vertices.foreach_set('co',co.ravel());me.loops.add(len(q)*4);me.loops.foreach_set('vertex_index',q.ravel().astype('i4'));me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(len(q))*4);me.update()
at=me.attributes.new('red','FLOAT','POINT');at.data.foreach_set('value',red.ravel().astype('f4'))
o=bpy.data.objects.new('L',me);sc.collection.objects.link(o)
m=bpy.data.materials.new('M');m.use_nodes=True;t=m.node_tree;N=t.nodes;B=N['Principled BSDF'];lk=t.links.new
r=N.new('ShaderNodeAttribute');r.attribute_name='red';mx=N.new('ShaderNodeMix');mx.data_type='RGBA'
mx.inputs[6].default_value=(.86,.80,.70,1);mx.inputs[7].default_value=(.80,.028,.010,1);lk(r.outputs['Fac'],mx.inputs[0]);lk(mx.outputs[2],B.inputs['Base Color'])
mt=N.new('ShaderNodeMath');mt.operation='MULTIPLY';mt.inputs[1].default_value=.45;lk(r.outputs['Fac'],mt.inputs[0]);lk(mt.outputs[0],B.inputs['Metallic'])
B.inputs['Roughness'].default_value=.42
e=N.new('ShaderNodeMix');e.data_type='RGBA';e.inputs[6].default_value=(0,0,0,1);e.inputs[7].default_value=(1,.05,.012,1);lk(r.outputs['Fac'],e.inputs[0]);lk(e.outputs[2],B.inputs['Emission Color']);B.inputs['Emission Strength'].default_value=.22
nt=N.new('ShaderNodeTexNoise');nt.inputs['Scale'].default_value=9;nt.inputs['Detail'].default_value=9;tc=N.new('ShaderNodeTexCoord');lk(tc.outputs['Object'],nt.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=.03;lk(nt.outputs['Fac'],bp.inputs['Height']);lk(bp.outputs[0],B.inputs['Normal'])
me.materials.append(m)
c=bpy.data.cameras.new('C');c.type='ORTHO';c.ortho_scale=max(w,h)/100;co=bpy.data.objects.new('C',c);sc.collection.objects.link(co);co.location=(0,0,20);sc.camera=co
for p,en,col in(((-7,8,5.5),2.3,(1,.95,.87)),((9,-2,4),.35,(.60,.68,1)),((2,-9,3),.45,(1,.45,.2)),((0,0,10),.2,(1,1,1))):
    l=bpy.data.lights.new('S','SUN');l.energy=en;l.color=col;l.angle=.1;s=bpy.data.objects.new('S',l);sc.collection.objects.link(s);s.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
sc.world=bpy.data.worlds.new('W');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.12,.11,.11,1)
sc.render.filepath=S+'raw3d.png';bpy.ops.render.render(write_still=True);print('OK')
