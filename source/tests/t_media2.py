# RAM-ASSISTED media: POW colour line-up, then each specialist picked up and used. GIF: 150 frames, 15 fps, 2x native.
from t_media import *
import t_media
def lineup(frames=100):
    n=load(ROM); run(n,200); px=n[0x5B0]; py=n[0x570]-60
    names=['ordinary','Gunner','Mechanic','Demolition']; cols=['green','brown','gray','red']
    xs=[max(44,px-70)+i*50 for i in range(4)]
    for i in range(4):
        k=3+i; spawn(n,k,0x96,xs[i],py,3,i); n[0x6A0+k]=0; n[0x6B0+k]=0x80
    out=[]
    for f in range(frames):
        for i in range(4): k=3+i; n[0x560+k]=py; n[0x710+k]=xs[i]; n[0x6F0+k]=0; n[0x520+k]=3
        n.controller=0; fr=n.step()
        if f%4==0:
            im=big(fr); d=ImageDraw.Draw(im); F=ImageFont.load_default(size=17)
            for i in range(4):
                sx=xs[i]*2-2
                t=['Regular\nPOW','Gunner','Mechanic','Demolition'][i]; w=max(d.textlength(s,font=F) for s in t.split('\n'))
                d.rectangle((sx-w/2-4,py*2-62,sx+w/2+4,py*2-22),fill=(0,0,0)); d.multiline_text((sx-w/2,py*2-60),t,font=F,fill=(255,255,255),align='center')
            out.append(label(im,'Specialist POWs'))
    return out
if __name__=='__main__':
    L=lineup(); print('lineup',len(L))
    import t_media as T
    T.FONT=ImageFont.load_default(size=19)
    g,pg,_=segment(1,'GUNNER (brown POW): +17% bullet range',act_gunner,164)
    d,pd,_=segment(3,'DEMOLITION (red POW): +25% grenade range',act_demo,164)
    m,pm,_=segment(2,'MECHANIC (gray POW): armor absorbs one hit',act_mech,164)
    fr=L+g+d+m; print('frames',len(fr),pg,pd,pm)
    fr=fr[:150] if len(fr)>=150 else fr+[fr[-1]]*(150-len(fr))
    import glob
    for f in glob.glob(f'{OUT}/frames/*.png'): os.remove(f)
    for i,im in enumerate(fr): im.save(f'{OUT}/frames/f{i:04d}.png')
