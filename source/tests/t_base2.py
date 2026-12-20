import sys; sys.path.insert(0,'.')
from cy import *
def load():
    n=mk(); n.load(np.array(np.frombuffer(open('fixtures/stage1_start.state','rb').read(),dtype=np.uint8))); return n
# grenade: press A once, log main-weapon state ($538) and timer ($75C) per frame until state returns to 0
n=load(); run(n,30)
n.controller=A; n.step(); n.controller=0
log=[]
for f in range(400):
    n.step(); log.append((n[0x538],n[0x75C]))
    if f>3 and n[0x538]==0: break
print('grenade: frames until state back to 0 =',f+1, 'states seen', sorted(set(s for s,_ in log)))
# bullet range: tap B once, track bullet slot 0 vertical pos
n=load(); run(n,30)
n.controller=B; n.step(); n.controller=0
import itertools
trace=[]
for f in range(40):
    n.step(); 
    if n[0x532]==0 and f>2: break
    trace.append(f)
print('bullet frames alive (state nonzero) =',len(trace)+1)
print('weapon',n[0x50],'life',[n[0x31],n[0x32]])
