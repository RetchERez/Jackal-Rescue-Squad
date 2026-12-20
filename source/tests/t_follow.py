from t_stages import *
from t_spec import spawn
# 1) spawn rule on every stage (setup-assisted: building objects placed; POWs removed after 20 frames to emulate pickup)
for lv in range(6):
    n=boot(lv); n[0x92]=0
    for bi in range(6): pass
    seen=[]; age={}
    queue=[0,1,2,3,4,5]; bslot=[]
    for f in range(3200):
        # place next building when the previous finished (all its POWs gone)
        live=[k for k in range(16) if (n[0x720+k]&0x7F)==0x16]
        busy=[k for k in range(16) if (n[0x720+k]&0x7F)==0x1C and n[0x690+k]>0]
        if not live and not busy and queue and f%30==0:
            queue.pop(0); free=[k for k in range(16) if n[0x720+k]==0][0]
            spawn(n,free,0x9C,max(24,n[0x5B0]-20),max(40,n[0x570]-60),6,0); n[0x690+free]=4; n[0x6A0+free]=0
        n.controller=0; n.step()
        for k in range(16):
            if (n[0x720+k]&0x7F)==0x16:
                age[k]=age.get(k,0)+1
                if age[k]==1: seen.append(n[0x540+k]&3)
                if age[k]>20: n[0x720+k]=0; age[k]=0
        pass
    spec=[p for p in seen if p]
    print('stage',lv+1,'POW palettes in order',seen,'-> specialists',spec,'counter',n[0x92])
# 2) pause with a role: letter and glyph survive
n=boot(0); n[0x90]=2
for f in range(10): n.step()
before=(len(labels(n)),n[0x93])
n.controller=START
for f in range(2): n.step()
n.controller=0
for f in range(90): fr=n.step()
paused=(n[0x25] if False else None, len(labels(n)))
Image.fromarray(np.array(fr)).crop((0,196,120,236)).resize((240,80),Image.NEAREST).save('/tmp/paused.png')
n.controller=START
for f in range(2): n.step()
n.controller=0
for f in range(30): n.step()
print('pause: before',before,'during pause labels',paused[1],'after unpause labels',len(labels(n)),'glyph',n[0x93],'role',n[0x90],'crash',n.has_crashed)
