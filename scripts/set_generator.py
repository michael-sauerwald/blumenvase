"""Set-Teile 01-15, Töpfe Ø140/Ø180 und Versteifungs-Varianten.

Gefäße sind Vollkörper: Der Slicer macht im Vasenmodus daraus eine Wand.
Welche Datei mit welchen Maßen entsteht, steht in den save(...)-Zeilen am Ende.
Kein import möglich, das Skript schreibt beim Laden sofort Dateien.

Aufruf: python set_generator.py SET_ORDNER [TOEPFE_ORDNER [VARIANTEN_ORDNER]]
"""
import math, sys
import numpy as np, trimesh, manifold3d
from manifold3d import Manifold, CrossSection
OUT=sys.argv[1]; SEG=180
def save(m,name):
    me=m.to_mesh(); t=trimesh.Trimesh(me.vert_properties[:,:3],me.tri_verts)
    t.export(f"{OUT}/{name}.stl"); b=t.bounds
    print(name, 'Maße mm:', np.round(b[1]-b[0],1), 'watertight', t.is_watertight)
def pot(D,H,f,lip=0,band=6):
    R=D/2; p=[(0,0)]
    for k in range(11):
        a=-math.pi/2+k*(math.pi/2)/10; p.append((R-f+f*math.cos(a), f+f*math.sin(a)))
    if lip: p+=[(R,H-band-lip),(R+lip,H-band),(R+lip,H)]
    else: p+=[(R,H)]
    p+=[(0,H)]
    return Manifold.revolve(CrossSection([p]),SEG)
def cyl(h,r,r2=None): return Manifold.cylinder(h,r,r if r2 is None else r2,SEG)
def pot_grip(D,H,f,lip=0,band=6,grip_h=None,amp=0.5,pitch=2.0,fade=2.5):
    """Vasen-Topf mit geriffelter Griffzone (Milchglas-Optik) unten.
    Rippen gehen nach innen, der Außendurchmesser bleibt gleich."""
    R=D/2; grip_h=grip_h or min(30.0,0.2*H)
    prof=[(0.0,0.0)]
    for k in range(11):
        a=-math.pi/2+k*(math.pi/2)/10; prof.append((R-f+f*math.cos(a), f+f*math.sin(a)))
    z0=f; z1=f+grip_h
    zs=np.linspace(z0,z1+fade,int((grip_h+fade)/0.5)+1)[1:]
    prof+=[(R,z) for z in zs]
    if lip: prof+=[(R,H-band-lip),(R+lip,H-band),(R+lip,H)]
    else: prof+=[(R,H)]
    prof+=[(0.0,H)]
    N=int(round(math.pi*D/pitch)); seg=N*4
    th=np.arange(seg)*2*math.pi/seg; mod=0.5+0.5*np.cos(N*th)
    def w(z):
        if z<=z0 or z>=z1+fade: return 0.0
        if z<=z1: return 1.0
        return 0.5+0.5*math.cos(math.pi*(z-z1)/fade)
    V=[(0.0,0.0,0.0)]; rings=[]
    for (r,z) in prof[1:-1]:
        rr=r-amp*w(z)*mod
        idx=len(V); V+=list(zip(rr*np.cos(th),rr*np.sin(th),np.full(seg,z))); rings.append(idx)
    top=len(V); V.append((0.0,0.0,H))
    F=[]
    r0=rings[0]
    for j in range(seg): F.append((0,r0+(j+1)%seg,r0+j))
    for a,b in zip(rings,rings[1:]):
        for j in range(seg):
            j1=(j+1)%seg; F+= [(a+j,a+j1,b+j1),(a+j,b+j1,b+j)]
    rl=rings[-1]
    for j in range(seg): F.append((top,rl+j,rl+(j+1)%seg))
    me=manifold3d.Mesh(vert_properties=np.array(V,dtype=np.float32),tri_verts=np.array(F,dtype=np.uint32))
    m=Manifold(me)
    if m.volume()<0 or m.status()!=manifold3d.Error.NoError: raise RuntimeError(m.status())
    return m

