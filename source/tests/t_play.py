# Legit-play bot: power-on -> Start -> hold UP+shoot with weaving, press Start on continue. No RAM writes except reads.
import sys,random,time
from cy import *
ROM=sys.argv[1]; seed=int(sys.argv[2]); frames=int(sys.argv[3]); tag=sys.argv[4] if len(sys.argv)>4 else 'p'
random.seed(seed)
n=mk(ROM)
for f in range(300): n.step()
last=-1; lastgs=-1; t0=time.time(); b=0; dead=0; ev=[]
for f in range(frames):
    gm=n[0x1D]  # GamePlayMode (verify)
    if f<400 and f%60==0: b=START
    elif f%12==0:
        b=random.choice([UP,UP,UP|LEFT,UP|RIGHT,LEFT,RIGHT,UP,UP,0])
    c=b
    if f%3==0: c|=B
    if f%50==10: c|=A
    # start taps for menus (title/continue): tap Start every 90 frames when jeep not in control
    gs=n[0x18]
    if gs!=5 and f%40==0: c=START
    if gs!=lastgs: ev.append((f,'gcs',gs,'lv',n[0x30])); lastgs=gs
    n.controller=c; n.step()
    lv=n[0x30]
    if lv!=last:
        ev.append((f,'level',lv,'lives',n[0x31],n[0x32])); last=lv
        open('/tmp/play_%s_lv%d.state'%(tag,lv),'wb').write(bytes(n.save()))
    if n.has_crashed: ev.append((f,'CRASH')); break
print(tag,'seed',seed,'frames done',f+1,'time %.0fs'%(time.time()-t0)); print(ev[:60]); print('final level',n[0x30],'lives',n[0x31],'score',hex(n[0x7E6]),hex(n[0x7E5]),hex(n[0x7E4]))
