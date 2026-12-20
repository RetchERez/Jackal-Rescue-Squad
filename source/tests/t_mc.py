import random, json, sys, time
from multiprocessing import Pool
from cy import *
ROM='/tmp/rescue_ines1.nes'; FIX='fixtures/stage1_start.state'
FRAMES=2400; SEEDS=int(sys.argv[1]) if len(sys.argv)>1 else 30
COND={'none':0,'gunner':1,'mechanic':2,'demolition':3}
def bcd(b): return (b>>4)*10+(b&15)
def run1(args):
    seed,cname=args; role=COND[cname]
    rng=random.Random(seed)
    n=mk(ROM); n.load(np.array(np.frombuffer(open(FIX,'rb').read(),dtype=np.uint8)))
    first_death=FRAMES; deaths=0; last=1; b=0
    plan=[]
    for f in range(0,FRAMES,12):
        plan.append(rng.choice([UP,UP,UP|RIGHT,UP|LEFT,RIGHT,LEFT,UP,UP|LEFT,UP|RIGHT,DOWN,0]))
    fire=[rng.random() for _ in range(FRAMES)]
    n.controller=0
    for f in range(FRAMES):
        if f==60: n[0x90]=role           # RAM-assisted: start with the role held (as if just picked up)
        b=plan[f//12]
        if f%5==0: b|=B
        if f%70==33: b|=A
        n.controller=b; n.step()
        st=n[0x530]
        if st!=1 and last==1 and f>=60:
            deaths+=1
            if first_death==FRAMES: first_death=f
        last=st if st in (0,1) else (0 if st in (2,3,4) else last)
        if st in (2,3,4): last=0
        if st==1: last=1
        if f%400==0: n[0x31]=9
        if n.has_crashed: return (seed,cname,None,None,None)
    score=bcd(n[0x7E6])*10000+bcd(n[0x7E5])*100+bcd(n[0x7E4])
    return (seed,cname,score,deaths,first_death)
if __name__=='__main__':
    jobs=[(s,c) for s in range(1,SEEDS+1) for c in COND]
    t=time.time()
    with Pool(2) as p: res=p.map(run1,jobs,chunksize=4)
    json.dump(res,open('/tmp/mc_results.json','w'))
    print('done',len(res),'runs in %.0fs'%(time.time()-t))
