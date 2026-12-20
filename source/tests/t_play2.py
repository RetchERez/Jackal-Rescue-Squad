import sys,random,time
from cy import *
ROM=sys.argv[1]; seed=int(sys.argv[2]); frames=int(sys.argv[3]); tag=sys.argv[4]
random.seed(seed); n=mk(ROM)
for f in range(300): n.step()
last=-1; lastgs=-1; ev=[]; pos=(0,0); stuck=0; esc=0; escdir=0; b=0; t0=time.time(); maxscr=0
for f in range(frames):
    gs=n[0x18]
    if gs!=lastgs: ev.append((f,'gcs',gs,'lv',n[0x30])); lastgs=gs
    c=0
    if gs!=5:
        if f%40==0: c=START
    else:
        p=(n[0x5B0],n[0x570],n[0x43],n[0x44] if False else 0)
        if f%20==0:
            if p==pos: stuck+=1
            else: stuck=0
            pos=p
        if stuck>=3 and esc==0: esc=40; escdir=random.choice([LEFT,RIGHT,DOWN,LEFT|DOWN,RIGHT|DOWN])
        if esc>0: esc-=1; b=escdir; 
        elif f%15==0: b=random.choice([UP,UP,UP,UP|LEFT,UP|RIGHT,UP,LEFT,RIGHT,UP])
        c=b
        if f%3==0: c|=B
        if f%45==10: c|=A
    n.controller=c; n.step()
    lv=n[0x30]
    if lv!=last:
        ev.append((f,'level',lv,'lives',n[0x31],n[0x32])); last=lv
        open('/tmp/play_%s_lv%d.state'%(tag,lv),'wb').write(bytes(n.save()))
    maxscr=max(maxscr,n[0x43]) if lv==last else n[0x43]
    if n.has_crashed: ev.append((f,'CRASH')); break
    if f%5000==0: ev.append((f,'scr',lv,n[0x43],'lives',n[0x31],'score',hex(n[0x7E5])))
print(tag,'seed',seed,'frames',f+1,'time %.0fs'%(time.time()-t0)); print(ev); print('final level',n[0x30],'screen',n[0x43],'lives',n[0x31])
