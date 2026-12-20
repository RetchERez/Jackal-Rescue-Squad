from t_stages import *
from t_spec import spawn
from PIL import ImageDraw, ImageFont
F=ImageFont.load_default(size=18)
W=Image.new('RGB',(1536,960)); d=ImageDraw.Draw(W)
for lv in range(6):
    n=boot(lv,rom='/tmp/rescue_v1_ines1.nes')
    for f in range(200): n.step()   # wait out the spawn invulnerability (the jeep flashes colours while invulnerable)
    px=n[0x5B0]; py=max(100,n[0x570]-45)
    free=[k for k in range(2,16) if n[0x720+k]==0][:4]
    xs=[max(44,min(px-70,120))+i*45 for i in range(4)]
    for i in range(4): k=free[i]; spawn(n,k,0x96,(xs[i]+n[0x40])&255,py,3,i); n[0x6A0+k]=0; n[0x6B0+k]=0x80
    for f in range(8):
        for i in range(4): k=free[i]; n[0x560+k]=py; n[0x710+k]=(xs[i]+n[0x40])&255; n[0x6F0+k]=(xs[i]+n[0x40])>>8; n[0x520+k]=3
        fr=n.step()
    im=Image.fromarray(np.array(fr)).resize((512,480),Image.NEAREST)
    x0=(lv%3)*512; y0=(lv//3)*480; W.paste(im,(x0,y0))
    d.rectangle((x0+4,y0+4,x0+150,y0+28),fill=(0,0,0)); d.text((x0+8,y0+6),f'Stage {lv+1}',font=F,fill=(255,255,0))
    for i in range(4):
        t=['Regular','Gunner','Mechanic','Demolition'][i]; w=d.textlength(t,font=F)
        d.rectangle((x0+xs[i]*2-w/2+6,y0+py*2-30,x0+xs[i]*2+w/2+12,y0+py*2-8),fill=(0,0,0)); d.text((x0+xs[i]*2-w/2+9,y0+py*2-28),t,font=F,fill=(255,255,255))
W.save('../media/pic6_pow_colours_by_stage.png')
