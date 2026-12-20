import sys,random
from cy import *
from PIL import Image
ROM=sys.argv[1] if len(sys.argv)>1 else '/tmp/rescue_v1_ines1.nes'
def ld(fx):
    n=mk(ROM); n.load(np.array(np.frombuffer(open(fx,'rb').read(),dtype=np.uint8))); return n
def labels(n):
    return [(n[0x200+i*4],n[0x202+i*4],n[0x203+i*4]) for i in range(64) if n[0x201+i*4]==0xFF and n[0x200+i*4]<0xEF]
# 1P: letter follows role
n=ld('fixtures/stage1_start.state')
for f in range(4): n.step()
res=[]
for role in (0,1,2,3,0,3):
    n[0x90]=role
    for f in range(3): n.step()
    res.append((role,len(labels(n)),n[0x93]))
print('1P role -> (label sprites, loaded glyph):',res)
# 2P alternate display
n=ld('fixtures/stage1_2p_patched.state')
for f in range(4): n.step()
n[0x90]=1; n[0x91]=3
seen=[]
for f in range(520):
    n.step()
    if f%8==0:
        l=labels(n); seen.append((f,l[0][1] if l else None,n[0x93]))
chg=[seen[0]]+[s for p,s in zip(seen,seen[1:]) if (s[1],s[2])!=(p[1],p[2])]
print('2P (frame, label attr=player, glyph) changes:',chg)
n[0x90]=0
for f in range(130): n.step()
print('2P P1 role cleared; P2 still has D; labels now:',labels(n))
# soak: tile $FF must only ever appear as my label
def soak(seed,frames=6000,fx='fixtures/stage1_start.state'):
    random.seed(seed); n=ld(fx); b=0; bad=0; maxlab=0
    for f in range(frames):
        if f%15==0: b=random.choice([UP,UP,UP|B,UP|RIGHT,UP|LEFT,B,A,A|UP,DOWN,0,RIGHT|B,LEFT|B])
        n.controller=b|(B if f%4==0 else 0); n.step()
        if f%200==0: n[0x90]=random.choice([0,1,2,3]); n[0x91]=random.choice([0,1,2,3]); n[0x31]=9; n[0x32]=9
        l=labels(n); maxlab=max(maxlab,len(l))
        if len(l)>1: bad+=1
        if n.has_crashed: return 'CRASH at %d'%f
    return 'seed %d ok, max label sprites %d, frames with >1 label %d, lvl %d'%(seed,maxlab,bad,n[0x30])
print(soak(5)); print(soak(6,fx='fixtures/stage1_2p_patched.state'))
