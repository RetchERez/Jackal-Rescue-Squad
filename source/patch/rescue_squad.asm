; Jackal: Rescue Squad - new code, lives in fixed bank 7 free space ($FDD2-$FFF9)
; By RetchERezzed.  Assembled with asm6f; bytes are merged into the stock ROM by tools/build_patch.py.
; RAM: $90 = jeep 1 role, $91 = jeep 2 role, $92 = specialist candidate counter.
; Role codes (== POW sprite palette): 1 Gunner (brown), 2 Mechanic (steel gray), 3 Demolition (red/orange)

subZeroOutSpriteSpeed   = $CC7A
subSetJeepSpeedToZero   = $EA4A
subInitiateSoundClip    = $C36B
RoleP1                  = $90
RoleP2                  = $91
RoleCounter             = $92
RoleGlyph               = $93   ; role whose letter is currently loaded into the spare sprite tile pair ($1FE0)
PPUBufLen               = $21
JeepPOWCount            = $54
JeepPOWDropoffCount     = $60
JeepIFrameTimer         = $52
JeepGraphicsAttributes  = $0550
SpriteData2             = $0670
SpriteData4             = $0690
SpriteData5             = $06A0
SpriteGfxAttr           = $0540
CurrentLevel            = $30
BossLock                = $3A
ArmorIFrames            = $50

	base $FDD2

; --- level start: clear roles and counter (replaces STA Level6BossTankScroll_Next, A=0) ---
RoleLevelInit:
	STA $076D
	STA RoleP1
	STA RoleP2
	STA RoleCounter
	STA RoleGlyph
	RTS

; --- POW spawn: choose palette (== role) for the last POW of ordinary buildings, about every other building ---
RoleSpawnPal:
	LDA SpriteData5,X
	BNE rsp_plain
	LDA SpriteData4,X
	CMP #$01
	BNE rsp_plain
	LDA SpriteData2,X       ; decision already made for this building (spawn retry)?
	BNE rsp_have
	INC RoleCounter
	LDA RoleCounter
	LSR                     ; carry = odd count => specialist
	BCC rsp_none
	CLC
	ADC CurrentLevel        ; vary the starting role by stage
rsp_mod:
	CMP #$03
	BCC rsp_done
	SBC #$03
	BCS rsp_mod
rsp_done:
	CLC
	ADC #$01                ; role/palette 1..3
	ORA #$80
	STA SpriteData2,X
	BNE rsp_have
rsp_none:
	LDA #$80
	STA SpriteData2,X
rsp_have:
	LDA SpriteData2,X
	AND #$03
	IF NOCOLOR
	ASL                     ; No Color Changes: role rides in unused OAM attribute bits 2-3 (PPU ignores them), palette stays 0 (green)
	ASL
	ENDIF
	STA $0F
	RTS
rsp_plain:
	LDA #$00
	STA $0F
	RTS

; --- POW pickup: original passenger count +1, then grant role if this is a marked specialist and the jeep has none ---
RolePickup:
	LDA JeepPOWCount,Y
	CLC
	ADC #$01
	STA JeepPOWCount,Y
	LDA SpriteData5,X
	AND #$01
	BNE rpk_done            ; flashing weapon-upgrade POW is never a specialist
	LDA SpriteGfxAttr,X
	IF NOCOLOR
	AND #$0C
	LSR
	LSR
	ELSE
	AND #$03
	ENDIF
	BEQ rpk_done
	LDA RoleP1,Y
	BNE rpk_done
	LDA SpriteGfxAttr,X
	IF NOCOLOR
	AND #$0C
	LSR
	LSR
	ELSE
	AND #$03
	ENDIF
	STA RoleP1,Y
rpk_done:
	RTS

; --- helipad unload: original DEC/INC, role ends when the jeep is empty ---
RoleUnload:
	DEC JeepPOWCount,X
	INC JeepPOWDropoffCount,X
	LDA JeepPOWCount,X
	BNE ru_done
	STA RoleP1,X
ru_done:
	RTS

; --- jeep death: original clear of passenger count, plus role ---
RoleDeath:
	LDA #$00
	STA JeepPOWCount,X
	STA RoleP1,X
	RTS

