import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
T=sys.argv[-3]
reset(); M=materials()
for i,(n,x) in enumerate([('sicken',-230),('12eck',0),('kanneluren',230)]):
    o=stl_obj(f'{T}/topf_D180_H220_{n}.stl',M['petg']); o.location=(x*MM,0,0)
    fill(170,1.1,1.4,40,30,175,M,x=x)
    plant(x,0,175,3,200,130,300,M,seed=3+i)
scene_common((0.0,-1.25,0.42),(0,0,0.16),lens=40)
render(sys.argv[-2],res=(1500,820))
