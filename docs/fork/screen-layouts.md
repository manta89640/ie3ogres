# Screen layouts for the editor mockups (raw notes)

## status screen

```
Status screen (agent I, partial). Overlays sharing the status header: ov105 (SMStat only), ov109 (SMStat+SMSpCmd+SMEquip), ov94/95 (SMSpCmd).
Top bg: pic2d/menu/msup_bg02.png. addStatic(engine,bg,prio,id,group,x,y,w,h,pal,screen): tiles; source stride = w; PNG tile k (row-major) = screen entry k.
ov105 file table (this+0x84, 12-byte SFileData): 3 f00, 4 f03, 5 f04, 6 f01, 7 f02, 8 f11, 9 f06, 10 f07, 11 f08, 12 f09, 13 f10, 14 f12, 15-18 z01-z04; 19/20 portrait (8x8 tiles, pal 4/5, FUN_ov105_02125d88).
ov105 FUN_02125e74: name canvas at tile (9,1) pal0 bg1; uniform plate f07 ((no-1)*6 entries, 3x2) at (23,4) pal3; LV f08 2x2 at (22,2);
 element z01..z04 4x2 at (27,4) pal 8 (wind/wood) / 9 (fire/earth); position f09 at (27,1) 4x3 stride 0x18 (inconsistent with the 4x8 PAC; ov109 uses (26,0) stride 16 bytes = 4x2);
 GP/TP label f11 3x2 at (9,6) and TP label at (20,6); GP cur right-aligned digit at x=14, max x=18, '/' at x=15 (value -1); TP cur x=25, max x=29, '/' x=26; y=6, digits f04 (file 5) / f03 (file 4), 1x2 tiles, max 999.
 level digits (savedata+0x4a, file 13 = f10) right edge x=25,y=2; gender f12 2x2 at (21,2) (+8 bytes for female).
Digit draw FUN_02125adc(x right edge, y, value, max, file): digit d = entries 2d..2d+1, x decrements; value<=-1 draws entry 10 ('/').
Bonus FUN_02125cb0: sign from f06 1x1 at (x,y+1), digits at x+3, file 6 f01 (+) / 7 f02 (-).
Stats grid not decoded yet: FUN_ov105_0212633c (uses getUnitParam x22, 999 / 999999 caps).
```

## hissatsu screen

