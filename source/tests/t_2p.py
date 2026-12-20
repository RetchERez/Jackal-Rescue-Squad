from cy import *
import sys
ROM=sys.argv[1] if len(sys.argv)>1 else '/tmp/rescue_ines1.nes'
def l2(): 
    n=mk(ROM); n.load(np.array(np.frombuffer(open('fixtures/stage1_2p_patched.state','rb').read(),dtype=np.uint8))); run(n,250); return n
# P2 pickup of a specialist by jeep 2, P1 unaffected
n=l2()
k=5; 
for f in range(40):
    n[0x560+k]=n[0x571]; n[0x710+k]=n[0x5B1]; n[0x6F0+k]=0; n[0x720+k]=0x96; n[0x520+k]=3; n[0x540+k]=3; n[0x6A0+k]=0; n[0x740+k]=1; n[0x730+k]=0x73
    n.step()
    if n[0x55]>0: break
print('P2 pickup: P1 role',n[0x90],'P2 role',n[0x91],'P2 passengers',n[0x55],'P1 passengers',n[0x54])
# P2 Gunner bullet reach vs P1 Gunner bullet reach
def reach(role_p1,role_p2,fire_p2):
    n=l2(); n[0x90]=role_p1; n[0x91]=role_p2
    slot0=0x535 if fire_p2 else 0x534       # first free slot used (P1: slot2 ; P2: slot5)
    ypos=0x575 if fire_p2 else 0x574
    n.controller=0; 
    # controller port 2 not exposed by cynes -> P1 pad drives P2 in 1P only; use RAM bullet spawn instead
    return None
# Use real fire for P1; for P2 emulate the same fire code path by moving 'B' via second controller if available
print('cynes controller attrs:',[a for a in dir(n) if 'control' in a.lower()])
# armor on P2
n=l2(); n[0x91]=2; n[0x55]=1; n[0x51]=1
spawn_k=6
def hit2(n):
    for f in range(8):
        n[0x560+spawn_k]=n[0x571]; n[0x710+spawn_k]=n[0x5B1]; n[0x6F0+spawn_k]=0; n[0x720+spawn_k]=0x07; n[0x520+spawn_k]=2; n[0x730+spawn_k]=3; n[0x740+spawn_k]=5
        n.step()
        if n[0x531]!=1: break
    return n[0x531]
print('P2 Mechanic armor: P2 state',hit2(n),'P2 role',n[0x91],'P2 weapon',n[0x51],'P2 iframe',hex(n[0x53]),'P1 state',n[0x530],'P1 role',n[0x90])
