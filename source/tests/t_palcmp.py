# RAM-ASSISTED visual check: POW palettes 0-3 placed near the jeep on every stage, one sheet per ROM
import sys
from t_stages import *
from t_spec import spawn
def strips(rom):
    out=[]
    for lv in range(6):
        n=boot(lv,rom=rom)
        px=n[0x5B0]; py=n[0x570]
        for i,pal in enumerate((0,1,2,3)):
            k=3+i; spawn(n,k,0x96,max(24,px-48)+i*30,max(40,py-50),3,pal); n[0x6A0+k]=0; n[0x6B0+k]=0x80
        for f in range(8):
            for i in range(4): n[0x560+3+i]=max(40,py-50); n[0x710+3+i]=max(24,px-48)+i*30; n[0x520+3+i]=3
            fr=n.step()
        x0=max(0,px-80); y0=max(0,py-70)
        out.append(Image.fromarray(np.array(fr)).crop((x0,y0,x0+160,y0+60)).resize((320,120),Image.NEAREST))
    return out
if __name__=='__main__':
    names=sys.argv[1:]
    sheet=Image.new('RGB',(320*len(names),120*6),(0,0,0))
    for c,r in enumerate(names):
        for lv,im in enumerate(strips(r)): sheet.paste(im,(c*320,lv*120))
    sheet.save('/tmp/palcmp.png'); print('ok')