```
# Hissatsu screen layout notes (overlay94 / overlay95), worktree /Users/user/Projects/ie3ogres-wt/i

## Overview
- overlay94 and overlay95 are both CommonSubScreen subclasses ("After overlay57" = match), so they draw on the SUB engine
  (part prefix "scup"/"msup" = upper screen during match; sub engine = top LCD in matches).
- ov95 loads unitbase.STR, item.STR, command.STR; ov94 loads unitbase.STR, item.STR, CapsulePoint.dat (no command.STR).
- ov95 part slot tables (rodata):
  ov95_02127D1C (SMSpCmd.SPF parts -> slot index):
    scup_bg00->0, i00->0x0B, i01->0x08, i02->0x0F, i03->0x0C, i04->0x0A, i05->0x1A, i06->0x1C, i07->0x1D,
    i08->0x1E, i09->0x18, n00->0x04, n01->0x05, n02->0x0D, n03->0x1B, n04->0x1F, z00->0x10, z01->0x11,
    z02->0x12, z03->0x13, z04->0x19
  ov95_02127C94 (SMStat.SPF parts -> slot): msup_f00->3, f03->4, f04->5, f11->8, f01->6, f02->7, f06->9, f07->0xA,
    f08->0xB, f09->0xC, f10->0xD, f12->0xF, z01->0x10, z02->0x11, z03->0x12, z04->0x13
- SCUP_BG00 (256x192): portrait box px (8..70, 8..70); name bars right; "そうび" panel left (y 72..), "ひっさつわざ" list right
  x 128..255, header y 72..87, 6 rows of 16 px starting y=88 (88,104,120,136,152,168), right cell x 232..255 per row
  (rows 1-4 brighter blue, rows 5-6 darker).
- ov95 FUN_ov95_02124f20: if [this+0x14]==6 use SMSpCmd table (ov95_02127D1C), else SMStat table. Part slot k -> SFileData at
  this+0x1f4+12k (data ptr at +0). Slot->offset: 0:0x1f4 4:0x224 5:0x230 8:0x254 A:0x26c B:0x278 C:0x284 D:0x290 F:0x2a8
  10:0x2b4 11:0x2c0 12:0x2cc 13:0x2d8 18:0x314 19:0x320 1A:0x32c 1B:0x338 1C:0x344 1D:0x350 1E:0x35c 1F:0x368;
  0x2e4/0x2f0/0x2fc (slots 0x14-0x16) = face, body, body palette (fac/fab/ppu.pkb).

## Shared helpers (ov95)
- FUN_ov95_02125c6c(this, xRight, y, value, max, slot): right-aligned digits from a digit strip, 1x2 tiles (8x16) per digit,
  engine 1, bg 0, prio 0, id 2, group 1, palette 3 (palette 4 if slot==0xD, i.e. n02), screen cell = digit*4 bytes;
  value clamped to max; value <= -1 draws cell 10 (the '/' or blank 11th cell of N00/N01) at xRight. (asm l.1120-1245)
- FUN_ov95_02125f1c(this, x, y): body (0x2f0, fab.pkb) bg1 pal 7, face (0x2e4, fac.pkb) bg0 pal 6, both 8x8 tiles (64x64 px),
  engine 1, prio 0, id 2, group 1. Called with (1,1) => portrait at px (8,8)-(72,72). (l.1305-1368)

## HISSATSU LIST = FUN_ov95_02126a38 (ov95 mode 6, SMSpCmd), top screen (sub engine), asm l.2061-2505
- portrait: FUN_ov95_02125f1c(1,1). Then FUN_ov95_02126008(unit) (header: name etc., decoded below).
- canvas this+0x1d0: addStatic(eng1, bg1, prio0, id2, grp1, x=0, y=13, w=canvas.w, h=canvas.h, pal 0) (l.2087-2108)
- canvas this+0x1dc: addStatic(eng1, bg1, prio0, id2, grp1, x=0, y=18, w=canvas.w, h=canvas.h, pal 0) (l.2111-2136)
- loop i=0..5 (slot 0x20+i; row tile y = 11+2i => px y = 88,104,120,136,152,168), cmd id = u32 this+0x1a0+4i:
  * if slot 0x20+i loaded (per-row PRE-RENDERED NAME PLATE, presumably from /data_iz/pic2d/cmd/mbd_c.pkb, to verify):
    plate: addStatic(eng1,bg0,prio0,id2,grp1, x=18,y=row,w=14,h=2, pal 9)  => px (144,row*8) 112x16 (l.2164-2178)
    category mark (if cmd && z04 loaded): SCUP_Z04 cell = {cat5:0 ドリブル, 6:1 ブロック, 7:2 シュート, 8:3 キャッチ, 9:5 スキル,
      else 0}; addStatic(x=16,y=row,w=3,h=2,pal 0xC, screen+cell*12) => px (128,row*8) 24x16; drawn AFTER the plate so it
      covers tile 18 (px 144..151). (l.2181-2233)
    TP (only if category != 9 and SCUP_I08 loaded): 'TP' icon I08 at tile (29,row+1) 1x1 pal 0xD; tp = FUN_0204b0c4(cmd,0,100);
      digits SCUP_N04 (8x8 cells, 2 bytes each): tens at (30,row+1) only if tp>=10, units at (31,row+1); pal 0xD.
      => bottom-right of the row: px x=232 'TP', 240 tens, 248 units, y=row*8+8. (l.2235-2318)
  * else (no plate for the row) and i<4: SCUP_I09 '????' plate (112x16) at (18,row) w14 h2 pal 9, and Z04 cell 4 ('?') at
    (16,row) w3 h2 pal 0xC. Rows 4,5 (i>=4) empty => nothing drawn (BG only). (l.2319-2363)
  * level mark (if cmd): lvl = FUN_0207224c(gLogicThink, unit, cmdId); kind = cmd[0x14](growth type)/100; only if lvl>1:
    kind0: SCUP_I05 'G' at (29,row) 1x1 pal 0xD, then SCUP_N03 digits: units (30,row), tens (29,row) if lvl>=10 => "G2".."G5"
    kind1: SCUP_I06 cell (lvl-2) (0=改, 1=真), 3x1 tiles at (29,row) pal 0xD; no digits
    kind2: SCUP_I07 'V' at (29,row) pal 0xD + N03 digits as kind0 => "V2","V3"
    => top-right of the row: px x=232..255, y=row*8. (l.2365-2495)
- cmd ids: FUN_ov95_021251a4 fills this+0x1a0 via FUN_0204aae8(gLogicThink, unit, &ids[0x1a0], 4, &ids[0x1b0], 2): rows 0-3 =
  up to 4 hissatsu (moves), rows 4-5 = up to 2 skills (matches BG: rows 1-4 bright, 5-6 dark). For each nonzero id it loads
  plate slot 0x20+i from /data_iz/pic2d/cmd/mbd_c.pkb (pkh at this+0x3e0) = files/data_iz/pic2d/cmd/mbd_c/mbd_c%08d.png
  (112x16, 4bpp, keyed by command id; pre-rendered names, red text with white/gray edge, some have a green 'L' suffix (long)).
  Opaque pixels of all plates: x 6..86, y 0..14 => on screen name ink spans px x 150..230.
- TP shown = FUN_0204b0c4(cmd,0,100) = abs(s16 cmd+0x04) (the x1.5 branch is off). Level = FUN_0207224c -> per-unit uses
  count (save data +0x44+slot) mapped through lvup_command growth table.
- CBgMenuManager::writeScreen overwrites map entries unconditionally (no transparency merge), palette<<12 ORed in.
- Graphics setup FUN_ov95_021274b8 (l.2799-3123): slot0 (SCUP_BG00) -> hardware sub BG0 screen+char, its PAC palette -> sub
  palette row 1. Mode 6 (hissatsu) palette rows via FUN_ov95_021272fc(slot, palRow) = LoadTempPaletteFromPac(part, sub, row):
  face(0x14)->6, body pltt (0x2fc)->7, n00,n01,i01 ->3; i04,i00,i03,n02 ->4; i02->0xE; z00,z01 (風,林)->0xA; z02,z03 (火,山)->0xB;
  i09->9; z04->0xC; i05,n03,i06,i07,i08,n04 ->0xD; name plates (slots 0x20..0x25, mbd_c) -> 9 (each plate's own PAC palette,
  so the plate PNG's embedded palette IS the on-screen palette: idx9 red (246,8,8), idx15 white, idx7 gray (164,164,164)).
  => every part PNG's embedded palette gives its on-screen colors.

## HEADER of the hissatsu screen = FUN_ov95_02126008(unit) (l.1369-1709); all eng1 (sub/top), prio0, id2, grp1
- name canvas this+0x1b8: bg1 at tile (9,1), w/h = canvas size, pal 0  => px (72,8)
- uniform number 1..20: SCUP_I04 cell (no-1) (3x2 tiles, 12 bytes/cell) at (23,4), pal 4 => px (184,32) 24x16 (skipped if no
  not in 1..20)
- 'Lv' icon SCUP_I00 (2x2) at (22,0) pal 4 => px (176,0); level = save[+0x4a], FUN_ov95_02125c6c right-aligned ending tile 25,
  y 0, max 99, digits SCUP_N02 (pal 4) => tiles 24..25, px (192..207, 0..15)
- element (getUnitParam 0xf): 1 SCUP_Z00 風 pal 0xA, 2 Z01 林 pal 0xA, 3 Z02 火 pal 0xB, 4 Z03 山 pal 0xB; at (27,4) 3x2
  => px (216,32) 24x16
- position (GetUnitPositionType): 1->GK cell1, 2->DF cell2, 3->MF cell3, 4->FW cell0 of SCUP_I03 (4x2 tiles, 16 B/cell)
  at (26,0) pal 4 => px (208,0) 32x16
- gender SCUP_I02 (2x2): unit[0x5a]==1 -> cell0 (男) else cell1 (女) at (21,4) pal 0xE => px (168,32)
- GP: SCUP_I01 cell0 'GP' (3x2) at (9,6) pal3 => px (72,48); cur GP (getCurrentSt) right-aligned ending tile 14 (N01 yellow,
  max 999), '/' (N01 cell 10) at tile 15, max GP right-aligned ending tile 18; y tile 6 (px 48..63), digits 8x16.
- TP: SCUP_I01 cell1 'TP' at (20,6) => px (160,48); cur TP ending tile 25, '/' tile 26, max TP ending tile 29, N00 green digits.
  (cur:x=14/25, '/':15/26, max:18/29; numbers not zero-padded, no leading blanks drawn)

## TEXT canvases (ov95). drawTextTile4bpp = vtable +8 (blx): r1 indent, r2 yPos, r3 text, [sp]=color, [sp+4]=align, dest, maxW, maxH
- canvases are SCanvas-like 12-byte records at this+0x1b8 + 12*idx: idx0 0x1b8 (name), idx1 0x1c4, idx2 0x1d0, idx3 0x1dc.
  FUN_ov95_021255b4(canvas, wTiles, hTiles) allocates w*h tiles, map entries = sequential tile indices 0.. (pal 0 at addStatic).
- Text redraw dispatcher FUN_ov95_02125b58 (l.1037-1119): mode 6: canvas0 <- FUN_ov95_02125660 (name), canvas2 <-
  FUN_ov95_021258ec, canvas3 <- FUN_ov95_021259d4(3, unit, 0).
- NAME canvas FUN_ov95_02125660 (l.701-834): 20x5 tiles (160x40), placed at tile (9,1) => px (72,8). Unit name fields:
  fullname[28]@0x00, nickname[16]@0x1c, furigana[32]@0x2c. long = (strlen(fullname)/2 >= 8 chars).
  1) gFont8: text = getNameFurigana(fullname, furigana) (ruby/furigana line), yPos 0, color 3, align LEFT,
     indent = long ? 3 : (96 - width8)/2  (centered in the left 96 px)
  2) gFont12: fullname, yPos 12, color 3, LEFT, indent = long ? 3 : (96 - width12)/2
  3) gFont12: nickname, yPos 28, color 3, LEFT, indent = (96 - width12(nickname))/2 always
  maxW 160, maxH 40, no glyph bounds. Screen px: furigana y 8.., fullname y 20..31, nickname y 36..47; x 72 + indent.
- SHOES canvas idx2 FUN_ov95_021258ec (l.874-935): 14x3 tiles (112x24), placed at tile (0,13) bg1 => px (0,104).
  text = FUN_ov16_020ee064(gLogicThink, unit) (equipped shoes name), gFont12, setSpacing(char 1, line 4), indent 3, yPos 7,
  color 3, LEFT, maxW 112, maxH 24 => glyph box at px (3,111). Empty -> nothing drawn.
- ACCESSORY canvas idx3 FUN_ov95_021259d4 (l.936-1036): 16x6 tiles (128x48) at tile (0,18) => px (0,144).
  accessory 0 = FUN_ov16_020ee008(gLogicThink, unit, 0): gFont12, spacing (1,4), indent 3, yPos 7, color 3 => px (3,151)
  accessory 1 = FUN_ov16_020ee008(..., 1): same, yPos 23 => px (3,167).
- canvas idx1 (0x1c4) FUN_ov95_02125860: 30x6 tiles, DrawTextTileWithRuby(text=[this+0x308], w,h, color 3, ruby 3, char 1,
  line 2, x 8, y 2, LEFT); placed by FUN_ov95_0212694c centered: x=(32-w)/2=1, y=24-h=18 (bottom of screen). Used in modes
  1-5 (not the hissatsu mode 6) - generic message box.
- NOTE: ov95 mode 6 shows NO hissatsu description / power / element of the move; only plate (name), category mark, TP, level mark.
- overlay94: FUN_ov94_021270d4 is an identical copy of the ov95 hissatsu list (only member offsets differ, plate slots 0x21..0x26;
  all coordinates/palettes identical, verified by diffing the immediates). ov94 header = FUN_ov94_02126308, portrait FUN_ov94_02126220.

## Overlays with command.STR: ov45, 63, 80, 95, 105, 109, 111 (+ ov68 uses mbd_c plates & command_price).
- ov111 = SMWd.SPF (wdup_w00 144x64 window "ひつようねっけつ" + wddn_n00 digit strip 8x176: 0-9,'P') + menu/wdup_bg00 (256x192 bg)
  "After overlay57" (match). Decoded below.
- ov111 window: FUN_ov111_021254e4 (l.595-655): SMWd part WDUP_W00 (file slot this+0x160) addStatic(eng1, bg1, prio0, id1, grp1,
  x=7, y=6, w=18, h=8, pal 2) => px (56,48) 144x64 ('ひつようねっけつ' label + orange underline baked in the image).
- ov111 FUN_ov111_021253a4 (l.502-548): canvas0 (this+0x130) addStatic(eng1, bg1, prio0, id3, grp1, x=8, y=7, w/h canvas, pal 0)
  => px (64,56); then FUN_ov111_02125240(xRight=19, y=10, value=[this+0x120], max 9999999, bg 0, slot 3 (WDDN_N00), pal 3):
  draws 'P' (cell 10, offset 0x28) at tile 19 first, then the digits right-aligned ending at tile 18, 1x2 tiles (8x16) each,
  id1 grp1 => "<n>P" with P at px (152,80), digits leftwards from px 144; y px 80..95. Skipped if flag byte
  [this+0x128+[this+0x12c]] != 0.
- ov111 description canvas1 (this+0x13c), FUN_ov111_0212519c(1) (l.359-395): 32x7 tiles (256x56), text = [this+0x178]
  (data of file slot 4), DrawTextTileWithRuby(text, canvas, 256, 56, color 3, rubyColor 3, charSpacing 1, lineSpacing 1,
  x 12, y 10, LEFT). Placed by FUN_ov111_0212544c (l.549-580): addStatic(eng1, bg0, prio0, id4, grp1, x=0, y=17, w32, h7, pal 0)
  => px (0,136)-(256,192); text origin px (12,146). Box in wdup_bg00 ~ px (4,145)-(252,189).
- ov111 description source: FUN_ov111_02125790(cmdId=[this+0x124]): getCommandInfo -> u16 descStrIdx (+0x1a); reads 0x80 bytes
  of /data_iz/logic/command.STR at descStrIdx*32 (i.e. 4 consecutive 32-byte slots, max 127 SJIS bytes) into file slot 4
  (this+0x178). command.str.json: 384/387 descriptions contain exactly one '\n' (2 lines), with ruby markup "[漢字/かな]".
- DrawTextTileWithRuby (asm/overlay16/ov16_graphics.s:1578): strips ruby (FUN_ov16_020f24e8), gFont12Manager.setSpacing(
  charSpacing, lineSpacing+8), drawTextTile4bpp(indent=x, yPos=y+8, color, align, maxW, maxH, glyph bounds); then each ruby
  run drawn with gRubi8Manager (default spacing) at yPos = glyphY-8, x = (x_firstKanji + x_lastKanji + w_lastKanji)/2 - rubyW/2,
  color = rubyColor.
- Fonts (files/data_iz/font/*.NFTR FINF): FONT12 lineFeed 11 (cell 11x11), FONT8 7, RUBI8 7, FONT12T 13.
  drawTextTile4bpp line advance = cellHeight + lineSpacing; auto-wrap when xPos+charWidth > maxWidth (back to indent);
  stops when yPos+cellHeight > maxHeight. (src/CFontManager.cpp l.457-520)
- => DESCRIPTION layout (ov111): main glyph rows top at canvas y 18 and 38 (pitch 11+9=20) => screen y 154 and 174;
  ruby rows at screen y 146 and 166; x starts at px 12, glyph advance = glyph width + 1; wrap if beyond px 256 (canvas width);
  max 2 lines (3rd line would need y 58+11 > 56). Color 3 (main and ruby), sub BG palette row 0.
- (worktree ie3ogres-wt/i vanished mid-task; continued read-only in /Users/user/Projects/ie3ogres, same asm.)
- Text glyphs: FONT12/FONT8/RUBI8 are 1bpp; drawGlyphTile4bpp writes ONLY color index (3) where glyph bits are set: no
  outline/shadow. Advance = charWidth + charSpacing. Sub BG palette row 0 (text palette, color index 3) is NOT loaded by
  ov95/ov111 (only LoadBGPaletteSub copies gBGPalettesFinal sub); its RGB is undetermined here (global/default palette).

## HISSATSU DESCRIPTION in the match status screen = ov95 MODE 5 (also ov109 equivalent)
- FUN_ov95_021252dc (l.435-515): mode 5 -> cmd id u16 this+0x1a -> getCommandInfo -> descStrIdx(+0x1a) -> 0x80 bytes of
  command.STR at idx*32 into file slot 0x17 (this+0x308). (modes 1,4: item description item.STR via item+0x2a;
  modes 2,3: unit description unitbase.STR via unit+0x66.)
- FUN_ov95_0212711c (l.2534-2571): mode 1 -> desc box only; modes 2-5 -> FUN_ov95_021269d8 (portrait (1,1) + header
  FUN_ov95_02126008 + stats FUN_ov95_021264f8) + desc box FUN_ov95_0212694c; mode 6 -> hissatsu list FUN_ov95_021270bc.
- DESC BOX (ov95 canvas idx1, FUN_ov95_02125860 l.835-873): canvas 30x6 tiles (240x48 px) ; DrawTextTileWithRuby(text,
  canvas, 240, 48, color 3, ruby 3, charSpacing 1, lineSpacing 2, x 8, y 2, LEFT). FUN_ov95_0212694c (l.1993-2030) places it
  with addStatic(eng1, bg1, prio0, id2, grp1, x=(32-30)/2=1, y=24-6=18, w30, h6, pal 0) => px (8,144)-(248,192).
  => main glyph line tops at canvas y 2+8=10 and 10+(11+2+8)=31 => screen y 154 and 175; ruby rows at 146 and 167;
  text x starts at px 8+8=16; auto-wrap at canvas x 240 (screen 248); a 3rd line (y 52+11 > 48) is cut => max 2 lines.
- ov109 FUN_ov109_02125bac (asm/overlay109/overlay109.s:1068): same box but maxW 242, y = 4 if [this+0x18]==0xF else 2.
```