; --- Mechanic armor: first hit that would destroy the jeep is absorbed ---
RoleArmor:
	LDA JeepIFrameTimer,Y
	BNE ra_done             ; invulnerable: the hit is ignored as in stock, armor is kept
	LDA RoleP1,Y
	CMP #$02
	BNE ra_zero
	LDA #$00
	STA RoleP1,Y
	LDA #$15
	JSR subInitiateSoundClip
	LDA #ArmorIFrames
	STA JeepIFrameTimer,Y
	RTS                     ; A != 0 -> caller's BNE skips the death
ra_zero:
	LDA #$00                ; no armor, not invulnerable: stock death path
ra_done:
	RTS

; --- Gunner: faster bullet (-7 px/frame instead of -6) ---
RoleGun:
	JSR subZeroOutSpriteSpeed
	LDA RoleP1
	CPX #$03
	BCC rg_chk
	LDA RoleP2
rg_chk:
	CMP #$01
	BNE rg_norm
	LDA #$F9
	RTS
rg_norm:
	LDA #$FA
	RTS

; --- Demolition: longer grenade / bazooka flight ---
RoleGrenade:
	LDA #$28
	LDY RoleP1,X
	CPY #$03
	BNE rgr_x
	LDA #$32
rgr_x:
	LDY BossLock
	RTS
RoleBazooka:
	LDA #$16
	LDY RoleP1,X
	CPY #$03
	BNE rbz_x
	LDA #$1B
rbz_x:
	LDY BossLock
	RTS

; --- HUD role letter: drawn right of the lives counter for the player whose score/lives are showing ---
; Hooked after the lives digit sprite is written. Does the original "next OAM slot" step itself.
RoleHud:
	TXA
	CLC
	ADC #$C4
	TAX
	LDA $17                 ; sprite slots left; keep at least 2 so the caller's DEC $17 never wraps
	CMP #$03
	BCC rh_done
	LDY $08                 ; 0 = jeep 1 shown, 1 = jeep 2 shown
	LDA RoleP1,Y
	BEQ rh_done
	CMP RoleGlyph
	BEQ rh_draw
	JSR RoleUpload
	LDA RoleGlyph
	BEQ rh_done             ; no room in the PPU queue this frame - retry next frame
rh_draw:
	LDA $0C
	STA $0200,X
	LDA #$FF                ; spare 8x16 tile pair (never drawn by the game)
	STA $0201,X
	LDA $08
	STA $0202,X
	LDA $09
	CLC
	ADC #$18
	STA $0203,X
	TXA
	CLC
	ADC #$C4
	TAX
	DEC $17
rh_done:
	RTS

; --- queue a 32-byte write of the role's letter into CHR $1FE0 (A = role 1..3); keeps X ---
RoleUpload:
	STA RoleGlyph
	TXA
	PHA
	LDX PPUBufLen
	CPX #$50
	BCC ru_room
	LDA #$00
	STA RoleGlyph
	BEQ ru_out
ru_room:
	LDA #$03                ; update type 3: byte count follows
	STA $0770,X
	INX
	LDA #$1F
	STA $0770,X
	INX
	LDA #$E0
	STA $0770,X
	INX
	LDA #$20
	STA $0770,X
	INX
	LDA RoleGlyph
	SEC
	SBC #$01
	ASL
	ASL
	ASL
	ASL
	TAY
ru_cp:
	LDA RoleGlyphData,Y
	STA $0770,X
	INX
	INY
	TYA
	AND #$0F
	BNE ru_cp
	LDA #$00                ; bottom tile blank
	LDY #$10
ru_z:
	STA $0770,X
	INX
	DEY
	BNE ru_z
	LDA #$FF
	STA $0770,X
	INX
	LDA #$00
	STA $0770,X
	STX PPUBufLen
ru_out:
	PLA
	TAX
	RTS

; letters: plane 0 = outline/shadow, plane 1 = letter core; 1 = G(unner), 2 = M(echanic), 3 = D(emolition)
RoleGlyphData:
	db $7E,$FF,$FF,$FF,$FF,$FF,$FF,$7E,$3C,$66,$60,$6E,$66,$66,$3C,$00
	db $F7,$FF,$FF,$FF,$FF,$F7,$F7,$F7,$63,$77,$7F,$6B,$63,$63,$63,$00
	db $FE,$FF,$FF,$F7,$F7,$FF,$FF,$FE,$7C,$66,$63,$63,$63,$66,$7C,$00
