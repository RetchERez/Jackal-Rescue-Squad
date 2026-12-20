from cy import *
import shutil
BASE='/home/claude/work/rom/jackal_ines1.nes'
def off(a): return 16+0x1C000+(a-0xC000)
def variant(path,patches):
    d=bytearray(open(BASE,'rb').read())
    for a,old,new in patches:
        assert d[off(a)]==old,(hex(a),d[off(a)]); d[off(a)]=new
    open(path,'wb').write(d)
variant('/tmp/v_gun.nes',[(0xED4C,0xFA,0xF9)])
variant('/tmp/v_demo.nes',[(0xEE15,0x28,0x32)])
def load(rom):
    n=mk(rom); n.load(np.array(np.frombuffer(open('fixtures/stage1_start.state','rb').read(),dtype=np.uint8))); return n
def bullet(rom):
    n=load(rom); run(n,10); n.controller=B; n.step(); n.step(); n.controller=0
    ys=[];alive=0;st=[]
    for f in range(40):
        n.step(); 
        if n[0x534]: ys.append(n[0x574]); 
        if n[0x534]: alive+=1
    return ys[0],min(ys),alive
def gren(rom,tier=0):
    n=load(rom); run(n,10); n[0x50]=tier
    n.controller=A; n.step(); n.step(); n.controller=0
    for f in range(400):
        n.step()
        if f>3 and n[0x538]==0: break
    return f+3
for name,rom in (('stock',BASE),('gun7','/tmp/v_gun.nes'),('demo50','/tmp/v_demo.nes')):
    print(name,'bullet',bullet(rom),'grenade rec t0/t1',gren(rom,0),gren(rom,1))
