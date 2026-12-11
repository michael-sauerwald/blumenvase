import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
reset(); M=materials(); S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models/set/')
manifold_obj('box',hollow_pot(150,100,4,wall=1.0),M['petg'],smooth=False)
r=74-0.5
w=Manifold.cylinder(18,r,r,128).translate((0,0,1.2)); manifold_obj('wasser',w,M['wasser'])
for i in range(6):
    a=2*math.pi*i/6+0.26; bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=6*MM,depth=0.025,location=(58*math.cos(a)*MM,58*math.sin(a)*MM,0.0137)); bpy.context.object.data.materials.append(M['petg'])
stl_obj(S+'10_knollengitter_D148.stl',M['petg'],(0,0,26.2))
g=stl_obj(S+'12_giessrohr_D17_H95.stl',M['petg'],(0,0,1.2))
tp=(73-1-8.5-3); g.location=Vector((tp*math.cos(0.52),tp*math.sin(0.52),1.2))*MM
# etwas Moos zwischen den Knollen
random.seed(7)
seats=[(0,0)]+[(40*math.cos(2*math.pi*i/6),40*math.sin(2*math.pi*i/6)) for i in range(6)]
for k,(x,y) in enumerate(seats):
    knolle(x,y,30,random.uniform(14,17),M,sprout=[0,55,0,35,0,70,20][k])
lid=stl_obj(S+'02_deckel_knollenbox.stl',M['petg'],(150,60,0),(math.radians(180),0,0))
lid.location=Vector((175,40,12))*MM
scene_common((0.20,-0.30,0.30),(0.01,0,0.035),lens=40,mat=False)
render(sys.argv[-2],res=(360,300) if sys.argv[-1]=='16' else (1100,900))
