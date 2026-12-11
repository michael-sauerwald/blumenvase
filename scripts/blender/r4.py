import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
reset(); M=materials()
S=os.environ.get('SETDIR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models/set/'))
D,H=240,240
manifold_obj('topf',hollow_pot(D,H,7,lip=3).translate((0,0,3.2)),M['petg'],smooth=False)
fill(D,1.1,4.4,55,40,195,M)
plant(0,0,195,5,330,215,470,M,seed=5)
stl_obj(S+'14_sockel_D240_PLAwood.stl',M['holz'])
stl_obj(S+'15_randring_D240.stl',M['holz'],(0,0,H+3.2-6-3-10.5))
scene_common((0.5,-1.15,0.45),(0,0,0.24),lens=35)
render(sys.argv[-2],res=(360,440) if sys.argv[-1]=='16' else (900,1100))
