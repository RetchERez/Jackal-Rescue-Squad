import sys; sys.path.insert(0,'.')
from cy import *
def load():
    n=mk(); n.load(np.array(np.frombuffer(open('fixtures/stage1_start.state',"rb").read(),dtype=np.uint8))); return n
def measure(pattern,frames=600):
    n=load(); prev=[0,0,0]; shots=0; maxinflight=0
    for f in range(frames):
        btn=pattern(f); n.controller=btn; n.step()
        cur=ram(n,0x532,3)
        for i in range(3):
            if prev[i]==0 and cur[i]!=0: shots+=1
        maxinflight=max(maxinflight,sum(1 for c in cur if c))
        prev=cur
    return shots,maxinflight
print('hold B       ',measure(lambda f:B))
for k in (2,3,4,6,8,12):
    print('tap every',k,measure(lambda f,k=k:B if f%k==0 else 0))
