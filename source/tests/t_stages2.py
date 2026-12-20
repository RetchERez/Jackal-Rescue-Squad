import sys,random
from t_stages import *
from t_spec import spawn
from PIL import ImageDraw
res=[]
# A) POW palette legibility per stage (setup-assisted POW placement)
sheet=Image.new('RGB',(512,240*3),(0,0,0))
for lv in range(6):
    n=boot(lv)
    px=n[0x5B0]; py=n[0x570]
    for i,pal in enumerate((0,1,2,3)):
        k=3+i; spawn(n,k,0x96,max(24,px-48)+i*30,max(40,py-50),3,pal); n[0x6A0+k]=0; n[0x6B0+k]=0x80
    for f in range(8):
        for i in range(4): n[0x560+3+i]=max(40,py-50); n[0x710+3+i]=max(24,px-48)+i*30; n[0x520+3+i]=3
        fr=n.step()
    im=Image.fromarray(np.array(fr)).crop((0,max(0,py-90),256,max(0,py-90)+80)).resize((512,160),Image.NEAREST)
    sheet.paste(im,(0,(lv%3)*240+0) if lv<3 else (0,(lv-3)*240+80)) if False else None
    im.save('/tmp/pow_stage%d.png'%(lv+1))
# B) soak per stage with random roles
def soak(lv,twop,frames=4000,seed=1):
    random.seed(seed+lv); n=boot(lv,twop); b=0; bad=0; maxl=0; crash=False
    for f in range(frames):
        if n[0x18]!=5: break
        if f%15==0: b=random.choice([UP,UP,UP|B,UP|RIGHT,UP|LEFT,B,A,A|UP,DOWN,0,RIGHT|B,LEFT|B])
        n.controller=b|(B if f%4==0 else 0); n.step()
        if f%250==0: n[0x90]=random.choice([0,1,2,3]); n[0x91]=random.choice([0,1,2,3]); n[0x31]=9; n[0x32]=9 if twop else n[0x32]
        l=labels(n); maxl=max(maxl,len(l)); bad+=len(l)>1
        if n.has_crashed: crash=True;break
    return 'stage %d %s: frames %d crash %s max labels %d (>1: %d) level now %d gcs %d'%(lv+1,'2P' if twop else '1P',f+1,crash,maxl,bad,n[0x30],n[0x18])
for lv in range(6): print(soak(lv,False))
for lv in (0,2,5): print(soak(lv,True))
