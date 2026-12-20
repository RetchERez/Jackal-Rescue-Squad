from t_roles import *
# 1. helipad unload clears role only when the jeep is empty
n=load(ROM); run(n,200); n[0x90]=1; n[0x54]=3; n[0x5A]=1; n[0x5C]=1
trace=[]
for f in range(600):
    n.step()
    if not trace or trace[-1][1:]!=(n[0x54],n[0x90],n[0x60]): trace.append((f,n[0x54],n[0x90],n[0x60]))
print('unload trace (frame, passengers, role, rescued):',trace[:8])
# 2. new game clears roles: poke garbage at title, start game, check
n=mk(ROM); run(n,100); n[0x90]=3; n[0x91]=2; n[0x92]=5
run(n,6,START)
for t in range(1400): run(n,1)
print('after starting a new game: roles',n[0x90],n[0x91],'counter',n[0x92],'level',n[0x30],'state',hex(n[0x530]))
