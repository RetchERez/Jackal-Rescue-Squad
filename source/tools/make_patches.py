#!/usr/bin/env python3
"""Make IPS + BPS patches from stock/patched ROMs and verify by re-applying.  Usage: make_patches.py stock.nes patched.nes outdir [name-suffix, e.g. _NoColorChanges]"""
import sys, zlib, struct, os
def crc(b): return zlib.crc32(b) & 0xFFFFFFFF
def ips(src, dst):
    assert len(src) == len(dst)
    out = bytearray(b'PATCH'); i = 0
    while i < len(src):
        if src[i] != dst[i]:
            j = i
            while j < len(src) and src[j] != dst[j] and j - i < 0xFFFF: j += 1
            # merge small gaps
            while j + 4 < len(src) and j - i < 0xFFF0 and any(src[k] != dst[k] for k in range(j, j + 4)):
                j += 1
                while j < len(src) and src[j] != dst[j] and j - i < 0xFFF0: j += 1
            if i == 0x454F46: i -= 1  # never emit offset spelling "EOF"
            out += i.to_bytes(3, 'big') + (j - i).to_bytes(2, 'big') + dst[i:j]
            i = j
        else: i += 1
    return bytes(out + b'EOF')
def apply_ips(src, p):
    d = bytearray(src); i = 5
    while p[i:i+3] != b'EOF':
        off = int.from_bytes(p[i:i+3], 'big'); n = int.from_bytes(p[i+3:i+5], 'big'); i += 5
        assert n > 0; d[off:off+n] = p[i:i+n]; i += n
    return bytes(d)
def vlq(n):
    o = bytearray()
    while True:
        x = n & 0x7F; n >>= 7
        if n: o.append(x); n -= 1
        else: o.append(0x80 | x); return bytes(o)
def bps(src, dst):
    assert len(src) == len(dst)
    o = bytearray(b'BPS1') + vlq(len(src)) + vlq(len(dst)) + vlq(0)
    i = 0
    while i < len(dst):
        j = i
        if src[i] == dst[i]:
            while j < len(dst) and src[j] == dst[j]: j += 1
            o += vlq(((j - i - 1) << 2) | 0)          # SourceRead
        else:
            while j < len(dst) and src[j] != dst[j]: j += 1
            o += vlq(((j - i - 1) << 2) | 1) + dst[i:j]  # TargetRead
        i = j
    o += struct.pack('<I', crc(src)) + struct.pack('<I', crc(dst))
    o += struct.pack('<I', crc(bytes(o)))
    return bytes(o)
def unvlq(p, i):
    d = 0; s = 1
    while True:
        x = p[i]; i += 1; d += (x & 0x7F) * s
        if x & 0x80: return d, i
        s <<= 7; d += s
def apply_bps(src, p):
    assert p[:4] == b'BPS1' and crc(p[:-4]) == struct.unpack('<I', p[-4:])[0]
    i = 4; ss, i = unvlq(p, i); ts, i = unvlq(p, i); ms, i = unvlq(p, i); i += ms
    assert ss == len(src) and crc(src) == struct.unpack('<I', p[-12:-8])[0]
    out = bytearray()
    while i < len(p) - 12:
        v, i = unvlq(p, i); act = v & 3; n = (v >> 2) + 1
        if act == 0: out += src[len(out):len(out)+n]
        elif act == 1: out += p[i:i+n]; i += n
        else: raise SystemExit('unsupported BPS action')
    assert len(out) == ts and crc(out) == struct.unpack('<I', p[-8:-4])[0]
    return bytes(out)
if __name__ == '__main__':
    s = open(sys.argv[1], 'rb').read(); d = open(sys.argv[2], 'rb').read(); od = sys.argv[3]; var = sys.argv[4] if len(sys.argv) > 4 else ''; os.makedirs(od, exist_ok=True)
    assert s[:16] == d[:16], 'header changed'
    for tag, a, b in (('', s, d), ('_headerless', s[16:], d[16:])):
        pi = ips(a, b); pb = bps(a, b)
        assert apply_ips(a, pi) == b and apply_bps(a, pb) == b
        open(f'{od}/Jackal_RescueSquad_v1.0{var}{tag}.ips', 'wb').write(pi); open(f'{od}/Jackal_RescueSquad_v1.0{var}{tag}.bps', 'wb').write(pb)
        print(tag or 'headered', 'src CRC32 %08X -> out CRC32 %08X' % (crc(a), crc(b)), 'ips', len(pi), 'bps', len(pb), 'verified by re-applying')
