import sys, os
from t_spec import *
from PIL import ImageDraw, ImageFont
ROM='/tmp/rescue_v1_ines1.nes'
OUT='/home/claude/work/jackal-rescue-squad/media'
FONT=ImageFont.load_default(size=22)
def big(f): return Image.fromarray(f).resize((512,480),Image.NEAREST)
def label(img,text,y=8):
    d=ImageDraw.Draw(img); w=d.textlength(text,font=FONT)
    d.rectangle((6,y-2,w+16,y+26),fill=(0,0,0)); d.text((10,y),text,font=FONT,fill=(255,255,255)); return img
def segment(pal,name,actions,frames=200,keepshots=None):
    n=load(ROM); run(n,200)                     # past spawn invulnerability
    k=5; px=n[0x5B0]; py=n[0x570]-48
    spawn(n,k,0x96,px,py,3,pal); n[0x6A0+k]=0; n[0x6B0+k]=0x80
    out=[]; picked=None
    for f in range(frames):
        b=0
        if picked is None and n[0x54]==0:
            b|=UP
            n[0x560+k]=py; n[0x710+k]=px; n[0x6F0+k]=0; n[0x520+k]=3   # RAM-assisted: hold the POW in place ahead of the jeep
        if picked is None and n[0x54]>0: picked=f
        if picked is not None: b|=actions(f-picked,n)
        n.controller=b
        fr=n.step()
        im=big(fr)
        if name.startswith('MECHANIC') and picked is not None and 20<=f-picked<=60 and (f-picked)%2==0:
            label(im,'HIT ABSORBED - specialist spent, weapon kept',y=440)
        if f%4==0: out.append(label(im,name))
        if keepshots and (f-(picked if picked is not None else 10**9)) in keepshots: keepshots[f-picked]=big(fr)
    return out,picked,n
def act_gunner(t,n): return B if (t>10 and t%6==0) else 0
def act_demo(t,n): return A if t==12 else 0
tank={}
def act_mech(t,n):
    if t==20:
        k=6; spawn(n,k,0x07,0,0,2,0,hp=5,hit=0x03)
    if 20<=t<=24:
        k=6; n[0x560+k]=n[0x570]; n[0x710+k]=n[0x5B0]; n[0x6F0+k]=0; n[0x720+k]=0x07; n[0x520+k]=2
    if t==26: n[0x726]=0
    return 0
if __name__=='__main__':
    shots={9:None,22:None,30:None,40:None,60:None}
    g,pg,_=segment(1,'GUNNER  +17% bullet range',act_gunner,200,dict(shots))
    d,pd,_=segment(3,'DEMOLITION  +25% grenade range',act_demo,200)
    m,pm,_=segment(2,'MECHANIC  armor absorbs one hit',act_mech,200)
    frames=g+d+m
    print('frames',len(frames),'picked at',pg,pd,pm)
    for i,im in enumerate(frames): im.save(f'{OUT}/frames/f{i:04d}.png')
