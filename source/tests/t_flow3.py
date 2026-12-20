import random
from t_stages import *
def run_until(n,cond,maxf,tapstart=True):
    for f in range(maxf):
        n.controller=START if (tapstart and f%50==0 and n[0x18]!=5) else 0
        n.step()
        if cond(): return f
    return -1
# A) role/glyph state across a transition (1P and 2P)
for twop in (False,True):
    n=boot(1,twop); n[0x90]=2; n[0x91]=3 if twop else 0
    for f in range(5): n.step()
    pre=(n[0x90],n[0x91],n[0x93]); n[0x3B]=0
    run_until(n,lambda:n[0x30]==2 and n[0x18]==5 and n[0x2C]==3,3000)
    for f in range(30): n.step()
    print('transition %s: before roles/glyph %s -> after roles/glyph %s'%('2P' if twop else '1P',pre,(n[0x90],n[0x91],n[0x93])),'labels',len(labels(n)))
# B) death -> game over -> continue (1P). Death forced via the game's own collision state (setup assist).
n=boot(2); n[0x90]=3; n[0x31]=1  # last life
for f in range(5): n.step()
log=[]; last=(n[0x18],n[0x30],n[0x31])
n[0x52]=0; n[0x530]=2   # force collision death
for f in range(3000):
    n.controller=START if (f%45==0 and n[0x18]!=5) else 0
    n.step(); cur=(n[0x18],n[0x30],n[0x31])
    if cur!=last: log.append((f,)+cur); last=cur
    if f>300 and n[0x18]==5 and n[0x2C]==3 and n[0x31]>0: break
for f in range(40): n.step()
print('game over/continue:',log,'| after continue: lvl',n[0x30],'lives',n[0x31],'roles',n[0x90],n[0x91],'glyph',n[0x93],'crash',n.has_crashed)
n[0x90]=1
for f in range(8): n.step()
print('letter after continue: labels',len(labels(n)),'glyph',n[0x93])
# C) 2P soak
for lv in (0,2,5):
    random.seed(lv); n=boot(lv,True); b=0; bad=0; maxl=0
    for f in range(4000):
        if n[0x18]!=5: break
        if f%15==0: b=random.choice([UP,UP|B,UP|RIGHT,UP|LEFT,B,A,DOWN,0,RIGHT|B])
        n.controller=b|(B if f%4==0 else 0); n.step()
        if f%250==0: n[0x90]=random.choice([0,1,2,3]); n[0x91]=random.choice([0,1,2,3]); n[0x31]=9; n[0x32]=9
        l=labels(n); maxl=max(maxl,len(l)); bad+=len(l)>1
        if n.has_crashed: break
    print('2P soak stage %d: frames %d crash %s p2active %d max labels %d (>1: %d)'%(lv+1,f+1,n.has_crashed,n[0x22],maxl,bad))
