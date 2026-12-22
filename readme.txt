JACKAL: RESCUE SQUAD  v1.0 FINAL            By RetchERezzed
A ROM hack of Jackal (USA, NES, Konami 1988).

WHAT IT DOES
Some rescued POWs are volunteer specialists. In the normal version their uniform colour tells you which kind. Pick one up and carry him to the helipad as normal;
while he is aboard (until his last fellow passenger is unloaded, or you die) you get a modest bonus. Only one specialist bonus at a time.
A big letter beside your lives counter shows which one you have: G, M or D.
  G  Gunner      (brown POW)  - your bullets travel about 17% farther. Same fire rate.
  M  Mechanic    (gray POW)   - one-hit armor: the next enemy hit is absorbed (you keep your weapon and passengers), then it is spent.
  D  Demolition  (red POW)    - your grenade/bazooka flies about 25% farther.
Roughly every other POW building releases a specialist as its last POW; the role order varies by stage. No easy mode, no extra lives.

REQUIRED ROM
Jackal (USA).nes   iNES 1.0 header: CRC32 2E52D091 (131,088 bytes)   or the NES 2.0 header dump CRC32 B9950F4D (SHA-256 cef0fe040f4149f2aeddc5706b5d032e5769a55e27cf3fa696e808ff3496598e)
PRG-only CRC32 1D5B03A5 in both. Use the IPS on either dump; the headered BPS needs the 2E52D091 dump.

PATCHES   (apply with Floating IPS / Lunar IPS / beat; keep your original ROM; use ONE of the two versions)
 NORMAL (specialist POWs are brown / gray / red):
 Jackal_RescueSquad_v1.0.ips / .bps               for the 131,088-byte file above
 Jackal_RescueSquad_v1.0_headerless.ips / .bps    for ROMs with the 16-byte header removed (131,072 bytes, CRC32 1D5B03A5)
 NO COLOR CHANGES (every POW keeps the stock green; only the HUD letter shows the role, and a specialist is not recognisable until picked up):
 Jackal_RescueSquad_v1.0_NoColorChanges.ips / .bps
 Jackal_RescueSquad_v1.0_NoColorChanges_headerless.ips / .bps
Normal, patched ROM (2E52D091 source): CRC32 6ED52C41   SHA-256 4a4a56512521f6458e684b603be92a374360b0370d4d3e543a69e7a7c17bb900   (headerless CRC32 5DDCFF75)
No Color Changes, patched ROM (2E52D091 source): CRC32 3328FDF2   SHA-256 0870a173649ae659f767dad5e6982bc89bd7c7f10aac1178bc8ae005aa20ef8c   (headerless CRC32 00212EC6)
Patch file CRC32s are listed in docs/HASHES.txt. ROM size does not change.

KNOWN LIMITATIONS (see docs/KNOWN_ISSUES.txt)
 - Normal version: gray and brown specialists are hard to see on gray roads / brown dirt (only 4 sprite palettes exist); use the HUD letter (or the No Color Changes version).
 - The letter sits right of the lives counter (no room below it). It uses one unused sprite tile pair.
 - Mechanic armor absorbs any hit that would kill you (code audit: every jeep death is a collision with an enemy, bullet, explosion or boss object; terrain cannot kill). 
 - War Safari hack: IPS applied on top of it loads all six stages and the letter works; apply with the IPS, not the BPS.

COMPATIBILITY
Do not combine this patch with other Jackal patches that add code to the end of the last PRG bank ($FDD2-$FFF9) or that change the same
routines. Jackal Wingman v1.1 (drmDev) is one: its code also starts at $FDD1 and runs to $FF05 and $FF90-$FFE5, so the two overwrite each
other and the game will not run. Apply only one of them. A combined build would need this patch's code moved elsewhere; none is provided.
Patches that only change graphics, text or data outside those areas are not affected.

INCLUDED: source/ (new code, build + patch tools; run the build commands below from inside source/), docs/ (changelog, issues, hashes), media/.
BUILD: needs python3, asm6f, and your own Jackal (USA).nes:   python3 -I tools/build_patch.py "Jackal (USA).nes" out.nes /path/to/asm6f
       then python3 tools/make_patches.py "Jackal (USA).nes" out.nes dist
       No Color Changes: set NOCOLOR=1 for build_patch.py, then make_patches.py ... dist _NoColorChanges
No ROM, BIOS, emulator or copyrighted assets are included.
CREDITS: Jackal (c) Konami. Address research used RayofJay's public Jackal disassembly. Hack by RetchERezzed.
CHANGELOG: v1.0 - first release .
