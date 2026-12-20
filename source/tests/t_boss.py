import random
from t_stages import *
from t_spec import spawn
BOSS={0:0x09,1:0x20,2:0x25,3:0x40,4:0x17,5:0x45}
for lv in range(6):
    for role in (0,3):
        random.seed(lv*7+role); n=boot(lv); n[0x90]=role
        for f in range(10): n.step()
        k=[i for i in range(16) if n[0x720+i]==0][0]
        spawn(n,k,BOSS[lv],128,0x30,0,0,hp=1)
        b=0; seen=[]; ended=None; bad=0
        for f in range(3500):
            if f%20==0: b=random.choice([UP,UP|LEFT,UP|RIGHT,LEFT,RIGHT,0,UP])
            n.controller=b|B|(A if f%40==5 else 0); n.step()
            if f%400==0: n[0x31]=9
            if n[0x3B] not in seen[-1:]: seen.append(n[0x3B])
            if len(labels(n))>1: bad+=1
            if n[0x18]==7 and ended is None: ended=f
            if n.has_crashed or n[0x18] not in (5,7): break
        print('stage %d role %d boss id %02X: boss counter changes %s, level-end reached %s, crash %s, gcs %d, extra labels %d'%(lv+1,role,BOSS[lv],seen[:6],ended,n.has_crashed,n[0x18],bad))
