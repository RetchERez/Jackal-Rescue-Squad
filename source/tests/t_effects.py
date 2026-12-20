from t_roles import *
def tint_test():
    for role in (0,1,2,3):
        n=fresh(); run(n,200); n[0x90]=role; run(n,5); print('tint role',role,'-> jeep1 gfx attr',n[0x550],'(iframe',n[0x52],')')
    n=fresh(); run(n,200); n[0x91]=1; n[0x531]=n[0x531]; print('(P2 inactive in 1P, skipped)')
def gun_test(rom,role):
    n=load(rom); run(n,10); n[0x90]=role
    n.controller=B; n.step(); n.step(); n.controller=0
    ys=[]
    for f in range(40):
        n.step()
        if n[0x534]: ys.append(n[0x574])
    return ys[0]-min(ys)
def gren_test(rom,role,tier):
    n=load(rom); run(n,10); n[0x50]=tier; n[0x90]=role
    n.controller=A; n.step(); n.step(); n.controller=0
    ys=[]; rec=0
    for f in range(400):
        n.step(); ys.append(n[0x578])
        if f>3 and n[0x538]==0: rec=f+3; break
    return max(ys)-min(ys),rec
if __name__=='__main__':
    tint_test()
    print('gun reach: stock',gun_test(STOCK,0),'| patched no role',gun_test(ROM,0),'| Gunner',gun_test(ROM,1),'| Mechanic',gun_test(ROM,2),'| Demolition',gun_test(ROM,3))
    for tier in (0,1):
        print('main weapon tier',tier,'(reach,recovery): stock',gren_test(STOCK,0,tier),'| no role',gren_test(ROM,0,tier),'| Gunner',gren_test(ROM,1,tier),'| Mechanic',gren_test(ROM,2,tier),'| Demolition',gren_test(ROM,3,tier))
