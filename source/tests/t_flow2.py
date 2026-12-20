import random
from t_stages import *
def idle(n,k,b=0):
    n.controller=b
    for f in range(k): n.step()
def snap(n,tag): return '%s: lvl %d gcs %d mode %d lives %d/%d role %d/%d glyph %d'%(tag,n[0x30],n[0x18],n[0x2C],n[0x31],n[0x32],n[0x90],n[0x91],n[0x93])
# 1) stage transitions (setup-assisted: boss counter forced to 0), 1P, stages 1..5 -> next stage
for lv in range(5):
    n=boot(lv); n[0x90]=2
    for f in range(5): n.step()
    n[0x3B]=0   # setup assist: pretend boss defeated; level-end flow is the game's own
    log=[]; last=(n[0x18],n[0x30])
    for f in range(4000):
        n.controller=START if (f%60==0 and n[0x18]!=5) else 0
        n.step()
        cur=(n[0x18],n[0x30])
        if cur!=last: log.append((f,)+cur); last=cur
        if n[0x30]==lv+1 and n[0x18]==5 and n[0x2C]==3: break
    for f in range(60): n.step()
    n[0x90]=3
    for f in range(8): n.step()
    print('stage %d->%d'%(lv+1,lv+2),'ok' if n[0x30]==lv+1 else 'FAIL','| transitions (frame,gcs,lvl):',log,'| after: role was cleared->now set 3; labels',len(labels(n)),'glyph',n[0x93], 'crash',n.has_crashed)
# 2) stage 6 -> ending
n=boot(5); n[0x90]=1
for f in range(5): n.step()
n[0x3B]=0; log=[]; last=(n[0x18],n[0x30])
for f in range(6000):
    n.controller=START if (f%60==0 and n[0x18]!=5) else 0
    n.step(); cur=(n[0x18],n[0x30])
    if cur!=last: log.append((f,)+cur); last=cur
print('stage 6 end:',log,'crash',n.has_crashed)
