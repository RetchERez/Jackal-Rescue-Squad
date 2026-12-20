# No Color Changes variant: pickup of POW with role in attr bits 2-3; also visual check that POWs stay green
from t_roles import *
import sys
ROM=sys.argv[1]
def pk(n,role,sd5=0,frames=30):
    k=5
    for f in range(frames):
        spawn(n,k,0x96,n[0x5B0],n[0x570],3,role<<2) if f==0 else None
        n[0x560+k]=n[0x570]; n[0x710+k]=n[0x5B0]; n[0x6F0+k]=0; n[0x6A0+k]=sd5; n[0x720+k]=0x96; n[0x520+k]=3
        n.step()
        if n[0x54]>0: return True
    return False
for role in (1,2,3,0):
    n=fresh(ROM); ok=pk(n,role); print('POW role bits',role,'picked up',ok,'passengers',n[0x54],'role $90 =',n[0x90],'jeep attr',n[0x550])
n=fresh(ROM); ok=pk(n,2,sd5=1); print('flashing POW role2: passengers',n[0x54],'role',n[0x90])
