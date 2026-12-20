import random,sys,time
from cy import *
ROM=sys.argv[1]; fix=sys.argv[2]; frames=int(sys.argv[3]); seed=int(sys.argv[4])
random.seed(seed)
n=mk(ROM); n.load(np.array(np.frombuffer(open(fix,'rb').read(),dtype=np.uint8)))
t=time.time(); b=0; deaths=0; lastst=(n[0x530],n[0x531]); levels=set(); pows=0
for f in range(frames):
    if f%15==0:
        b=random.choice([UP,UP,UP|B,UP|RIGHT,UP|LEFT,B,A,A|UP,DOWN,0,RIGHT|B,LEFT|B,UP|B|A])
    n.controller=b|(B if f%4==0 else 0)
    n.step()
    if f%300==0:                       # keep roles exercised
        n[0x90]=random.choice([0,1,2,3]); n[0x91]=random.choice([0,1,2,3])
    st=(n[0x530],n[0x531]); 
    if st[0]==0 and lastst[0]!=0: deaths+=1
    lastst=st; levels.add(n[0x30])
    if n.has_crashed: print('CRASHED at frame',f); break
    # keep lives topped so the run continues (diagnostic)
    if f%600==0: n[0x31]=9; n[0x32]=9
else:
    print('seed',seed,'frames',frames,'no crash; deaths',deaths,'levels seen',sorted(levels),'roles',n[0x90],n[0x91],'time %.0fs'%(time.time()-t))
