# Hissatsu performance review from source

See [implementation results and visual comparisons](performance-results.md) for the updated renderer. The analysis below refers to the earlier code.

Reviewed the `custom-moves` game code at `4c31121f8`. The counts below come from the ARM code, the linked overlay, and the move files. [Emulator measurements](performance-measurements.md) are separate. No physical DS trace was available.

**Start with the composite player draw loop.** It rebuilds one rotation four times per actor. The game also has a way to skip drawing a player while advancing its animation, yet several move scripts hide players by changing their position. Those are two specific places to remove work without changing playback speed.

The code establishes when the game requests a swap. It cannot establish which refresh displayed it or why a particular console dropped a frame. Measure presentation on hardware before changing the scheduler.

| Priority | Where to edit | Work the code establishes | Scope |
|---|---|---|---|
| 1 | Composite player draw | Four identical root rotation builds per actor, each with three matrix concatenations | Every actor reaching the loop |
| 2 | Move visibility and effect modes | Position commands enable processing even when authors use a distant position to hide an object | Specific cuts |
| 3 | Joint matrix capture | A callback can flush geometry and poll the hardware for each processed node | Body and hair models using capture |
| 4 | Material updates | Two complete material walks on every call to `drawGeometry` | Actors, effects and scenery |
| 5 | Script command dispatch | 2,960 bytes of handler-table writes per ordinary category 3 dispatch | Especially setup and cut changes |

This order favors changes with a clear saving and a small correctness risk. The counts quantify work. Hardware savings still need measurement.

## How an animation reaches the renderer