def pot_shaped(D,H,f,lip=0,band=6,seg=480,rmod=None,zextra=()):
    """Vasen-Topf aus Profil mit frei modulierbarem Radius rmod(r,z,theta)->r."""
    R=D/2; prof=[]
    for k in range(11):
        a=-math.pi/2+k*(math.pi/2)/10; prof.append((R-f+f*math.cos(a), f+f*math.sin(a)))
    zs=sorted(set([z for z in zextra if f<z<H-band-lip-1]))
    prof+=[(R,z) for z in zs]
    if lip: prof+=[(R,H-band-lip),(R+lip,H-band),(R+lip,H)]
    else: prof+=[(R,H)]
    th=np.arange(seg)*2*math.pi/seg
    V=[(0.0,0.0,0.0)]; rings=[]
    for (r,z) in prof:
        rr=np.array([rmod(r,z,t) if rmod else r for t in th])
        rings.append(len(V)); V+=list(zip(rr*np.cos(th),rr*np.sin(th),np.full(seg,z)))
    top=len(V); V.append((0.0,0.0,H)); F=[]
    for j in range(seg): F.append((0,rings[0]+(j+1)%seg,rings[0]+j))
    for a,b in zip(rings,rings[1:]):
        for j in range(seg):
            j1=(j+1)%seg; F+=[(a+j,a+j1,b+j1),(a+j,b+j1,b+j)]
    for j in range(seg): F.append((top,rings[-1]+j,rings[-1]+(j+1)%seg))
    m=Manifold(manifold3d.Mesh(vert_properties=np.array(V,dtype=np.float32),tri_verts=np.array(F,dtype=np.uint32)))
    if m.status()!=manifold3d.Error.NoError: raise RuntimeError(m.status())
    return m
def topf_sicken(D,H,f,lip=3,n=3,depth=3.0,width=10.0):
    R=D/2; zc=[H*(i+1)/(n+1) for i in range(n)]
    def mod(r,z,t):
        d=sum(depth*0.5*(1+math.cos(math.pi*(z-c)/(width/2))) for c in zc if abs(z-c)<width/2)
        return r-d if r>=R-0.01 else r
    zx=[c+k*width/16 for c in zc for k in range(-8,9)]
    return pot_shaped(D,H,f,lip,seg=360,rmod=mod,zextra=zx)
def topf_vieleck(D,H,f,lip=3,n=12):
    sec=2*math.pi/n
    def mod(r,z,t):
        a=(t%sec)-sec/2; return r*math.cos(sec/2)/math.cos(a)
    return pot_shaped(D,H,f,lip,seg=n*40,rmod=mod)
def topf_kanneluren(D,H,f,lip=3,n=24,depth=4.0,fade=8.0):
    R=D/2; z0=f+2; z1=H-6-lip-4
    def w(z):
        if z<=z0 or z>=z1: return 0.0
        if z<z0+fade: return 0.5-0.5*math.cos(math.pi*(z-z0)/fade)
        if z>z1-fade: return 0.5-0.5*math.cos(math.pi*(z1-z)/fade)
        return 1.0
    def mod(r,z,t):
        return r-depth*w(z)*(0.5-0.5*math.cos(n*t)) if r>=R-0.01 else r
    zx=[z0+k for k in range(0,int(fade)+1)]+[z1-k for k in range(0,int(fade)+1)]
    return pot_shaped(D,H,f,lip,seg=n*24,rmod=mod,zextra=zx)

def innenring(D_pot, wall=1.1, h=8.0, t=2.5, clr=0.3, chamfer=1.5):
    """Separater Versteifungsring, wird innen eingeklebt. Außen bleibt der Topf glatt."""
    ro=D_pot/2-wall-clr; ri=ro-t
    m=cyl(h,ro)-cyl(h+2,ri).translate((0,0,-1))
    # Fasen innen oben/unten: kein Wasser-/Schmutzfang, sanfter Übergang
    m-=Manifold.cylinder(chamfer+0.01,ri+chamfer,ri,SEG).translate((0,0,-0.005))
    m-=Manifold.cylinder(chamfer+0.01,ri,ri+chamfer,SEG).translate((0,0,h-chamfer))
    return m

