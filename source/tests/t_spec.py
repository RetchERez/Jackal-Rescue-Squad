import sys
from cy import *
from t_regress import load
PAT='/tmp/rescue_ines1.nes'
def spawn(n,k,oid,x,y,state=0,gfx=0,hp=1,hit=0x73):
    n[0x720+k]=oid; n[0x520+k]=state
    n[0x710+k]=x&255; n[0x6F0+k]=x>>8; n[0x560+k]=y; n[0x700+k]=0
    n[0x730+k]=hit; n[0x740+k]=hp; n[0x540+k]=gfx
    for base in (0x660,0x670,0x680,0x690,0x6A0,0x6B0,0x6D0): n[base+k]=0
def pows(n):
    out=[]
    for k in range(16):
        if (n[0x720+k]&0x7F)==0x16: out.append((k,n[0x540+k]&3,n[0x560+k],n[0x710+k]))
    return out
if __name__=='__main__':
    rom=sys.argv[1] if len(sys.argv)>1 else PAT
    for lvl_off in range(3):
        n=load(rom); run(n,5); n[0x30]=lvl_off   # RAM-assisted: CurrentLevel for role-order check only
        n[0x92]=0
        seen=[]
        for bi in range(4):                      # four consecutive 4-POW buildings
            spawn(n,2+bi,0x9C,0x40+bi*0x30,0x40,0,0)
        for f in range(900):
            n.step()
            for p in pows(n):
                if p[0] not in [s[0] for s in seen]: seen.append(p+(f,))
        print('level',lvl_off,'POWs seen (slot,palette,y,x,frame):',seen,'counter',n[0x92])
