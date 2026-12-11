import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
reset(); M=materials(); S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models/set/')
items=[(75,90,3,-0.16,1,80,55,160),(110,120,4,0.0,2,140,95,240),(140,130,5,0.2,3,200,130,320)]
for i,(D,H,f,x,n,L,W,h) in enumerate(items):
    X=x/MM
    o=manifold_obj(f'topf{i}',hollow_pot(D,H,f).translate((X,0,0)),M['petg'],smooth=False)
    fill(D,1.0,1.2,H*0.22,H*0.15,H*0.82,M,x=X)
    plant(X,0,H*0.82,n,L,W,h,M,seed=10+i)
    # Steck-Etikett
    e=stl_obj(S+'08_steckeetikett.stl',M['etikett'],(X-D*0.2,-D*0.2,H*0.3),(math.radians(90),0,math.radians(10)))
scene_common((0.1,-1.05,0.38),(0.02,0,0.12),lens=40)
render(sys.argv[-2],res=(440,300) if sys.argv[-1]=='16' else (1400,950))
