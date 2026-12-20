import bpy, math, random, sys, numpy as np, bmesh
from mathutils import Vector, Matrix

from manifold3d import Manifold, CrossSection
MM=0.001
random.seed(4)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.render.engine='CYCLES'; sc.cycles.device='CPU'
    sc.cycles.samples=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 96
    sc.cycles.use_denoising=True
    sc.cycles.max_bounces=24; sc.cycles.transmission_bounces=24; sc.cycles.glossy_bounces=8
    sc.cycles.transparent_max_bounces=32; sc.cycles.sample_clamp_indirect=4; sc.cycles.blur_glossy=1.0; sc.cycles.caustics_reflective=False
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=-0.6
    w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True
    bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(0.75,0.82,0.9,1); bg.inputs[1].default_value=0.6
    return sc

def mesh_obj(name,verts,faces,mat=None,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],[tuple(f) for f in faces]); me.update()
    if smooth:
        for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    if mat: o.data.materials.append(mat)
    return o

def manifold_obj(name,m,mat,smooth=True):
    me=m.to_mesh(); return mesh_obj(name,me.vert_properties[:,:3]*MM,me.tri_verts,mat,smooth)

def mat_petg():
    m=bpy.data.materials.new('PETG_Epoxid'); m.use_nodes=True; n=m.node_tree.nodes; b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(0.93,0.97,1.0,1)
    b.inputs['Transmission Weight'].default_value=1.0
    b.inputs['Roughness'].default_value=0.03
    b.inputs['IOR'].default_value=1.55
    # leichte Schichtlinien unter dem Epoxid
    tc=n.new('ShaderNodeTexCoord'); wv=n.new('ShaderNodeTexWave'); wv.wave_type='BANDS'; wv.bands_direction='Z'
    wv.inputs['Scale'].default_value=1100; bump=n.new('ShaderNodeBump'); bump.inputs['Strength'].default_value=0.006
    l=m.node_tree.links; l.new(tc.outputs['Object'],wv.inputs['Vector']); l.new(wv.outputs['Fac'],bump.inputs['Height']); l.new(bump.outputs['Normal'],b.inputs['Normal'])
    return m

def mat_simple(name,col,rough=0.5,sss=0.0,trans=0.0,ior=1.33):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough
    if trans: b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=ior
    if sss: b.inputs['Subsurface Weight'].default_value=sss
    return m