## team screen

```
# Team screen layout findings (Thu Dec 17 21:42:39 GMT 2026)
## Candidate screens (strings of build/overlayNN.sbin)
- Pre-match "Player Intro" (lineup presentation): TOP = overlay85 (asm/overlay85/overlay85.s, MPSPIn.SPF_, pintro.dat, po_b01/b02_1/b02_2/b03/b04/i00/w02/w03.pac, po_e/po_n/po_t/po_s/po_w.pkb, fac/fab/ppu.pkb faces). BOTTOM = overlay122 = src/playscreen/CSubPlayScreenPlayerIntro.cpp (C++, SPSPIn.SPF_, po_b00/po_i00/wc_level.pac, po_w.pkb, fac/fab/ppu, pintro.dat).
- ov91 (wgd_*, gmdn_s, po_e, VsCom.SPD 3D), ov98 tournament (tmu_*, mgu_tu, po_e), ov113 SRSSru, ov114 SPSAct (mgu_tu/mgu_td, "%02d:%02d" = match sub screen scoreboard), ov120 SPSPrd, ov54 emdn (po_e), ov71 wsdn (po_e), ov47 mgu_tu.

## CHOSEN: pre-match formation "Player Intro" (two-screen formation lineup, "XXX フォーメーション")
Assets: MPSPIn/PO_B01.png = pitch lower half (GK/DF labels, goal, buttons 選手情報 / 次へ) => touch screen (inference: buttons).
SPSPIn/PO_B00.png = pitch upper half (FW/MF labels, centre circle) => other screen. Pitch is split across both screens.
team/po_t = 256x32 "<team> フォーメーション" title; po_s 256x32 emblem+name bar; po_n 96x32 name; po_e 64x64 emblem; po_w 48x16 name plate (po_w00000001 blue = team1, 00000002 red = team2; code = introMode 1|2, CSubPlayScreenPlayerIntro.cpp:162).
MPSPIn/PO_B02_1/PO_B02_2: VS screen (blue vs red bars) shown before the formation (inference).
PO_I00 32x32 = element icons 風林火山 (2x2-tile cells, 4 per row).

### pintro.dat (files/data_iz/logic/pintro.json, 200 records x 0x60, indexed by team tir.fmtNormal; CSubPlayScreenPlayerIntro.cpp:141)
record = header u8[42] + slot0..5 u8[7] + tail u8[12]. Each 7-byte entry = {role, x, y, dx(s8), dy(s8), duration, sortOrder} (SPIntroUnitEntry, cpp:24).
 - slot0..5: the 6 players shown on the SUB engine (CSubPlayScreenPlayerIntro; FW/MF half). header = 6 more entries of the same format (42=6*7) for the MAIN engine half (GK/DF): e.g. fmt 1 header -> (role1,x12,y12),(role2,x1,y1),(5,23,1),(3,8,5),(4,16,5). (header use by ov85 = inference, verify below)
 - role = formation position index 1..11; unit found by FindFieldUnitByRole(teamIdx, role, 0) (cpp:87). role 0 = empty.
 - x,y are in 8px TILES (passed as SBgMenuElementInit.x/y to gBgMenuManager.addDynamic). dx,dy,duration = slide-in animation (zeroed when restored from pause menu).
 - sortOrder only orders loading/slot index.

### SUB screen per-player element (addPlayerElements(x,y,...), cpp:379-473), for slot i at tile (x,y):
 - body picture (fab.pkb, by unit + wearNo + wearType; palette ppu.pkb skin) : BG1, 8x8 tiles (64x64 px) at (x,y), palette i+4.
 - face (fac.pkb) : BG0, 8x8 tiles at (x,y), palette i+10 (drawn over body).
 - name plate: BG0 6x2 tiles (48x16 px) at (x+2, y+7), palette 3; background = po_w (team 1 blue / team 2 red) chars, text = unit->base.nickname drawn with gFont8->drawTextTile4bpp(indent 0, yPos 4, color 15, ALIGNEMENT_CENTER, maxWidth 48, maxHeight 16) (renderPlayerNames, cpp:245-268).
 - element icon: BG0 2x2 tiles (16x16) at (x, y+7), palette 2, from PO_I00 screen cell iconIdx*4 (element 1..4 -> 0..3 = 風/林/火/山; UNIT_PARAM_ELEMENT).
 - background: PO_B00 (BG0/BG? via SetupPlaySubBg(files[1],-1,2)). wireless signal icon at (30,0) tiles.

### MAIN engine = overlay85 (asm/overlay85/overlay85.s, CMainPlayScreenBase subclass, vtable ov85_0211CF74)
this+0xc = introMode (0 = VS screen both teams, 1 = team 0 formation, 2 = team 1 formation). Files at this+0x434 + 12*k:
 SFP MPSPIn.SPF_ pack table ov85_0211CDFC {name, fileIdx}: po_b01=3, po_b02_1=1, po_b02_2=2, po_b03=10, po_b04=11, po_i00=9, po_w02=4, po_w03=5, wc_i00=8, wc_level=6, wc_msg=7.
 pkh: po_e.pkh=41, po_n.pkh=42, po_t.pkh=43, po_s.pkh=44, po_w.pkh=45, pintro.dat=37 (offset fmtNormal*0x60, FUN_ov85_0211a930 asm l.~800), fac/fab/ppu.pkh=38/39/40.
 VS mode (FUN_ov85_0211a694): team0 po_e -> file12, team1 po_e -> 13, team0 po_n -> 14, team1 po_n -> 15. Key = GetPlayTeamEmblemId(team) = custom ? tir.emblemNo : (tir.teamNameNoNext_ ?: tir.teamNo) (overlay1.s:36556). po_n skipped for custom (wireless) teams; their name is text instead.
 Formation mode (FUN_ov85_0211a804): po_t -> file16 keyed custom ? 0xC9 : (teamNameNoNext_ ?: teamNo); po_s -> file17 keyed custom ? emblemNo : same; po_w -> file18 keyed 1 (mode1, blue) / 2 (mode2, red).
 Custom (link) team name text: RenderPlayCustomTeamName(canvas this+0x3c / +0x50, team) (overlay1.s:35598): gFont12T, setSpacing(0,0), setSubColors(1,0), drawTextTile4bpp(indent 0, yPos (h*8-12)/2, tir.nameWC, color 3, align CENTER, maxW w*8, maxH h*8). Only when link match (gGameData+0x1a or IsLocalLinkMatch).

### MAIN engine static/dynamic placements: FUN_ov85_0211c144 (overlay85.s 2462-2958). ENGINE_MAIN=0 (= BOTTOM/touch LCD: touch hitboxes below).
addStatic args = (engine, bg, prio, id, group, x, y, w, h, pal, screen), tiles. SBgMenuElementInit on stack sp+0x20 {x,y,w,h,boundX,boundY,boundW,boundH (px), pal, screen}.
VS mode (introMode 0), BG0:
 - team0 emblem po_e (64x64): x3 y6 w8 h8 pal3 (l.~2480). team1 emblem: x21 y6 w8 h8 pal4 (l.~2500).
 - non-link: team0 po_n (96x32): x1 y16 w12 h4 pal5; team1 po_n: x19 y16 w12 h4 pal5 (l.2484-2520 path _0211C484).
 - link match: custom name canvases (text, see RenderPlayCustomTeamName) team0 x0 y17 w15 h2 pal0, team1 x17 y17 w15 h2 pal0; non-custom side uses po_n as above; plus side markers po_w02/po_w03 (user side=po_w02 pal7/8) at x4 y2 w6 h2 and x22 y2 w6 h2.
 - background = PO_B02_1/PO_B02_2 (VS art, blue left / red right) via SetupPlayMainBg (inference from pack names; FUN_ov85_0211b0cc).
FORMATION mode (introMode 1|2) on MAIN (bottom):
 - po_s (team emblem+name bar 256x32): addStatic BG1 prio0 id1 x0 y20 w32 h4 pal3 (bar art occupies px 56..200, between the buttons).
 - link+custom: name canvas x11 y21 w15 h2 pal0 BG0. link: user-side marker (po_w02 if this team is the user's else po_w03) x26 y18 w6 h2 pal0.
 - po_t ("<team> フォーメーション" 256x32): addDynamic BG0 id5 elem{x0,y10,w32,h4,pal2} duration16 dx-4 dy0 (slides horizontally; centered on y=80..112 px of bottom screen).
 - touch hitboxes (no gfx): id8 {px x2,y165,w54,h22} = 選手情報 button; id9 {px x200,y165,w54,h22} = 次へ button.
 - PO_B03 (選手情報 button 56x32): addStatic BG0 id10 x0 y20 w7 h4 pal2, hidden initially; PO_B04 (次へ): id11 x25 y20 w7 h4 pal2, hidden.
 - background PO_B01 = lower half of pitch with GK/DF labels (bottom LCD). SUB (top LCD) background PO_B00 = upper half with FW/MF labels.
 - po_t title is deleted (deleteID 5) when the players are placed (FUN_ov85_0211bb1c l.2031) => title shows first, then the lineup.
 - PO_B03/PO_B04 are only the PRESSED highlight of the buttons (FUN_ov85_0211bbd8: showID 10 while touch id8 held, id11 while id9 held); idle buttons are baked into PO_B01.

### MAIN per-player elements (FUN_ov85_0211b86c, l.1848-2028; called by FUN_ov85_0211bb1c for 6 slots)
 Uses pintro record bytes 0..41 (the "header" in pintro.json) = 6 entries x {role,x,y,dx,dy,duration,sortOrder} (l.2056-2063: entry = record + entryIdx*7, x=+1, y=+2, dx=+3 s8, dy=+4 s8, dur=+5).
 Identical layout to the SUB screen, on the MAIN (bottom) engine:
 - body fab: BG1 id6 8x8 tiles at (x,y) pal slot+4; face fac: BG0 id6 8x8 at (x,y) pal slot+10;
 - name plate canvas (6x2 tiles = 48x16, po_w bar + nickname) at (x+2,y+7) pal3 BG0 id7;
 - element icon 2x2 from po_i00 (file9) cell elem-1 at (x,y+7) pal2 BG0 id7 (UNIT_PARAM 0xf = element: 1..4).
 - id7 (names+icons) hidden until slide-in animation ends, then shown (same as sub: hideID 7 / signal 4).
 - PO_I00 screen = 16 linear tiles; icon k = tiles 4k..4k+3 (2x2 row-major) = PNG row k (left 16px = top half, right 16px = bottom half).
 - Name text (main FUN_ov85_0211b3a0 ~l.1645-1690; sub renderPlayerNames): per slot, po_w chars (team-colored 48x16 plate) copied into the canvas tiles, then gFont8->drawTextTile4bpp(indent 0, yPos 4, unit->base.nickname (unit+0x1c, Shift-JIS), color 15, ALIGN CENTER, maxW 48, maxH 16). Palette slot 3 = po_w palette: idx15=(246,246,246) white text; plate blue idx13 (57,82,139)/idx14 (41,57,98) team1, red (148,65,57)/(98,41,24) team2. Sub colors not set by this screen.
 - addDynamic semantic (cbgmenumanager.s 0x020F5C34): start pos = (x - duration*dx, y - duration*dy); element moves by (dx,dy) per step and ends at (x,y). So pintro x,y are FINAL tile positions.
 - role = Unit::getPositionIdx(0) = save positionIdx_ = roster slot (team.json member "slot" 1..11). FindFieldUnitByRole (ov16_020efa04.s:69) matches team + on-field + positionIdx.
 - Portrait art: face = files/data_iz/face2d/fac/fac%08d.png code faceNo*100+0 (64x64); body = face2d/fab/fab%08d.png code wearSet.teamNo*1e6 + wearSet.type*1e4 + bodyType*100 + bodyNo (64x64), wearSet = gWearSetFile[GetUnitWearNo(unit, tir.wearNoNext_ ?: tir.wearNo_)] + GetTeamUnitWearType(team, unit); body palette ppu.pkb code wearSet.palette (src/archive.cpp:310-345). Face drawn over body at the same 64x64 box.
 - VS mode: SUB (top) BGs are cleared (stepSetupGraphics introMode==0) => top screen blank during VS.

### Pixel recipe for a mockup (formation mode, team T = introMode-1; 256x192 per screen, top=SUB, bottom=MAIN)
 rec = pintro[tir.fmtNormal]. TOP: bg PO_B00 (SPSPIn). BOTTOM: bg PO_B01 (MPSPIn), po_s<key> bar at (0,160) 256x32, idle buttons baked in PO_B01.
 For each entry e in (BOTTOM: rec.header as 6x7 bytes; TOP: rec.slot0..5) with role!=0 and a member with slot==role:
   px=8*e.x, py=8*e.y: body fab 64x64 at (px,py), face fac 64x64 at (px,py);
   element icon (PO_I00 cell element-1, 16x16) at (px, py+56); name plate po_w000000{T+1} 48x16 at (px+16, py+56), nickname gFont8 centered, white, baseline yPos 4.
 Before the players arrive, po_t<key> "<team> フォーメーション" 256x32 is shown on the bottom at (0,80) sliding in from the right (dx -4 tiles/step, 16 steps), then deleted.
 key = tir.teamNameNoNext_ != 0 ? teamNameNoNext_ : teamNo (po_t/po_s/po_e/po_n). No shirt numbers, captain mark or bench are shown on this screen (none in ov85/ov122 code).

### Not decoded (pointers for follow-up)
 - The 選手情報 button (FUN_ov85_0211a140 case 6/8 -> pushScene(both engines, 0x5A = SCENE_MENU_FORMATION), overlay85.s ~l.375-386) opens the in-match formation/roster menu. Likely overlay57 (fmtsm.dat, pic3d/formation2.SPD 3D pitch, msdn_*/wfd_* pacs, MMSWic.SPF_) and hensei menus ov42/ov43 (hmd_*.pac, pic3d/menu_hensei, ih.pkb). All asm, 3D-based; would show the full 16-man roster, but not decoded here.
 - ov114 (SPSAct, mgu_tu/mgu_td + "%02d:%02d") = in-match sub-screen scoreboard; src/playscreen/CSubPlayScreenAction.cpp already C (uses GetPlayTeamEmblemId / IsPlayCustomTeam).

## FINAL SUMMARY
Screen: pre-match "Player Intro" = VS card, then the "<team> フォーメーション" lineup over a pitch split across both LCDs.
 Top LCD = SUB engine = overlay122 (src/playscreen/CSubPlayScreenPlayerIntro.cpp, C++); bottom LCD = MAIN engine = overlay85 (asm/overlay85/overlay85.s). Main=bottom proven by touch hitboxes for the 選手情報/次へ buttons on engine 0.
 VS (bottom): bg PO_B02_1 + PO_B02_2 (MPSPIn); emblems po_e 64x64 at px (24,48) [team0, pal3] and (168,48) [team1, pal4]; names po_n 96x32 at px (8,128) and (152,128) (pal5). Link play with custom teams: nameWC text, gFont12T color 3, centered, in 120x16 canvases at px (0,136)/(136,136). Top LCD blank.
 Formation (team T): bottom bg PO_B01 (GK/DF half, buttons baked), po_s bar 256x32 at (0,160); title po_t 256x32 at (0,80) slides in, then is deleted when players appear.
 Top bg PO_B00 (FW/MF half).
 Players come from pintro.dat record [tir.fmtNormal] (files/data_iz/logic/pintro.json): "header" = 6 entries for the bottom, slot0..5 = 6 entries for the top; entry = {role = roster slot 1-11, x, y (final tile pos), dx, dy, duration (slide-in), sortOrder}.
 Per player at px (8x,8y): body fab 64x64 + face fac 64x64 on top; element icon 16x16 (PO_I00 row element-1) at (8x, 8y+56); name plate po_w (T+1: blue/red) 48x16 at (8x+16, 8y+56) with nickname in gFont8, color idx15 = white, centered, yPos 4.
 Not shown on this screen: shirt numbers, captain mark, bench (slots 12-16). Asset keys: po_e/po_n/po_t/po_s use teamNameNoNext_ if nonzero, else teamNo.
```

