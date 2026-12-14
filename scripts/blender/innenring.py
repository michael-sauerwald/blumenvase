import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
T=sys.argv[-3]
reset(); M=materials()
manifold_obj('topf',hollow_pot(180,220,6,lip=3),M['petg'],smooth=False)
for z in (55,110,165): stl_obj(f'{T}/innenring_D180_3x.stl',M['petg'],(0,0,z))
o=manifold_obj('topf2',hollow_pot(180,220,6,lip=3).translate((230,0,0)),M['petg'],smooth=False)
for z in (55,110,165): stl_obj(f'{T}/innenring_D180_3x.stl',M['petg'],(230,0,z))
fill(176,1.1,1.4,40,30,175,M,x=230); plant(230,0,175,3,200,130,300,M,seed=4)
scene_common((0.12,-1.0,0.40),(0.115,0,0.14),lens=42)
render(sys.argv[-2],res=(1400,850))
