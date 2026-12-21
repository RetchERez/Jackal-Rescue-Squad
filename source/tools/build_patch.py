#!/usr/bin/env python3
"""Build Jackal: Rescue Squad from a user-supplied stock ROM.
usage: build_patch.py <stock.nes> <out.nes> [asm6f]
Verifies the stock ROM and every hooked byte before writing; never modifies the input."""
import sys, zlib, subprocess, os, tempfile, hashlib
SRC_CRC_PRG = 0x1D5B03A5
here = os.path.dirname(os.path.abspath(__file__))
asm = os.path.join(here, '..', 'patch', 'rescue_squad.asm')
stock, out = sys.argv[1], sys.argv[2]
asm6 = sys.argv[3] if len(sys.argv) > 3 else 'asm6f'
rom = bytearray(open(stock, 'rb').read())
assert rom[:4] == b'NES\x1a' and len(rom) == 131088, 'not a 128KB iNES file'
prg = bytes(rom[16:])
assert zlib.crc32(prg) == SRC_CRC_PRG, 'PRG CRC32 mismatch - not Jackal (USA)'
def off(bank, addr): return 16 + bank * 0x4000 + (addr & 0x3FFF)
def fixed(addr): return off(7, addr)
# assemble new code (asm6f writes the listing next to the source, so work in a temp copy)
import re, shutil
with tempfile.TemporaryDirectory() as t:
    NOCOLOR = int(os.environ.get('NOCOLOR', '0'))
    open(os.path.join(t, 'rs.asm'), 'w').write('NOCOLOR = %d\n' % NOCOLOR + open(asm).read())
    r = subprocess.run([asm6, '-l', 'rs.asm', 'rs.bin'], capture_output=True, text=True, cwd=t)
    if r.returncode: sys.exit(r.stdout + r.stderr)
    code = open(os.path.join(t, 'rs.bin'), 'rb').read()
    labels = {}
    for line in open(os.path.join(t, 'rs.lst')):
        m = re.match(r'^([0-9A-F]{5})\s+([A-Za-z_][A-Za-z0-9_]*):', line)
        if m: labels[m.group(2)] = int(m.group(1), 16) & 0xFFFF
base = 0xFDD2
assert base + len(code) <= 0xFFFA, 'new code overflows free space'
assert all(b == 0xFF for b in rom[fixed(base):fixed(base) + len(code)]), 'free space not blank'
rom[fixed(base):fixed(base) + len(code)] = code
def L(n): return labels[n]
hooks = [
  # (bank, addr, expected stock bytes, replacement)
  (7, 0xDC18, '8D6D07',            lambda: bytes([0x20, L('RoleLevelInit') & 255, L('RoleLevelInit') >> 8])),
  (6, 0x9916, 'A900850F',          lambda: bytes([0x20, L('RoleSpawnPal') & 255, L('RoleSpawnPal') >> 8, 0xEA])),
  (7, 0xE581, 'B954001869019954 00'.replace(' ',''), lambda: bytes([0x20, L('RolePickup') & 255, L('RolePickup') >> 8] + [0xEA] * 6)),
  (7, 0xE9B2, 'D654F660',          lambda: bytes([0x20, L('RoleUnload') & 255, L('RoleUnload') >> 8, 0xEA])),
  (1, 0x815B, '8A1869C4AA',        lambda: bytes([0x20, L('RoleHud') & 255, L('RoleHud') >> 8, 0xEA, 0xEA])),
  (7, 0xE5B7, 'B95200',            lambda: bytes([0x20, L('RoleArmor') & 255, L('RoleArmor') >> 8])),
  (7, 0xECD8, 'A90095 54'.replace(' ',''), lambda: bytes([0x20, L('RoleDeath') & 255, L('RoleDeath') >> 8, 0xEA])),
  (7, 0xED48, '207ACCA9FA',        lambda: bytes([0x20, L('RoleGun') & 255, L('RoleGun') >> 8, 0xEA, 0xEA])),
  (7, 0xEE14, 'A928A43A',          lambda: bytes([0x20, L('RoleGrenade') & 255, L('RoleGrenade') >> 8, 0xEA])),
  (7, 0xEFF0, 'A916A43A',          lambda: bytes([0x20, L('RoleBazooka') & 255, L('RoleBazooka') >> 8, 0xEA])),
]
for bank, addr, exp, rep in hooks:
    p = off(bank, addr); e = bytes.fromhex(exp); r = rep()
    assert len(r) == len(e), (hex(addr), len(r), len(e))
    assert bytes(rom[p:p + len(e)]) == e, 'stock bytes differ at %X: %s' % (addr, rom[p:p + len(e)].hex())
    rom[p:p + len(e)] = r
open(out, 'wb').write(rom)
print('built', out, 'size', len(rom), 'crc32 %08X' % zlib.crc32(bytes(rom)), 'new code', len(code), 'bytes, free left', 0xFFFA - base - len(code))
