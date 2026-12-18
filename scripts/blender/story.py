import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
S=os.environ.get('SETDIR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models/set/'))
MS=os.environ.get('MOOSDIR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models/moosstab/'))
SHOT=sys.argv[-3]; OUT=sys.argv[-2]; SAMPLES=int(sys.argv[-1])

def mat_root():
    return mat_simple('Wurzel',(0.85,0.80,0.66),0.5,sss=0.3)
def root(p0,dirv,length,mat,thick=0.6,seed=0,clamp=None):
    rnd=random.Random(seed); pts=[Vector(p0)]; d=Vector(dirv).normalized()
    n=8
    for i in range(n):
        d=(d+Vector((rnd.uniform(-.35,.35),rnd.uniform(-.35,.35),rnd.uniform(-.25,.1)))).normalized()
        q=pts[-1]+d*length/n
        if clamp:
            cx,cy,R=clamp; v=Vector((q.x-cx,q.y-cy)); 
            if v.length>R: v=v.normalized()*R; q=Vector((cx+v.x,cy+v.y,q.z))
        pts.append(q)
    cu=bpy.data.curves.new('wurzel','CURVE'); cu.dimensions='3D'; cu.bevel_depth=thick*MM; cu.bevel_resolution=2
    sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
    for i,p in enumerate(pts): sp.points[i].co=(p.x*MM,p.y*MM,p.z*MM,1)
    sp.use_smooth=True
    o=bpy.data.objects.new('wurzel',cu); bpy.context.collection.objects.link(o); o.data.materials.append(mat); return o
def wall_roots(D,z0,z1,n,mat,seed=1,x=0,y=0):
    rnd=random.Random(seed); r=D/2-3
    for i in range(n):
        a=rnd.uniform(0,2*math.pi); z=rnd.uniform(z0,z1)
        p=(x+r*math.cos(a),y+r*math.sin(a),z)
        s=rnd.choice([-1,1]); root(p,(-math.sin(a)*s,math.cos(a)*s,-0.8),rnd.uniform(25,60)*min(1,D/110),mat,thick=rnd.uniform(0.4,0.8),seed=rnd.randint(0,9999),clamp=(x,y,r))

def box_scene(lid=True,stopfen=(0,1,2,3,4,5)):
    M=materials(); Mr=mat_root(); H=100
    manifold_obj('box',hollow_pot(150,H,4,wall=1.0),M['petg'],smooth=False)
    w=Manifold.cylinder(18,73.4,73.4,128).translate((0,0,1.2)); manifold_obj('wasser',w,M['wasser'])
    for i in range(6):
        a=2*math.pi*i/6+0.26; bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=6*MM,depth=0.025,location=(58*math.cos(a)*MM,58*math.sin(a)*MM,0.0137)); bpy.context.object.data.materials.append(M['petg'])
    stl_obj(S+'10_knollengitter_D148.stl',M['petg'],(0,0,26.2))
    g=stl_obj(S+'12_giessrohr_D17_H95.stl',M['petg']); tp=60.5; g.location=Vector((tp*math.cos(0.52),tp*math.sin(0.52),1.2))*MM
    random.seed(7)
    seats=[(0,0)]+[(40*math.cos(2*math.pi*i/6),40*math.sin(2*math.pi*i/6)) for i in range(6)]
    for k,(x,y) in enumerate(seats):
        s=random.uniform(14,17); knolle(x,y,30,s,M,sprout=[0,40,0,28,0,48,18][k])
        for j in range(3): root((x+random.uniform(-4,4),y+random.uniform(-4,4),31),(0,0,-1),random.uniform(15,28),Mr,seed=k*10+j)
    if lid:
        l=stl_obj(S+'02_deckel_knollenbox.stl',M['petg'],(0,0,H+2),(math.radians(180),0,0))
        for i in stopfen:
            a=2*math.pi*i/8; stl_obj(S+'05_stopfen_lueftung.stl',M['petg'],(45*math.cos(a),45*math.sin(a),H+3.4),(math.radians(180),0,0))
    return M

def becher_scene(x=0,leaves=1,lid=True,M=None):
    M=M or materials(); Mr=mat_root(); D,H=75,90; X=x
    manifold_obj('becher',hollow_pot(D,H,3,wall=1.0).translate((X,0,0)),M['petg'],smooth=False)
    fill(D,1.0,1.2,18,12,70,M,x=X)
    wall_roots(D,25,65,14,Mr,seed=3,x=X)
    knolle(X,0,66,13,M)
    plant(X,0,72,leaves,75,50,110,M,seed=21)
    if lid:
        stl_obj(S+'04_deckel_einzelbecher.stl',M['petg'],(X-95,10,12),(math.radians(180),0,0))
    return M

