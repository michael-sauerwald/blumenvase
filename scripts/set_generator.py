import math, sys
import numpy as np, trimesh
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
save(pot(150,70,4),'01_knollenbox_D150_H70_vase')
save(lid(150,8),'02_deckel_knollenbox')
save(pot(75,90,3),'03_einzelbecher_D75_H90_vase')
save(lid(75,4),'04_deckel_einzelbecher')
save(plug(),'05_stopfen_lueftung')
save(pot(110,120,4),'06_zwischentopf_D110_H120_vase')
save(stabfuss(140,40),'07_moosstabfuss_D140_stab40')
save(etikett(),'08_steckeetikett')
save(blattstuetze(),'09_blattstuetze_ast_PLAwood')