def mat_noise(name,c1,c2,scale=40,rough=0.8,bump=0.3):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=12
    cr=n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(*c1,1); cr.color_ramp.elements[1].color=(*c2,1)
    l.new(nz.outputs['Fac'],cr.inputs['Fac']); l.new(cr.outputs['Color'],b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; l.new(nz.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=rough
    return m

def mat_wood_floor():
    m=bpy.data.materials.new('Boden'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,40,1)
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=4; nz.inputs['Detail'].default_value=8; nz.inputs['Distortion'].default_value=0.6
    br=n.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1; br.inputs['Mortar Size'].default_value=0.003
    br.inputs['Brick Width'].default_value=1.2; br.inputs['Row Height'].default_value=0.14
    br.inputs['Color1'].default_value=(0.55,0.33,0.16,1); br.inputs['Color2'].default_value=(0.62,0.40,0.20,1); br.inputs['Mortar'].default_value=(0.25,0.14,0.07,1)
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=0.45
    cr=n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(0.7,0.7,0.7,1); cr.color_ramp.elements[1].color=(1,1,1,1)
    l.new(tc.outputs['Object'],mp.inputs['Vector']); l.new(mp.outputs['Vector'],nz.inputs['Vector']); l.new(nz.outputs['Fac'],cr.inputs['Fac'])
    mp2=n.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(1,1,1); l.new(tc.outputs['Object'],mp2.inputs['Vector']); l.new(mp2.outputs['Vector'],br.inputs['Vector'])
    l.new(br.outputs['Color'],mx.inputs[6]); l.new(cr.outputs['Color'],mx.inputs[7]); l.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=0.3
    return m

def profile(D,H,f,lip=0,band=6):
    R=D/2; p=[(0,0)]
    for k in range(11):
        a=-math.pi/2+k*(math.pi/2)/10; p.append((R-f+f*math.cos(a), f+f*math.sin(a)))
    p+= [(R,H-band-lip),(R+lip,H-band),(R+lip,H)] if lip else [(R,H)]
    return p+[(0,H)]
def hollow_pot(D,H,f,lip=0,wall=1.1,bottom=1.2):
    outer=Manifold.revolve(CrossSection([profile(D,H,f,lip)]),256)
    inner=Manifold.revolve(CrossSection([profile(D-2*wall,H,f-wall)]),256).translate((0,0,bottom))
    if lip:
        R=D/2-wall; inner+=Manifold.revolve(CrossSection([[(0,H-6-lip),(R,H-6-lip),(R+lip,H-6),(R+lip,H+1),(0,H+1)]]),256)
    return outer-inner

def fill(D,wall,z0,stones_top,water_top,moss_top,mats,x=0,y=0,stones=True,moss=True):
    r=D/2-wall-0.4
    objs=[]
    if stones:
        sv=[];sf=[]
        bm=bmesh.new()
        n=int((r*r*(stones_top-z0))/260)
        for i in range(n):
            s=random.uniform(5,9)*min(1.0,D/150)
            ang=random.uniform(0,2*math.pi); rad=math.sqrt(random.random())*(r-s*1.4)
            z=random.uniform(z0+s*0.6,stones_top-s*0.4)
            g=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=s*MM)
            mtx=Matrix.Translation(((x+rad*math.cos(ang))*MM,(y+rad*math.sin(ang))*MM,z*MM))@Matrix.Diagonal((random.uniform(.8,1.3),random.uniform(.8,1.2),random.uniform(.6,.9),1))@Matrix.Rotation(random.uniform(0,6),4,'Z')
            bmesh.ops.transform(bm,matrix=mtx,verts=g['verts'])
        me=bpy.data.meshes.new('steine'); bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth=True
        o=bpy.data.objects.new('steine',me); bpy.context.collection.objects.link(o); o.data.materials.append(mats['stein']); objs.append(o)
    if water_top:
        w=Manifold.cylinder(water_top-z0,r+0.3,r+0.3,128).translate((x,y,z0))
        objs.append(manifold_obj('wasser',w,mats['wasser']))
    if not moss: return objs
    # Moos: eigenes Gitter (Seite + gewölbte Oberseite), Verschiebung per Rauschen
    na,nz,nr=160,40,30; V=[];F=[]
    h=moss_top-stones_top
    for k in range(nz+1):
        z=stones_top+h*k/nz
        for i in range(na):
            a=2*math.pi*i/na; V.append([r*math.cos(a),r*math.sin(a),z])
    for k in range(1,nr+1):
        rr=r*(1-k/nr)
        for i in range(na):
            a=2*math.pi*i/na; V.append([rr*math.cos(a),rr*math.sin(a),moss_top+6*(1-(rr/r)**2)])
    rows=nz+1+nr
    for k in range(rows-1):
        for i in range(na):
            F.append((k*na+i,k*na+(i+1)%na,(k+1)*na+(i+1)%na,(k+1)*na+i))
    V=np.array(V); rng=np.random.default_rng(2)
    nrm=np.zeros_like(V); rad=np.hypot(V[:,0],V[:,1])+1e-6
    side=np.arange(len(V))<(nz+1)*na
    nrm[side,0]=V[side,0]/rad[side]; nrm[side,1]=V[side,1]/rad[side]; nrm[~side,2]=1
    d=np.zeros(len(V))
    for _ in range(30):
        f=rng.normal(size=3)*rng.uniform(0.1,1.4); ph=rng.uniform(0,6.3)
        d+=np.sin(V@f+ph)*rng.uniform(0.3,1.2)
    d+=rng.normal(size=len(V))*0.9
    amp=min(0.7,r/70)
    d[side]=-np.abs(d[side])
    V=V+nrm*d[:,None]*amp
    V[:,0]+=x; V[:,1]+=y
    o=mesh_obj('moos',V*MM,F,None)
    o.data.materials.append(mats['moos']); objs.append(o)
    return objs

def catmull(pts,n=12):
    P=[np.array(p) for p in pts]; out=[]
    for i in range(len(P)):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%len(P)],P[(i+2)%len(P)]
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(0.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return out
def leaf(name,L,W,mat,vein_mat=None,cup=0.10,arch=0.18):
    # Pfeilförmiges Alocasia-Blatt, Stielansatz im Ursprung, Spitze in +y
    ctrl=[(0,0.78*L),(0.22*W,0.55*L),(0.47*W,0.18*L),(0.50*W,-0.02*L),(0.42*W,-0.20*L),(0.25*W,-0.30*L),(0.10*W,-0.16*L),
          (0,-0.06*L),(-0.10*W,-0.16*L),(-0.25*W,-0.30*L),(-0.42*W,-0.20*L),(-0.50*W,-0.02*L),(-0.47*W,0.18*L),(-0.22*W,0.55*L)]
    ol=catmull(ctrl,10); nr=14; V=[(0,0,0)]; F=[]
    m=len(ol)
    for k in range(1,nr+1):
        f=k/nr
        for (x,y) in ol:
            X,Y=x*f,y*f
            Z=-cup*X*X/W*2 - arch*L*max(Y/L,0)**2 + 0.03*L*max(-Y/L,0)
            V.append((X*MM,Y*MM,Z*MM))
    for i in range(m): F.append((0,1+i,1+(i+1)%m))
    for k in range(nr-1):
        for i in range(m):
            a0=1+k*m+i; a1=1+k*m+(i+1)%m
            F.append((a0,a1,a1+m,a0+m))
    o=mesh_obj(name,V,F,mat)
    sol=o.modifiers.new('sol','SOLIDIFY'); sol.thickness=0.0006
    return o

def petiole_with_leaf(base,direction,height,length_out,leaf_L,leaf_W,mats,droop=25):
    # Blattstiel als Kurve
    cu=bpy.data.curves.new('stiel','CURVE'); cu.dimensions='3D'; cu.bevel_depth=leaf_W*0.035*MM; cu.bevel_resolution=3
    sp=cu.splines.new('BEZIER'); sp.bezier_points.add(1)
    d=Vector((math.cos(direction),math.sin(direction),0))
    p0=Vector(base)*MM; p1=p0+(d*length_out+Vector((0,0,height)))*MM
    sp.bezier_points[0].co=p0; sp.bezier_points[0].handle_left=p0-Vector((0,0,10*MM)); sp.bezier_points[0].handle_right=p0+(d*length_out*0.1+Vector((0,0,height*0.6)))*MM
    sp.bezier_points[1].co=p1; sp.bezier_points[1].handle_left=p1-(d*length_out*0.5+Vector((0,0,height*0.2)))*MM; sp.bezier_points[1].handle_right=p1+(d*20)*MM
    o=bpy.data.objects.new('stiel',cu); bpy.context.collection.objects.link(o); o.data.materials.append(mats['stiel'])
    lf=leaf('blatt',leaf_L,leaf_W,mats['blatt'],None)
    lf.rotation_euler=(math.radians(-droop),0,direction-math.pi/2)
    lf.location=p1
    return o,lf

def scene_common(cam_loc,cam_target,lens=50,floor='holz',mat=True,room=True):
    sc=bpy.context.scene
    if room:
        # Wohnraum statt Studio-Boden (scripts/blender/room.py)
        import room as R
        R.build_room(materials(),runner=mat)
        bpy.ops.object.camera_add(location=cam_loc); c=bpy.context.object; c.data.lens=lens
        c.rotation_euler=(Vector(cam_target)-Vector(cam_loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=c
        c.data.dof.use_dof=True; c.data.dof.focus_distance=(Vector(cam_target)-Vector(cam_loc)).length; c.data.dof.aperture_fstop=4.0
        return
    bpy.ops.mesh.primitive_plane_add(size=6,location=(0,0,0)); fl=bpy.context.object
    fl.data.materials.append(mat_wood_floor() if floor=='holz' else mat_simple('Matte',(0.03,0.03,0.035),0.8))
    if mat:
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0.05,0.05,0.002)); mt=bpy.context.object; mt.scale=(0.7,0.55,0.004)
        mt.data.materials.append(mat_noise('Matte',(0.015,0.015,0.018),(0.04,0.04,0.045),300,0.95,0.3))
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0.05,0.05,0.002)); ed=bpy.context.object; ed.scale=(0.706,0.556,0.0035)
        ed.data.materials.append(mat_simple('Kante',(0.9,0.25,0.02),0.6))
    bpy.ops.mesh.primitive_plane_add(size=6,location=(0,1.2,1.5),rotation=(math.radians(90),0,0)); wl=bpy.context.object
    wl.data.materials.append(mat_simple('Wand',(0.42,0.62,0.78),0.9))
    bpy.ops.object.light_add(type='SUN',location=(1,-1,3)); s=bpy.context.object; s.data.energy=2.6; s.data.angle=math.radians(4)
    s.rotation_euler=(math.radians(50),math.radians(10),math.radians(-35)); s.data.color=(1,0.93,0.82)
    bpy.ops.object.light_add(type='AREA',location=(-0.8,-0.9,0.9)); a=bpy.context.object; a.data.energy=120; a.data.size=1.2
    a.rotation_euler=(Vector((0,0,0.15))-a.location).to_track_quat('-Z','Y').to_euler()
    bpy.ops.object.camera_add(location=cam_loc); c=bpy.context.object; c.data.lens=lens
    c.rotation_euler=(Vector(cam_target)-Vector(cam_loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=c
    c.data.dof.use_dof=True; c.data.dof.focus_distance=(Vector(cam_target)-Vector(cam_loc)).length; c.data.dof.aperture_fstop=5.6

def leafmat():
    m=bpy.data.materials.new('Blatt'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sx.inputs[0])
    at=n.new('ShaderNodeMath'); at.operation='ARCTAN2'; l.new(sx.outputs[0],at.inputs[0]); l.new(sx.outputs[1],at.inputs[1])
    mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=9; l.new(at.outputs[0],mu.inputs[0])
    co=n.new('ShaderNodeMath'); co.operation='COSINE'; l.new(mu.outputs[0],co.inputs[0])
    gt=n.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=0.99; l.new(co.outputs[0],gt.inputs[0])
    ab=n.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; l.new(sx.outputs[0],ab.inputs[0])
    lt=n.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=0.0012; l.new(ab.outputs[0],lt.inputs[0])
    mx=n.new('ShaderNodeMath'); mx.operation='MAXIMUM'; l.new(gt.outputs[0],mx.inputs[0]); l.new(lt.outputs[0],mx.inputs[1])
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=40
    c1=n.new('ShaderNodeMix'); c1.data_type='RGBA'; c1.inputs[6].default_value=(0.010,0.035,0.016,1); c1.inputs[7].default_value=(0.03,0.07,0.035,1)
    l.new(nz.outputs['Fac'],c1.inputs[0])
    c2=n.new('ShaderNodeMix'); c2.data_type='RGBA'; c2.inputs[7].default_value=(0.22,0.32,0.20,1)
    l.new(mx.outputs[0],c2.inputs[0]); l.new(c1.outputs[2],c2.inputs[6]); l.new(c2.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=0.4; b.inputs['Specular IOR Level'].default_value=0.3
    return m
def materials():
    return dict(petg=mat_petg(), stein=mat_noise('Stein',(0.35,0.33,0.30),(0.62,0.6,0.56),120,0.6,0.2),
        wasser=mat_simple('Wasser',(0.9,0.97,1.0),0.02,trans=1.0,ior=1.33),
        moos=mat_noise('Moos',(0.12,0.17,0.04),(0.42,0.36,0.14),1800,0.95,1.5),
        blatt=leafmat(),
        stiel=mat_simple('Stiel',(0.18,0.30,0.08),0.4,sss=0.1),
        knolle=mat_noise('Knolle',(0.03,0.018,0.01),(0.11,0.065,0.03),70,0.85,1.2),
        holz=mat_noise('PLAwood',(0.38,0.24,0.12),(0.55,0.38,0.2),25,0.3,0.1),
        etikett=mat_simple('Etikett',(0.95,0.97,1.0),0.05,trans=0.9,ior=1.55))

def plant(cx,cy,z_moss,n,leaf_L,leaf_W,h,mats,seed=1):
    random.seed(seed)
    for i in range(n):
        dirn=i*2*math.pi/n+random.uniform(-0.3,0.3)+0.6
        hh=h*random.uniform(0.7,1.05)
        petiole_with_leaf((cx,cy,z_moss-5),dirn,hh,hh*random.uniform(0.35,0.55),leaf_L*random.uniform(0.85,1.05),leaf_W,mats,droop=random.uniform(25,45))

def render(path,res=(900,1100)):
    import time; t=time.time(); print('start render',flush=True)
    sc=bpy.context.scene; sc.render.resolution_x,sc.render.resolution_y=res; sc.render.resolution_percentage=100
    sc.render.filepath=path; sc.render.image_settings.file_format='PNG'
    bpy.ops.render.render(write_still=True); print('render s',time.time()-t,flush=True)

import trimesh
def stl_obj(path,mat,loc=(0,0,0),rot=(0,0,0)):
    t=trimesh.load(path); o=mesh_obj(path.split('/')[-1],t.vertices*MM,t.faces,mat,smooth=False)
    o.location=Vector(loc)*MM; o.rotation_euler=rot; return o
def knolle(x,y,z,s,mats,sprout=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=s*MM,location=(x*MM,y*MM,(z+s*0.6)*MM))
    o=bpy.context.object; o.scale=(1,0.85,0.75); o.rotation_euler=(random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,3))
    bpy.ops.object.shade_smooth(); o.data.materials.append(mats['knolle'])
    if sprout:
        petiole_with_leaf((x,y,z+s),random.uniform(0,6),sprout,sprout*0.15,sprout*0.55,sprout*0.35,mats,droop=35)
