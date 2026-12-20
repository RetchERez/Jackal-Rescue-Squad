from t_spec import *
import sys
ROM=sys.argv[1] if len(sys.argv)>1 else PAT
STOCK='/home/claude/work/rom/jackal_ines1.nes'
def fresh(rom=ROM):
    n=load(rom); run(n,5); return n
def drop_pow(n,pal,sd5=0):
    k=5
    jx=n[0x5B0]; jy=n[0x570]
    spawn(n,k,0x96,jx+0,jy,3,pal); n[0x6A0+k]=sd5; n[0x6B0+k]=0x80
    n[0x710+k]=(jx+n[0x03]) &255 if False else n[0x710+k]
    return k
def pickup(n,pal,sd5=0,frames=30):
    # place POW exactly on the jeep (absolute position = jeep screen pos + scroll)
    k=5
    scroll=n[0xFD] if False else 0
    spawn(n,k,0x96,0,0,3,pal)
    for f in range(frames):
        n[0x560+k]=n[0x570]; 
        # absolute horiz = jeep screen x + ScreenLeftScrollPosition; find via existing sprite math: use same as jeep abs by reading jeep's HorizPosition
        n[0x710+k]=n[0x5B0]; n[0x6F0+k]=0; n[0x6A0+k]=sd5; n[0x720+k]=0x96; n[0x520+k]=3
        n.step()
        if n[0x54]>0: return True
    return False
if __name__=='__main__':
    for pal in (1,2,3,0):
        n=fresh(); ok=pickup(n,pal)
        print('POW palette',pal,'picked up',ok,'passengers',n[0x54],'role $90 =',n[0x90],'jeep gfx attr',n[0x550])
    # flashing power-up POW never grants a role
    n=fresh(); ok=pickup(n,2,sd5=1); print('flashing POW pal2: passengers',n[0x54],'role',n[0x90],'weapon',n[0x50])
    # second specialist while holding a role is ordinary
    n=fresh(); pickup(n,1); r1=n[0x90]; n[0x54]=0; pickup(n,3); print('second specialist: role stays',r1,'->',n[0x90])
