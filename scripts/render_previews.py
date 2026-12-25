"""Einfache Vorschaubilder der STLs (matplotlib) nach docs/img/<STL-Name>.png.

Aufruf: python render_previews.py REPO_ORDNER [NAMENSTEIL ...]
Mit Namensteilen nur passende Modelle, z. B.: python render_previews.py . 07_ 19_
"""
import sys, glob, os, numpy as np, trimesh, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def render(stl,png,wood=False):
    m=trimesh.load(stl); v=m.vertices; f=m.faces; tri=v[f]
    n=m.face_normals; L=np.array([0.4,-0.6,0.7]); L/=np.linalg.norm(L)
    s=np.clip(n@L,0,1)*0.6+0.4
    base=np.array([0.62,0.45,0.28]) if wood else np.array([0.55,0.78,0.85])
    cols=np.c_[base*s[:,None], np.full(len(s),1.0 if wood else 0.55)]
    fig=plt.figure(figsize=(5,5),dpi=110); ax=fig.add_subplot(111,projection='3d')
    ax.add_collection3d(Poly3DCollection(tri,facecolors=cols,edgecolor='none'))
    mn,mx=v.min(0),v.max(0); c=(mn+mx)/2; r=(mx-mn).max()/2
    ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(c[2]-r,c[2]+r)
    ax.set_box_aspect((1,1,1)); ax.view_init(elev=25 if not wood else 60, azim=-60); ax.axis('off')
    d=mx-mn; ax.set_title(f"{os.path.basename(stl)[:-4]}\n{d[0]:.0f} × {d[1]:.0f} × {d[2]:.0f} mm",fontsize=9)
    fig.savefig(png,bbox_inches='tight',facecolor='white'); plt.close(fig)
for stl in sorted(glob.glob(sys.argv[1]+'/models/*/*.stl')):
    if sys.argv[2:] and not any(s in os.path.basename(stl) for s in sys.argv[2:]): continue
    out=f"{sys.argv[1]}/docs/img/{os.path.basename(stl)[:-4]}.png"; render(stl,out,'PLAwood' in stl); print(out)
