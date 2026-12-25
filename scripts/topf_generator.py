"""Einfacher glatter Topf (Vollkörper für den Vasenmodus), ohne Sicken.

Aufruf: python topf_generator.py DURCHMESSER HOEHE BODENRADIUS AUSGABE.stl
Der Testzylinder in models/toepfe entsteht mit: 60 50 3
Die Töpfe Ø140 und Ø180 mit Sicken kommen aus set_generator.py.
"""
import numpy as np, struct, sys, math
def revolve(profile, n=360):
    # profile: list of (r,z) from axis bottom to axis top; first and last r==0
    tris=[]
    ang=np.linspace(0,2*np.pi,n,endpoint=False)
    def p(r,z,a): return (r*math.cos(a), r*math.sin(a), z)
    for i in range(len(profile)-1):
        (r1,z1),(r2,z2)=profile[i],profile[i+1]
        for j in range(n):
            a0,a1=ang[j],ang[(j+1)%n]
            A,B,C,D=p(r1,z1,a0),p(r1,z1,a1),p(r2,z2,a1),p(r2,z2,a0)
            if r1>0: tris.append((A,B,C))
            if r2>0: tris.append((A,C,D))
    return tris
def write_stl(path,tris):
    with open(path,'wb') as f:
        f.write(b'\0'*80); f.write(struct.pack('<I',len(tris)))
        for t in tris:
            v=np.array(t); nrm=np.cross(v[1]-v[0],v[2]-v[0]); l=np.linalg.norm(nrm)
            nrm=nrm/l if l else nrm
            f.write(struct.pack('<12fH',*nrm,*v[0],*v[1],*v[2],0))
def pot(D,H,fillet):
    R=D/2; prof=[(0,0)]
    for k in range(0,11):
        t=-math.pi/2+k*(math.pi/2)/10
        prof.append((R-fillet+fillet*math.cos(t), fillet+fillet*math.sin(t)))
    prof+= [(R,H),(0,H)]
    return prof
if __name__=='__main__':
    D,H,F,out=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
    t=revolve(pot(D,H,F)); write_stl(out,t); print(out,len(t),'Dreiecke')

def pot_rim(D,H,fillet,lip=3.0,band=6.0):
    prof=pot(D,H,fillet)[:-2]; R=D/2
    prof+=[(R,H-band-lip),(R+lip,H-band),(R+lip,H),(0,H)]
    return prof
