import sys
from cy import *
def load(rom):
    n=mk(rom); n.load(np.array(np.frombuffer(open('fixtures/stage1_start.state','rb').read(),dtype=np.uint8))); return n
def script(f):
    b=0
    if f%90<60: b|=UP
    if f%7<3: b|=B
    if f%150>110: b|=LEFT
    if f%250>200: b|=RIGHT
    if f%120==50: b|=A
    return b
def regress(rom,frames=1500):
    a=load(BASE); b=load(rom); first=None
    for f in range(frames):
        a.controller=script(f); b.controller=script(f)
        fa=a.step(); fb=b.step()
        ra=[a[i] for i in range(0x800)]; rb=[b[i] for i in range(0x800)]
        diff=[i for i in range(0x800) if ra[i]!=rb[i] and i not in (0x90,0x91,0x92)]
        if diff or not np.array_equal(fa,fb):
            return f,diff[:10],not np.array_equal(fa,fb)
    return None
BASE='/home/claude/work/rom/jackal_ines1.nes'
if __name__=='__main__':
    print('first divergence (None = identical over run):',regress(sys.argv[1] if len(sys.argv)>1 else '/tmp/rescue_ines1.nes'))
