import sys,re,zlib
def parse_ips(p):
    d=open(p,'rb').read(); assert d[:5]==b'PATCH'
    i=5;recs=[]
    while d[i:i+3]!=b'EOF':
        off=int.from_bytes(d[i:i+3],'big');ln=int.from_bytes(d[i+3:i+5],'big');i+=5
        if ln==0:
            rl=int.from_bytes(d[i:i+2],'big');v=d[i+2:i+3];i+=3;recs.append((off,v*rl))
        else:
            recs.append((off,d[i:i+ln]));i+=ln
    return recs
ips,rom,nldir=sys.argv[1],sys.argv[2],sys.argv[3]
recs=parse_ips(ips)
maxend=max(o+len(b) for o,b in recs); minoff=min(o for o,b in recs)
print("IPS records:",len(recs),"bytes:",sum(len(b) for o,b in recs),"offset range",hex(minoff),"-",hex(maxend))
base=open(rom,'rb').read()
hdr=16
orig=bytearray(base); new=bytearray(base)
for o,b in recs:
    if o+len(b)>len(new): new.extend(b'\0'*(o+len(b)-len(new)))
    new[o:o+len(b)]=b
print("patched size",len(new),"orig size",len(base),"CRC32 %08X"%(zlib.crc32(bytes(new))&0xffffffff))
chg=[i for i in range(min(len(orig),len(new))) if orig[i]!=new[i]]
print("bytes actually changed vs user ROM (applied with header offsets as-is):",len(chg))
# per bank summary (PRG offset = file offset-16)
from collections import Counter
c=Counter(((i-hdr)//0x4000) for i in chg if i>=hdr)
print("changed bytes per PRG bank:",dict(sorted(c.items())), " in header:",sum(1 for i in chg if i<hdr))
# planned zones in bank 7 (fixed) from name list
labs=[]
for l in open(f"{nldir}/try.nes.7.nl"):
    m=re.match(r"\$([0-9A-F]{4})#([^#]+)#",l)
    if m: labs.append((int(m[1],16),m[2]))
labs.sort()
want=["POWPickedUp","JeepNormalState","JeepCollisionState","subProcessJeepBullet","JeepBulletState2","JeepGrenadeState3","JeepBazookaState3","JeepDeadState","lblJeepDeathByCollision","JeepExplodingState"]
zones=[]
for n in want:
    for k,(a,nm) in enumerate(labs):
        if nm==n:
            end=labs[k+1][0] if k+1<len(labs) else a+0x40
            zones.append((n,a,min(end,a+0x120)));break
zones.append(("fixed-bank free space",0xFDD2,0xFFFA))
print("\nOverlap of War Safari changes with planned v1.0 hook zones (fixed bank):")
bad=0
for n,a,e in zones:
    fo=hdr+7*0x4000+(a-0xC000); fe=hdr+7*0x4000+(e-0xC000)
    hit=[i for i in chg if fo<=i<fe]
    bad+=len(hit)
    print(f"  {n:26s} ${a:04X}-${e-1:04X}: {len(hit)} changed bytes", "" if not hit else "at "+", ".join("$%04X"%(0xC000+i-hdr-7*0x4000) for i in hit[:8]))
fixed=[i for i in chg if i>=hdr+7*0x4000]
print("all War Safari changes inside fixed bank:",len(fixed),("at $"+", $".join("%04X"%(0xC000+i-hdr-7*0x4000) for i in fixed[:20]) if fixed else ""))
print("TOTAL overlap bytes:",bad)
open("/tmp/ws_changed.txt","w").write("\n".join(str(i) for i in chg))