[Event3D update](../../../src/playscreen/CMainPlayScreenEvent3D.cpp#L315-L351) returns early while resources are pending. Once ready, it steps the loader and updates the map, effects, characters, appearance, map objects and camera. The [main loop](../../../asm/gamemain.s#L767-L787) then calls the [scene renderer](../../../asm/gamemain.s#L549-L596), followed by `C3DDevice::finishFrame`.

The renderer calls the character pass twice, with arguments 0 and 1. The [layer checks](../../../asm/3dgamechar.s#L590-L617) partition the actors between passes. Counting two draws per player would double the estimate. The [effect world pass](../../../asm/3dgameeffect.s#L875-L899) and [overlay pass](../../../asm/3dgameeffect.s#L945-L970) similarly select different modes.

## 1. Build the root rotation once per actor

The [four parts](../../../include/CModel.hpp#L69-L74) are body, shoes, hair and face. In the [draw loop](../../../asm/overlay16/compositemodel.s#L268-L330), the actor base stays in `r10`. Before the loop, `r5` is set to the rotation at actor offset `0x978`. Each iteration reloads the same three angles from that pointer. Only the part address advances, by `0x1bc` bytes. The loop ends at four.

The [rotation helper](../../../asm/arm9_0205318c.s#L739-L796) initializes a matrix, applies X, Y and Z rotations, and calls `MTX_Concat43` after each axis. The [part's null check](../../../asm/overlay16/cmodel.s#L1086-L1095) comes after the root setup.

| Per rendered composite | Current | Compute once | Removed |
|---|---:|---:|---:|
| Root rotation builds | 4 | 1 | 3 |
| Axis rotation calls | 12 | 3 | 9 |
| Matrix concatenations | 12 | 3 | 9 |

**Edit.** Compute the fixed-point rotation matrix after the composite draw check and before the loop. Pass that same matrix to each iteration. For three actors drawn once each, that saves 27 concatenations. Keep the matrix stack, view resets and command order intact. [Attached parts](../../../asm/overlay16/cmodel.s#L173-L203) can load a parent matrix. Verify identical matrix words and screen output for a turning player with hair, face and shadow visible.

## 2. Hide actors and effects explicitly

### Players have two different flags with the same bit value

[Raiou Inferno](../../../files/data_iz/script/act/act00109780.act#L85-L94) sends L1 and L3 to Y = −700 and disables their shadows. [Cut 05](../../../files/data_iz/script/act/act00109780.act#L215-L222) does the same to L2. The following chain explains why this can leave work in the renderer.

1. [The position command](../../../tools/editor/actscript/opcodes.py#L85) reaches the [script handler](../../../asm/overlay16/scenescriptthread.s#L7957-L7980). [Scene direction](../../../asm/scenedirection.s#L6741-L6766) passes **1** to the [character slot setter](../../../asm/3dgamechar.s#L978-L1007). For an allocated slot, this sets bit `0x100`.
2. The immediate [position write](../../../asm/scenedirection.s#L6795-L6807) goes through the [character instance](../../../asm/3dgamechar.s#L1162-L1172) and [writes only X, Y and Z](../../../asm/overlay16/compositemodel.s#L943-L949). It leaves both draw checks unchanged.
3. The [slot update](../../../asm/3dgamechar.s#L511-L560) uses that bit to advance a ready player's [clip and part frames](../../../asm/overlay16/compositemodel.s#L239-L265). The [draw pass](../../../asm/3dgamechar.s#L590-L640) requires flags `0x101`, load state 3 and a matching layer. It never compares Y.
4. The [composite entry check](../../../asm/overlay16/compositemodel.s#L268-L278) tests a **different word**, [bit 0x100 at composite offset 0x99c](../../../asm/overlay16/compositemodel.s#L81-L88). Its [setter](../../../asm/overlay16/compositemodel.s#L922-L941) is called at the end of setup. Clearing this bit exits before all four part setups. The clip update above does not test it.

**Edit.** Expose the existing composite setter to scene direction. Drive it from authored cut visibility such as [Tempest Break's visible roles](../../../tools/mods/tempest_break.py#L672-L685). Restore it on re-entry and after setup. Keep slot activity intact. Exclude actors whose joint matrices still drive a visible attachment. Disabling a shadow alone cannot avoid geometry because [geometry precedes shadow drawing](../../../asm/overlay16/cmodel.s#L1121-L1139).

### Effects already have a hidden mode

[Tempest Break's first cut](../../../files/data_iz/script/act/act00109690.act#L48-L65) parks effect 3 at Y = −500. [Setting position](../../../asm/scenedirection.s#L7750-L7775) also [sets the effect active bit](../../../asm/3dgameeffect.s#L1231-L1257). A ready, active effect still [advances its clip](../../../asm/3dgameeffect.s#L818-L843) and can visit [five motion slots](../../../asm/overlay16/cmodel.s#L1162-L1182). [Unattached motions return early](../../../src/CMotion.cpp#L105-L115).

**Edit.** For world effects with explicit inactive cuts, use [mode 0](../../../tools/editor/actscript/opcodes.py#L100-L104), restoring mode 1 and position before showing them again. [Mode selection](../../../asm/3dgameeffect.s#L1259-L1272) changes a separate byte. Neither draw pass accepts mode 0. It allows the clip clock to continue, so check end modes and waits before skipping any updates. Preserve modes 2–4 and their attachment or HUD behavior.

The source scan found 59 player placements in 14 scripts and 255 effect placements in 21 scripts with X and Z zero and a negative three-digit Y. It covered all 515 act files numbered 100000–109999. These are review candidates. A coordinate alone cannot determine visibility, and an inactive or unloaded slot may already skip work.

## 3. Reduce synchronous joint matrix reads

[Model setup](../../../asm/overlay16/compositemodel.s#L837-L855) uses a [part selector](../../../asm/overlay16/compositemodel.s#L97-L113) that returns 1 for body and hair, 0 for shoes and face. [Mode 1](../../../asm/overlay16/cmodel.s#L909-L941) sets flag 2 and allocates 48 bytes per node. The following path can serialize CPU work with geometry processing.

| Step | Direct evidence |
|---|---|
| Install callback | [drawGeometry](../../../asm/overlay16/cmodel.s#L317-L324) installs the [initializer](../../../asm/overlay16/cmodel.s#L71-L84) which selects callback timing 3. |
| Process a node | [SDK node handler](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L2772-L2784) calls that callback at timing 3. The [flag 2 branch](../../../asm/overlay16/cmodel.s#L102-L120) reads the current matrix into the indexed slot. |
| Wait for geometry | [Matrix read](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L4489-L4511) flushes the buffer, then retries until [the hardware busy test clears](../../../lib/TwlSDK/asm/gx/libgx.s#L572-L586). The [flush itself](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L4319-L4354) can wait for an outstanding display list. |

**Edit.** Count reads and ticks per model first. Build a required-node mask at setup and skip readback for nodes with no consumers. Keep the [face attachment](../../../asm/overlay16/compositemodel.s#L115-L161) to the [head node](../../../asm/overlay16/compositemodel.s#L1511-L1514), [shadow joint](../../../asm/overlay16/cmodel.s#L346-L356) and any effect anchors. Leave the [camera rig](../../../asm/arm9_0205244c.s#L727-L759) alone. A busy loop in the code proves a potential wait. Its duration depends on outstanding work.

## 4. Avoid two material lookups per material

[drawGeometry](../../../asm/overlay16/cmodel.s#L299-L309) fetches the model twice. The SDK [walks its complete material list twice](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L4977-L5018). Both [diffuse](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L4900-L4937) and [alpha](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L4939-L4975) resolve the same dictionary entry, mask the target word and store it without checking whether the value changed.

| Local effect models, excluding shared effects | Material counts from NSBMD | Setter calls if each reaches drawGeometry once |
|---|---|---:|
| Grand Fire | 46 + 1 | 94 |
| Raiou Inferno | 23 + 23 + 28 | 148 |
| Tempest Break | 6 + 20 + 16 | 84 |
| The Crest | 37 + 23 + 17 | 154 |

**Edit.** First resolve the model once and combine both passes into one lookup per material, preserving both masks. Cache applied values only after tracking writes to the shared resource. Test alternating instances with different colors and the [Zeal Beyond alpha ramp](../../../src/ZealBeyond.cpp#L325-L349). The table counts possible calls under the stated condition. It does not assume all effects are visible together.

## 5. Remove handler-table copies at script dispatch

[executeEvents](../../../src/script/CSceneScriptThread.cpp#L438-L475) visits unfinished commands and [routes category 3](../../../src/script/CSceneScriptThread.cpp#L486-L498) to the overlay. [Two setup opcodes](../../../asm/overlay16/scenescriptthread.s#L1612-L1649) take early exits. On the ordinary path, the handler does the following before choosing one function.

| Operation | Evidence | Stack bytes written |
|---|---|---:|
| Copy handler table | [136 iterations of four words plus two trailing words](../../../asm/overlay16/scenescriptthread.s#L1650-L1660) | 2,184 |
| Overwrite 97 entries | [194 word stores](../../../asm/overlay16/scenescriptthread.s#L1661-L1858) using [an eight-byte zero value](../../../asm/arm9_rodata_0208bfb0.s#L3-L5) | 776 |
| Total table setup per ordinary call | Excludes stack frame saves and handler work | **2,960** |

I checked the linked overlay. All 194 overwritten words were already zero in the source table. [Grand Fire's opening block](../../../files/data_iz/script/act/act00104270.act#L48-L57) contains three player clip commands, one ball clip, two effect clips and a camera command. One dispatch each means **20,720 bytes of stack writes** for that block. This count applies to the block. It says nothing about cache misses or how often the block executes.

**Edit.** Use an immutable table of member-function pointers with explicit null entries. Preserve [special cases, fallback and member dispatch](../../../asm/overlay16/scenescriptthread.s#L1859-L1929). Test ordinary, null, special and waiting commands. [Category 4](../../../asm/overlay16/scenescriptthread.s#L1933-L1955) has its own 2,408-byte copy and separate routing. Measure it separately. This optimization is most relevant when a cut starts many commands at once.

## What could explain uneven motion?

**Fractional sampling has a distinct code path.** Grand Fire's three opening player clips start at frames 1, 101 and 201. Each uses speed 1024/4096. [Clip initialization](../../../asm/overlay16/cmodelcfg.s#L191-L205) sets the starting frame and speed. [Playback](../../../asm/overlay16/cmodelcfg.s#L364-L379) adds elapsed ticks times speed. At two ticks per update, all three therefore alternate integer and half-frame samples if started together.

All three body variants set animation flag 1. Each has 22 nodes and 18–20 nonconstant rotation tracks. The [SDK tests the fractional bits and flag](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L5646-L5672) and [chooses a rotation routine](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L5737-L5760). The [interpolation path](../../../lib/TwlSystem/asm/g3d/libnnsg3d.s#L6690-L6784) can decode two rotations and normalize vectors. Compare whole and half samples in the same moving shot. If that difference is material, test precomputed half-frame samples for the expensive tracks, accounting for RAM and checking identical poses. Rounding frames would lose motion detail.

**Swap timing remains a hypothesis.** [finishFrame](../../../src/C3DDevice.cpp#L125-L145) issues a swap before [the main loop arms its wait](../../../asm/gamemain.s#L785-L825). The [interrupt](../../../src/izmain.cpp#L35-L55) releases that wait at two or more refreshes. The loop derives `gDeltaTime` from a separate counter difference. This order allows uneven animation steps and uneven display intervals to be investigated independently. It does not establish a missed swap. Record VBlank sequence and scanline at swap request, elapsed ticks at interrupt release and a visible frame marker before changing the scheduler.

**Separate field and loading costs.** Only [Daybreak](../../../src/Daybreak.cpp#L158-L173) takes the named stadium animation branch. It [rewrites and flushes display lists](../../../src/Daybreak.cpp#L107-L150) and [tests 142 rain candidates](../../../src/Daybreak.cpp#L24-L83) before clipping. Cache command offsets and skip unchanged sign colors if the issue is field-specific. For entry hitches, [decompression under the file queue mutex](../../../src/CFileIO.cpp#L635-L675) and [deferred texture uploads](../../../src/C3DVramMan.cpp#L299-L311) merit separate timing. Neither explains a repeated slowdown without evidence of activity during the affected cut.

## Reproduce the evidence

Run `.venv/bin/python tools/fork/hissatsu_evidence.py` from the repository root with matching `build/main.nef`, `build/main.sbin` and `build/overlay16.sbin` from the same build. The [read-only check](../../../tools/fork/hissatsu_evidence.py) disassembles the dispatcher, checks the overwritten table entries, scans the act files and reads the material and animation data using the repository's parsers. It reports static counts. See the [measurement appendix](performance-measurements.md) for the separate emulator experiment and hardware test procedure.