def lid(D, holes, wall=1.0, clr=0.5, top=2.0, skirt=10, sk=1.6, hole_d=5.0):
    ri=D/2+clr; ro=ri+sk
    m=cyl(top+skirt,ro)-cyl(skirt,ri)   # printed upside down: skirt points up when flipped
    rr=(D/2)*0.6
    for i in range(holes):
        a=2*math.pi*i/holes
        m-=cyl(top+skirt+2,hole_d/2).translate((rr*math.cos(a),rr*math.sin(a),-1))
    # umdrehen: Deckplatte liegt auf dem Druckbett, Rand zeigt nach oben
    return m.mirror((0,0,1)).translate((0,0,top+skirt))
def plug(hole_d=5.0):
    return cyl(1.4,4.5)+cyl(3.0,hole_d/2-0.15,hole_d/2+0.05).translate((0,0,1.4))
def stabfuss(plate_d, pole_d, h=45, wall=2.5):
    m=cyl(3,plate_d/2)
    for i in range(8):
        a=2*math.pi*i/8; r=plate_d*0.33
        m-=cyl(5,9).translate((r*math.cos(a),r*math.sin(a),-1))
    ri=pole_d/2+0.6
    m+=cyl(h,ri+wall)-cyl(h+2,ri).translate((0,0,3))
    for i in range(4):
        a=90*i
        g=Manifold.cube((plate_d*0.32,wall,h*0.6)).translate((ri,-wall/2,0))
        m+=g.rotate((0,0,a))
    return m-cyl(h+2,ri).translate((0,0,3))
def etikett(L=120,W=14,T=1.6,head=(40,22)):
    hw,hh=head
    p=[(-W/2,0),(0,-12),(W/2,0),(W/2,L),(hw/2,L),(hw/2,L+hh),(-hw/2,L+hh),(-hw/2,L),(-W/2,L)]
    p=[(x,y) for x,y in p[::-1]] if CrossSection([p]).area()<0 else p
    return Manifold.extrude(CrossSection([p]),T)
def ast(pts):
    # pts: (x,y,r) Knoten; flach liegend, Unterseite abgeschnitten
    m=Manifold()
    for (x1,y1,r1),(x2,y2,r2) in zip(pts,pts[1:]):
        m+=Manifold.batch_hull([Manifold.sphere(r1,24).translate((x1,y1,0)),Manifold.sphere(r2,24).translate((x2,y2,0))])
    return m
def blattstuetze():
    main=[(0,0,2.0),(0,-15,4.5),(3,60,5.0),(-2,130,4.5),(2,190,4.0),(0,230,3.6)]
    a1=[(0,230,3.6),(-14,262,2.8),(-22,285,2.0)]
    a2=[(0,230,3.6),(13,258,2.8),(24,278,2.0)]
    m=ast(main)+ast(a1)+ast(a2)+ast([(-2,130,4.5),(-14,150,2.2)])
    m=m.trim_by_plane((0,0,1),-1.8)  # flache Unterseite
    return m.translate((0,0,1.8)).scale((1,0.8,1))  # passt gerade aufs A1-Bett
def knollengitter(D_in=148, t=2.5, pitch=9.0, hole=6.0, seats=7, seat_id=32, seat_h=6, leg_r=58, legs=6, peg=6.0, tube_d=17):
    R=D_in/2-1.0
    plate=cyl(t,R)
    # Lochraster
    n=int(R/pitch)+1
    holes=[]
    seat_pos=[(0,0)]+[(40*math.cos(2*math.pi*i/(seats-1)),40*math.sin(2*math.pi*i/(seats-1))) for i in range(seats-1)]
    leg_pos=[(leg_r*math.cos(2*math.pi*i/legs+0.26),leg_r*math.sin(2*math.pi*i/legs+0.26)) for i in range(legs)]
    tube_pos=(R-tube_d/2-3,0) ; tube_pos=(tube_pos[0]*math.cos(0.26*2),tube_pos[0]*math.sin(0.26*2))
    keep=[(p,peg/2+4) for p in leg_pos]+[(tube_pos,tube_d/2+3)]
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            x,y=i*pitch,j*pitch
            if math.hypot(x,y)>R-6: continue
            if any(math.hypot(x-px,y-py)<rr+hole/2 for (px,py),rr in keep): continue
            holes.append(Manifold.cube((hole,hole,t+2),True).translate((x,y,t/2)))
    plate-=Manifold.batch_boolean(holes,manifold3d.OpType.Add) if False else sum(holes[1:],holes[0])
    for (x,y) in seat_pos:   # Ringe als Knollenmulden, offen für Drainage
        plate+=(cyl(seat_h,seat_id/2+1.6,seat_id/2+1.6)-cyl(seat_h+1,seat_id/2)).translate((x,y,t))
    for (x,y) in leg_pos: plate-=cyl(t+2,peg/2+0.15).translate((x,y,-1))
    plate-=cyl(t+2,tube_d/2+0.3).translate((tube_pos[0],tube_pos[1],-1))
    # Griffnasen
    for a in (0.0+math.pi/2, math.pi*1.5):
        plate+=(cyl(t,6)).translate((R*0.0+ (R-8)*math.cos(a),(R-8)*math.sin(a),0))+Manifold.cube((4,16,12),True).rotate((0,0,math.degrees(a))).translate(((R-10)*math.cos(a),(R-10)*math.sin(a),t+6))
    return plate