def big_scene(M=None,empty=False):
    M=M or materials(); Mr=mat_root(); D,H=180,220
    manifold_obj('topf',hollow_pot(D,H,6,lip=3),M['petg'],smooth=False)
    stl_obj(S+'07_moosstabfuss_D140_stab40.stl',M['petg'],(0,0,1.2))
    if empty:
        fill(D,1.1,1.2,22,0,22,M,moss=False)
    else:
        fill(D,1.1,1.2,40,30,175,M)
        wall_roots(D,50,170,30,Mr,seed=8)
    # Moosstab: Gitterrohr mit Moos
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=20.6*MM,depth=0.42,location=(0,0,0.0042+0.21))
    p=bpy.context.object; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.delete(type='ONLY_FACE') if False else None
    bpy.ops.object.mode_set(mode='OBJECT')
    bm=bmesh.new(); bm.from_mesh(p.data)
    caps=[f for f in bm.faces if len(f.verts)>4]; bmesh.ops.delete(bm,geom=caps,context='FACES_ONLY')
    bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)>0.1],cuts=40,use_grid_fill=False)
    bm.to_mesh(p.data); bm.free()
    wf=p.modifiers.new('wf','WIREFRAME'); wf.thickness=1.4*MM
    p.data.materials.append(mat_simple('Gitter',(0.92,0.92,0.88),0.5))
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=19.5*MM,depth=0.41,location=(0,0,0.0042+0.21)); mo=bpy.context.object; mo.data.materials.append(M['moos'])
    if not empty: plant(28,0,175,4,250,160,380,M,seed=3)
    return M

def cam(loc,target,lens=50,f=5.6):
    c=bpy.context.scene.camera; c.location=Vector(loc); c.data.lens=lens
    c.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    c.data.dof.focus_distance=(Vector(target)-Vector(loc)).length; c.data.dof.aperture_fstop=max(f,16)

reset(); bpy.context.scene.cycles.samples=SAMPLES
res=(1200,850)
if SHOT=='1a':
    box_scene(); scene_common((0.30,-0.42,0.26),(0,0,0.05),lens=45)
elif SHOT=='1b':  # Seitenansicht: Wasser, Füße, Gitter, Wurzeln
    box_scene(lid=False); scene_common((0.05,-0.26,0.035),(0,0,0.025),lens=55); cam((0.05,-0.26,0.035),(0,0,0.025),55,4)
elif SHOT=='1c':  # Deckel mit Stopfen von oben
    box_scene(stopfen=(0,2,3,5,6)); scene_common((0.08,-0.14,0.26),(0.0,0,0.102),lens=60); cam((0.08,-0.14,0.26),(0.0,0,0.102),60,4)
elif SHOT=='1d':  # Gießrohr
    box_scene(lid=False); scene_common((0.26,0.16,0.24),(0.04,0.02,0.06),lens=45); cam((0.26,0.16,0.24),(0.04,0.02,0.06),45,16)
elif SHOT=='1e':  # Gitter zusammengesteckt, neben der Box
    M=materials()
    for i in range(6):
        a=2*math.pi*i/6+0.26; stl_obj(S+'11_gitterfuss_25mm_6x.stl',M['petg'],(58*math.cos(a),58*math.sin(a),0))
    stl_obj(S+'10_knollengitter_D148.stl',M['petg'],(0,0,25))
    g=stl_obj(S+'12_giessrohr_D17_H95.stl',M['petg']); g.location=Vector((60.5*math.cos(0.52),60.5*math.sin(0.52),0))*MM
    scene_common((0.16,-0.30,0.12),(0,0,0.02),lens=45,mat=False); cam((0.16,-0.30,0.12),(0,0,0.02),45,5.6)
elif SHOT=='2a':
    becher_scene(); scene_common((0.20,-0.40,0.22),(-0.02,0,0.09),lens=40)
elif SHOT=='2b':  # Wurzeln an der Becherwand
    becher_scene(lid=False); scene_common((0.02,-0.15,0.05),(0,-0.035,0.045),lens=60); cam((0.02,-0.15,0.05),(0,-0.035,0.045),60,16)
