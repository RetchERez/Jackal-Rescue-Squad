from t_media import *
STOCKROM='/home/claude/work/rom/jackal_ines1.nes'
def scenario(rom,role,act,times,pre=200):
    n=load(rom); run(n,pre); n[0x90]=role; run(n,30)
    caps={}
    for t in range(max(times)+1):
        n.controller=act(t,n); fr=n.step()
        if t in times: caps[t]=big(fr)
    return caps
def side(a,b,la,lb):
    W=Image.new('RGB',(1024,480)); W.paste(label(a,la),(0,0)); W.paste(label(b,lb),(512,0)); return W
OUTP=OUT
# 1 palette line-up
n=load(ROM); run(n,200)
for i,pal in enumerate((0,1,2,3)):
    k=3+i; spawn(n,k,0x96,48+i*56,190,3,pal); n[0x6A0+k]=0; n[0x6B0+k]=0x80
fr=None
for f in range(14):
    for i in range(4): n[0x560+3+i]=190; n[0x710+3+i]=48+i*56; n[0x520+3+i]=3
    fr=n.step()
im=big(fr); d=ImageDraw.Draw(im)
F=ImageFont.load_default(size=16)
for i,t in enumerate(('REGULAR','GUNNER','MECHANIC','DEMOLITION')):
    cx=2*(48+i*56)-2; w=d.textlength(t,font=F)
    d.rectangle((cx-w/2-4,2*190-48,cx+w/2+4,2*190-26),fill=(0,0,0)); d.text((cx-w/2,2*190-46),t,font=F,fill=(255,255,255))
im.save(f'{OUTP}/pic1_pow_palettes.png')
# 2 gunner reach, stock vs gunner, same moment
gun=lambda t,n: B if t in (2,3) else 0
a=scenario(STOCKROM,0,gun,[14]); b=scenario(ROM,1,gun,[14])
side(a[14],b[14],'STOCK: 16-frame bullet','GUNNER: same bullet, +17% reach').save(f'{OUTP}/pic2_gunner_reach.png')
# 3 demolition grenade, stock vs role at flight end
gr=lambda t,n: A if t in (2,3) else 0
a=scenario(STOCKROM,0,gr,[38]); b=scenario(ROM,3,gr,[48])
side(a[38],b[48],'STOCK grenade at max reach','DEMOLITION grenade: flies further').save(f'{OUTP}/pic3_demolition_reach.png')
# 4 mechanic armor
def mech(t,n):
    k=6
    if t==4: spawn(n,k,0x07,0,0,2,0,hp=5,hit=0x03)
    if 4<=t<=8: n[0x560+k]=n[0x570]; n[0x710+k]=n[0x5B0]; n[0x6F0+k]=0; n[0x720+k]=0x07; n[0x520+k]=2
    if t==10: n[0x726]=0
    return 0
c=scenario(ROM,2,mech,[2,16,22])
c[2].save(f'{OUTP}/pic4a_mechanic_before_hit.png'); c[16].save(f'{OUTP}/pic4b_mechanic_armor_flash.png')
# 5 HUD role letter (jeep keeps its normal color)
def hud(r):
    n=load(ROM); run(n,200); n[0x90]=r; run(n,8); fr=n.step()
    return Image.fromarray(fr).crop((0,196,120,236)).resize((360,120),Image.NEAREST)
W=Image.new('RGB',(720,300),(20,20,20)); d=ImageDraw.Draw(W)
for i,(r,nm) in enumerate(zip((0,1,2,3),('no specialist','Gunner = G','Mechanic = M','Demolition = D'))):
    x=(i%2)*360; y=(i//2)*150
    W.paste(hud(r),(x,y+28)); d.text((x+8,y+4),nm,font=ImageFont.load_default(size=18),fill=(255,255,255))
W.save(f'{OUTP}/pic5_hud_role_letter.png')
print('ok')
