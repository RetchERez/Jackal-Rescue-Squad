# RAM-ASSISTED (labelled): start at stage N by poking CurrentLevel on the title screen, then use the game's own loader.
import sys,random
from cy import *
from PIL import Image
SELECT=0x20
ROM=sys.argv[1] if len(sys.argv)>1 else '/tmp/rescue_v1_ines1.nes'
def boot(level,twop=False,rom=ROM):
    n=mk(rom)
    for f in range(300): n.step()
    if twop:
        n.controller=SELECT
        for f in range(3): n.step()
        n.controller=0
        for f in range(10): n.step()
    n.controller=START
    for f in range(2): n.step()
    n.controller=0
    for f in range(600):
        n.step()
        if n[0x18]==5 and n[0x2C]==0: break
    n[0x30]=level            # setup assist: CurrentLevel is read by the game's own loader at mode 1
    for f in range(900):
        n.step()
        if n[0x2C]==3: break
    for f in range(60): n.step()
    return n
def labels(n): return [(n[0x200+i*4],n[0x202+i*4],n[0x203+i*4]) for i in range(64) if n[0x201+i*4]==0xFF and n[0x200+i*4]<0xEF]
def hudcrop(n,f=None):
    fr=n.step() if f is None else f
    return Image.fromarray(np.array(fr)).crop((0,196,120,236)).resize((240,80),Image.NEAREST)
if __name__=='__main__':
    sheet=Image.new('RGB',(240*3,80*6*1),(0,0,0)); rows=[]
    for lv in range(6):
        n=boot(lv)
        ok=(n[0x30]==lv and n[0x18]==5)
        res=[]
        for role in (1,2,3):
            n[0x90]=role
            for f in range(6): fr=n.step()
            res.append((role,len(labels(n)),n[0x93],hudcrop(n,fr)))
        print('stage',lv+1,'loaded',ok,'jeep state',n[0x530],'| labels/glyph per role',[(r,l,g) for r,l,g,_ in res])
        for i,(_,_,_,im) in enumerate(res): sheet.paste(im,(i*240,lv*80))
    sheet.save('/tmp/stage_hud.png')