elif SHOT=='3a':  # Umtopfen: Ballen über dem Zwischentopf
    M=materials(); Mr=mat_root()
    manifold_obj('zt',hollow_pot(110,120,4).translate((0,0,0)),M['petg'],smooth=False)
    fill(110,1.0,1.2,26,18,40,M)   # Steine + etwas Moos unten vorbereitet
    # Ballen schwebend (aus dem Becher gezogen)
    fill(75,1.0,150,150,0,200,M)   # Moosballen
    for i in range(22): root((random.uniform(-30,30),random.uniform(-30,30),random.uniform(150,195)),(random.uniform(-1,1),random.uniform(-1,1),-1),random.uniform(20,45),Mr,seed=i)
    knolle(0,0,198,13,M); plant(0,0,204,2,100,65,150,M,seed=21)
    manifold_obj('becher_leer',hollow_pot(75,90,3,wall=1.0).translate((-140,40,0)),M['petg'],smooth=False)
    scene_common((0.22,-0.70,0.36),(-0.03,0,0.15),lens=38)
elif SHOT=='3b':
    M=materials(); Mr=mat_root()
    manifold_obj('zt',hollow_pot(110,120,4),M['petg'],smooth=False); fill(110,1.0,1.2,26,18,98,M)
    wall_roots(110,30,95,20,Mr,seed=5); knolle(0,0,95,13,M); plant(0,0,100,3,130,85,210,M,seed=12)
    stl_obj(S+'08_steckeetikett.stl',M['etikett'],(-30,-25,45),(math.radians(90),0,math.radians(15)))
    scene_common((0.22,-0.62,0.30),(0,0,0.15),lens=38)
elif SHOT=='4a':
    big_scene(); scene_common((0.55,-1.2,0.55),(0,0,0.26),lens=35)
elif SHOT=='4b':  # Stabfuß beim Befüllen
    big_scene(empty=True); scene_common((0.25,-0.45,0.40),(0,0,0.07),lens=40); cam((0.25,-0.45,0.40),(0,0,0.07),40,8)
elif SHOT=='5a':  # Totholz-Moosstab (kurz) im Topf Ø140
    M=materials(); Mr=mat_root(); W=MS
    holz=mat_noise('Totholz',(0.06,0.035,0.018),(0.24,0.15,0.075),60,0.75,0.25)
    manifold_obj('topf',hollow_pot(140,130,5,lip=3),M['petg'],smooth=False)
    stl_obj(W+'19_moosstabfuss_D110_stab40.stl',M['petg'],(0,0,1.2))
    stl_obj(W+'16_moosstab_kopfstueck_kurz_PLAwood.stl',holz,(0,0,4.2),(0,0,math.radians(150)))
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=19.8*MM,depth=0.14,location=(0,0,0.115)); bpy.context.object.data.materials.append(M['moos'])
    fill(140,1.1,1.2,30,22,95,M)
    wall_roots(140,35,100,22,Mr,seed=11)
    rnd=random.Random(5)
    for i in range(9):   # Luftwurzeln klettern am Stamm hoch und in die Öffnungen
        a=rnd.uniform(0,2*math.pi); z=rnd.uniform(110,165)
        root((27*math.cos(a),27*math.sin(a),z),(-math.sin(a)*0.4,math.cos(a)*0.4,-1),rnd.uniform(20,40),Mr,thick=0.7,seed=40+i)
    plant(38,25,95,4,120,80,200,M,seed=12)
    scene_common((0.16,-0.55,0.26),(0,0,0.13),lens=42); cam((0.16,-0.55,0.26),(0,0,0.13),42,8)
elif SHOT=='5b':  # Baukasten: Fuß + Verlängerung + Kopfstück
    M=materials(); W=MS
    holz=mat_noise('Totholz',(0.06,0.035,0.018),(0.24,0.15,0.075),60,0.75,0.25)
    stl_obj(S+'07_moosstabfuss_D140_stab40.stl',M['petg'],(60,40,0))
    stl_obj(W+'18_moosstab_verlaengerung_PLAwood.stl',holz,(60,40,3))
    stl_obj(W+'17_moosstab_kopfstueck_lang_PLAwood.stl',holz,(60,40,3+195))
    stl_obj(W+'19_moosstabfuss_D110_stab40.stl',M['petg'],(-80,-10,0))
    stl_obj(W+'16_moosstab_kopfstueck_kurz_PLAwood.stl',holz,(-80,-10,3))
    for (x,y,z0,h) in ((60,40,45,400),(-80,-10,45,140)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=19.8*MM,depth=h*MM,location=(x*MM,y*MM,(z0+h/2)*MM)); bpy.context.object.data.materials.append(M['moos'])
    scene_common((0.05,-0.85,0.40),(-0.01,0,0.21),lens=50); cam((0.05,-0.85,0.40),(-0.01,0,0.21),50,8)
    res=(900,1100)
render(OUT,res=res)
