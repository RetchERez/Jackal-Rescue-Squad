from harness import *
e=mk()
run(e,200); shot(e,'/tmp/s0.png')
for i in range(3):
    run(e,5,START); run(e,60)
shot(e,'/tmp/s1.png')
run(e,400); shot(e,'/tmp/s2.png')
print([hex(e.ram[a]) for a in range(0x50,0x5c)])
