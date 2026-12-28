"""Alat Blender bersama: bersihkan, bahan, mesh dari numpy, tumbuhan berulang, render dengan kedalaman."""
import bpy,math,numpy as np,sys,time
from mathutils import Vector
def bersih():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.use_denoising=True; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=2; c.transparent_max_bounces=6; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; s.render.threads_mode='FIXED'; s.render.threads=2; s.view_settings.view_transform='AgX'; s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; return s
def dunia(s,atas,bawah,kuat=1.):
    n=s.world.node_tree; N=n.nodes; N.clear(); o=N.new('ShaderNodeOutputWorld'); b=N.new('ShaderNodeBackground'); r=N.new('ShaderNodeValToRGB'); t=N.new('ShaderNodeTexCoord'); m=N.new('ShaderNodeSeparateXYZ'); n.links.new(t.outputs['Generated'],m.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.05; mr.inputs[2].default_value=.6; n.links.new(m.outputs[2],mr.inputs[0]); n.links.new(mr.outputs[0],r.inputs[0]); r.color_ramp.elements[0].color=(*bawah,1); r.color_ramp.elements[1].color=(*atas,1); n.links.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=kuat; n.links.new(b.outputs[0],o.inputs[0])
def bahan(nama,warna,kasar=.8,logam=0.,derau=0.,skala=6.,warna2=None,tembus=0.,atribut=None,bump=0.,regang=(1,1,1),pancar=None):
    m=bpy.data.materials.new(nama); m.use_nodes=True; n=m.node_tree; N=n.nodes; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*warna,1); b.inputs['Roughness'].default_value=kasar; b.inputs['Metallic'].default_value=logam
    if tembus: b.inputs['Transmission Weight'].default_value=tembus
    if pancar: b.inputs['Emission Color'].default_value=(*pancar[0],1); b.inputs['Emission Strength'].default_value=pancar[1]
    if atribut: a=N.new('ShaderNodeVertexColor'); a.layer_name=atribut; n.links.new(a.outputs[0],b.inputs['Base Color'])
    if derau or bump:
        c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=regang; n.links.new(c.outputs['Object'],mp.inputs[0]); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=skala; t.inputs['Detail'].default_value=6; n.links.new(mp.outputs[0],t.inputs['Vector'])
        if derau:
            x=N.new('ShaderNodeMix'); x.data_type='RGBA'; w2=warna2 or tuple(v*.45 for v in warna); x.inputs[6].default_value=(*warna,1); x.inputs[7].default_value=(*w2,1); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.38; r.inputs[2].default_value=.66; r.inputs[4].default_value=derau; n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],x.inputs[0]); 
            if atribut: n.links.new(a.outputs[0],x.inputs[6])
            n.links.new(x.outputs[2],b.inputs['Base Color'])
        if bump: q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; n.links.new(t.outputs[0],q.inputs['Height']); n.links.new(q.outputs[0],b.inputs['Normal'])
    return m
def mesh(nama,v,f,m=None,warna=None,halus=False):
    me=bpy.data.meshes.new(nama); me.from_pydata([tuple(map(float,q)) for q in v] if not isinstance(v,np.ndarray) else v.tolist(),[],f if isinstance(f,list) else f.tolist()); me.update()
    if warna is not None: a=me.color_attributes.new('w','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.ascontiguousarray(np.c_[warna,np.ones(len(warna))],np.float32).ravel())
    if halus: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    o=bpy.data.objects.new(nama,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    return o
def kisi(X,Y,Z): h,w=X.shape; i=np.arange(h*w).reshape(h,w); return np.c_[X.ravel(),Y.ravel(),Z.ravel()],np.c_[i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()]
def kotak(nama,x,y,z,a,b,c,m,rot=(0,0,0),bevel=0.):
    v=[(i*a/2,j*b/2,k*c/2) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=mesh(nama,v,f,m); o.location=(x,y,z); o.rotation_euler=rot
    if bevel: q=o.modifiers.new('b','BEVEL'); q.width=bevel; q.segments=3
    return o
def tabung(nama,p,q,r,m,r2=None,n=16):
    p,q=Vector(p),Vector(q); d=q-p; L=d.length; v=[];
    for z,R in((0,r),(L,r2 or r)): v+=[(R*math.cos(a*2*math.pi/n),R*math.sin(a*2*math.pi/n),z) for a in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]; o=mesh(nama,v,f,m,halus=False); o.location=p; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
def sebar(anak,titik,skala,benih=1,arah=True):
    """tumbuhan berulang lewat segitiga: anak dipasang di tiap segitiga, ukuran mengikuti luasnya"""
    r=np.random.default_rng(benih); n=len(titik); a=r.uniform(0,2*np.pi,n); s=np.asarray(skala)*.877; V=np.zeros((n,3,3))
    for k in range(3): V[:,k]=titik+np.c_[np.cos(a+k*2*np.pi/3)*s,np.sin(a+k*2*np.pi/3)*s,np.zeros(n)]
    o=mesh('sebar',V.reshape(-1,3),np.arange(3*n).reshape(-1,3)); o.instance_type='FACES'; o.use_instance_faces_scale=True; o.show_instancer_for_render=False; anak.parent=o; return o
def kamera(s,dari,ke,lensa=35): c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); o.location=dari; o.rotation_euler=(Vector(ke)-Vector(dari)).to_track_quat('-Z','Y').to_euler(); c.lens=lensa; c.clip_end=5000; s.camera=o; return o
def lampu(s,jenis,lok,ke,kuat,warna,besar=1.): l=bpy.data.lights.new('l',jenis); l.energy=kuat; l.color=warna; (setattr(l,'angle',besar) if jenis=='SUN' else setattr(l,'size',besar) if jenis=='AREA' else setattr(l,'shadow_soft_size',besar)); o=bpy.data.objects.new('l',l); s.collection.objects.link(o); o.location=lok; o.rotation_euler=(Vector(ke)-Vector(lok)).to_track_quat('-Z','Y').to_euler(); return o
def render(s,f,w,h,sampel=48,tembus=False,dalam=True):
    t=time.time(); s.render.resolution_x,s.render.resolution_y=w,h; s.render.resolution_percentage=100; s.cycles.samples=sampel; s.render.film_transparent=tembus; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_depth='8'; s.render.image_settings.color_mode='RGBA' if tembus else 'RGB'; s.render.filepath=f+'.png'; bpy.ops.render.render(write_still=True); print(f,round(time.time()-t),'dtk',flush=True)
def kedalaman(s,f,w,h):
    """peta jarak lewat bahan pancar: 1 sampel, tanpa denoise"""
    m=bpy.data.materials.new('z'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); e=n.nodes.new('ShaderNodeEmission'); c=n.nodes.new('ShaderNodeCameraData'); n.links.new(c.outputs[2],e.inputs[0]); n.links.new(e.outputs[0],o.inputs[0]); v=s.view_layers[0]; v.material_override=m; q=s.cycles.use_denoising; s.cycles.use_denoising=False; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_mode='RGB'; s.render.image_settings.color_depth='32'; s.render.resolution_x,s.render.resolution_y=w,h; s.cycles.samples=4; s.render.film_transparent=False; s.render.filepath=f+'_z.exr'; k=s.world.node_tree.nodes['Background'].inputs[1]; kk=k.default_value; k.default_value=0; bpy.ops.render.render(write_still=True); k.default_value=kk; v.material_override=None; s.cycles.use_denoising=q
