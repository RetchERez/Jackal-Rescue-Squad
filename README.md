# Jackal: Rescue Squad

A ROM hack of Jackal (USA, NES) by RetchERezzed. Some rescued POWs are volunteer specialists, and each one gives your jeep a bonus while he is aboard.

![Specialist roles in action](media/jackal_rescue_squad_roles.gif)

## Specialists

- **G Gunner** (brown POW): bullets travel about 17% farther
- **M Mechanic** (gray POW): one-hit armor that absorbs the next hit that would destroy the jeep
- **D Demolition** (red POW): grenades and bazookas fly about 25% farther
- A letter beside the lives counter shows which role you have
- Roughly every other POW building releases a specialist as its last POW
- Only one role at a time, no easy mode, no extra lives
- The role ends when the jeep is empty at the helipad or when you die

| | |
|---|---|
| ![POW colours](media/pic1_pow_palettes.png) | ![Role letter on the HUD](media/pic5_hud_role_letter.png) |
| ![Gunner reach](media/pic2_gunner_reach.png) | ![Demolition reach](media/pic3_demolition_reach.png) |
| ![Mechanic before the hit](media/pic4a_mechanic_before_hit.png) | ![Mechanic armor absorbing the hit](media/pic4b_mechanic_armor_flash.png) |

![POW colours by stage](media/pic6_pow_colours_by_stage.png)

## Patching

You need your own copy of Jackal (USA).nes (iNES header, 131,088 bytes, CRC32 2E52D091 or B9950F4D). Apply one of these with Floating IPS, Lunar IPS or beat:

- `Jackal_RescueSquad_v1.0.ips` or `.bps`: specialist POWs are brown, gray and red
- `Jackal_RescueSquad_v1.0_NoColorChanges.ips` or `.bps`: every POW stays green, only the HUD letter shows the role
- `_headerless` versions are for ROMs without the 16-byte header

The ROM size does not change. See [readme.txt](readme.txt) and the `docs` folder for hashes, known issues and build steps.

## Compatibility

Not compatible with Jackal Wingman v1.1. Both patches use the same code space, so apply only one of them.

No ROM or copyrighted assets are included. Jackal is a Konami game. Address research used RayofJay's public Jackal disassembly. Code and patches are MIT licensed.
