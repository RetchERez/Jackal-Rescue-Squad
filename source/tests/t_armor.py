from t_roles import *
def hit(n,k=6):
    spawn(n,k,0x07,0,0,2,0,hp=5,hit=0x03)
    for f in range(8):
        n[0x560+k]=n[0x570]; n[0x710+k]=n[0x5B0]; n[0x6F0+k]=0; n[0x720+k]=0x07; n[0x520+k]=2
        n.step()
        if n[0x530]!=1: break
    return n[0x530]
for rom,name in ((STOCK,'stock'),(ROM,'patched')):
    n=load(rom); run(n,200)       # let spawn invulnerability end
    print(name,'no role: iframe',n[0x52],'-> jeep state after hit',hit(n))
n=load(ROM); run(n,200); n[0x90]=2; n[0x54]=2; n[0x50]=2
s=hit(n); print('Mechanic armor: state',s,'role',n[0x90],'iframe',hex(n[0x52]),'weapon',n[0x50],'passengers',n[0x54])
run(n,5)
# second hit while armor iframes still run: protected (same as stock respawn invincibility)
s2=hit(n); print('second hit during armor iframes: state',s2)
n[0x52]=0; run(n,3); s3=hit(n); print('third hit after iframes expire: state',s3,'role',n[0x90],'weapon after death',n[0x50],'passengers',n[0x54])
# death clears other roles
for role in (1,3):
    n=load(ROM); run(n,200); n[0x90]=role; n[0x54]=1; s=hit(n); run(n,40); print('role',role,'death -> role',n[0x90],'passengers',n[0x54],'state',n[0x530])
