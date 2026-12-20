JACKAL: RESCUE SQUAD  v1.0            By RetchERezzed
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
Jackal (USA).nes   CRC32 B9950F4D   SHA-256 cef0fe040f4149f2aeddc5706b5d032e5769a55e27cf3fa696e808ff3496598e   (131,088 bytes, NES 2.0 header)
(PRG-only CRC32 1D5B03A5. Dumps with a standard iNES header also work with the IPS; the BPS needs the exact CRC.)

PATCHES   (apply with Floating IPS / Lunar IPS / beat; keep your original ROM; use ONE of the two versions)
 NORMAL (specialist POWs are brown / gray / red):
 Jackal_RescueSquad_v1.0.ips / .bps               for the 131,088-byte file above
 Jackal_RescueSquad_v1.0_headerless.ips / .bps    for ROMs with the 16-byte header removed (131,072 bytes, CRC32 1D5B03A5)
 NO COLOR CHANGES (every POW keeps the stock green; only the HUD letter shows the role, and a specialist is not recognisable until picked up):
 Jackal_RescueSquad_v1.0_NoColorChanges.ips / .bps
 Jackal_RescueSquad_v1.0_NoColorChanges_headerless.ips / .bps
Normal, patched ROM (headered): CRC32 A8ADDA29   SHA-256 5daac4fc51aa98b43034874d95a8b45a8e9b0b531e821f091d7278dd74f7f93f
Normal, patched ROM (headerless): CRC32 0C63D6C1
No Color Changes, patched ROM (headered): CRC32 B1C1E32B   SHA-256 0ffc0c3281d68486492658f4ad1720ce325748ce909c4c6302081e9114f508fe
No Color Changes, patched ROM (headerless): CRC32 150FEFC3
Dumps with the iNES 1.0 header (CRC32 2E52D091) also work: use the IPS (the headered BPS wants B9950F4D); the patched file is then 3F6A05F5 (normal) / 26063CF7 (No Color). See docs/HASHES.txt.
Patch file CRC32s are listed in HASHES.txt. ROM size does not change.

KNOWN LIMITATIONS (see docs/KNOWN_ISSUES.txt and docs/TEST_REPORT.txt)
 - Tested in two emulators (cynes in depth, jsnes smoke test), with game values set directly for most stage/boss/continue tests. Not tested on real hardware.
 - Normal version: gray and brown specialists are hard to see on gray roads / brown dirt (only 4 sprite palettes exist); use the HUD letter (or the No Color Changes version).
 - The letter sits right of the lives counter (no room below it). It uses one unused sprite tile pair.
 - Mechanic armor absorbs any hit that would kill you (code audit: every jeep death is a collision with an enemy, bullet, explosion or boss object; terrain cannot kill). Tested in the emulator with a forced hit only.
 - War Safari hack: IPS applied on top of it loads all six stages and the letter works (emulator smoke test only); apply with the IPS, not the BPS.

INCLUDED: source/ (new code, build + patch tools, tests; run the build commands below from inside source/), docs/ (changelog, issues, hashes, test report), media/.
BUILD: needs python3, asm6f, and your own Jackal (USA).nes:   python3 -I tools/build_patch.py "Jackal (USA).nes" out.nes /path/to/asm6f
       then python3 tools/make_patches.py "Jackal (USA).nes" out.nes dist
       No Color Changes: set NOCOLOR=1 for build_patch.py, then make_patches.py ... dist _NoColorChanges
No ROM, BIOS, emulator or copyrighted assets are included.
CREDITS: Jackal (c) Konami. Address research used RayofJay's public Jackal disassembly. Hack by RetchERezzed.
STATUS: release candidate; not yet play-tested by the author of the hack.
CHANGELOG: v1.0 - first release.