def gitterfuss(h=25, peg=6.0, d=12):
    return cyl(h,d/2)+cyl(t_peg:=2.4,peg/2-0.1).translate((0,0,h))
def giessrohr(h=95, d=17, wall=1.6):
    return cyl(h,d/2-0.3)-cyl(h+2,d/2-0.3-wall).translate((0,0,-1))-Manifold.cube((6,30,10),True).translate((0,0,4))

# --- Größter Topf + Stabilisierung (separat aufrufbar) ---
def sockel(D_pot=240, h=40, wall=5.0, floor=3.0, clr=0.4, grip_w=70, grip_h=16, grip_d=3.0):
    ri=D_pot/2+clr; ro=ri+wall
    m=cyl(h,ro)-cyl(h,ri).translate((0,0,floor))
    m-=Manifold.cylinder(3.01, ri, ri+1.5, SEG).translate((0,0,h-3))  # Fase oben zum Einsetzen
    for a in (0,180):  # Griffmulden aussen
        g=Manifold.cube((grip_d*2,grip_w,grip_h),True).translate((ro,0,h*0.55)).rotate((0,0,a))
        m-=g
    return m
def randring(D_pot=240, h=10, wall=4.0, clr=0.4):
    ri=D_pot/2+clr; return cyl(h,ri+wall)-cyl(h+2,ri).translate((0,0,-1))

save(pot(150,100,4),'01_knollenbox_D150_H100_vase')
save(lid(150,8),'02_deckel_knollenbox')
save(topf_sicken(75,90,3,lip=0,n=1,depth=1.5,width=6),'03_einzelbecher_D75_H90_vase')
save(lid(75,4),'04_deckel_einzelbecher')
save(plug(),'05_stopfen_lueftung')
save(topf_sicken(110,120,4,lip=0,n=2,depth=2.0,width=8),'06_zwischentopf_D110_H120_vase')
save(stabfuss(140,40),'07_moosstabfuss_D140_stab40')
save(etikett(),'08_steckeetikett')
save(blattstuetze(),'09_blattstuetze_ast_PLAwood')
save(knollengitter(),'10_knollengitter_D148')
save(gitterfuss(),'11_gitterfuss_25mm_6x')
save(giessrohr(),'12_giessrohr_D17_H95')
save(topf_sicken(240,240,7,lip=3,n=3,depth=3.5,width=12),'13_topf_D240_H240_vase')
save(sockel(),'14_sockel_D240_PLAwood')
save(randring(),'15_randring_D240')

# Töpfe Ø140 / Ø180 (Ordner models/toepfe), Ausgabe: zweites Argument
if len(sys.argv)>2:
    OUT=sys.argv[2]
    save(topf_sicken(140,130,5,lip=0,n=2,depth=2.5,width=8),'topf_D140_H130')
    save(topf_sicken(180,220,6),'topf_D180_H220')

# Alternativen (Ordner models/varianten), Ausgabe: drittes Argument
if len(sys.argv)>3:
    OUT=sys.argv[3]
    save(topf_vieleck(180,220,6),'topf_D180_H220_12eck')
    save(topf_kanneluren(180,220,6),'topf_D180_H220_kanneluren')
    save(innenring(180),'innenring_D180_3x')
    save(innenring(240,t=3.0,h=10),'innenring_D240_3x')
