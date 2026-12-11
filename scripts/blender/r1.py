import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
reset(); M=materials()
D,H=180,220
manifold_obj('topf',hollow_pot(D,H,6,lip=3),M['petg'],smooth=False)
fill(D,1.1,1.2,45,32,175,M)
plant(0,0,175,4,250,160,380,M,seed=3)
bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=3.5*MM,depth=0.26,location=(0.035,0.02,0.24),rotation=(0.08,-0.12,0)); o=bpy.context.object; o.data.materials.append(M['holz'])
scene_common((0.55,-1.35,0.5),(0,0,0.25),lens=35)
render(sys.argv[-2],res=(360,440) if sys.argv[-1]=='16' else (900,1100))
