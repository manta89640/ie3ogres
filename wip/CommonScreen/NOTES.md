# CommonScreen / CommonSubScreen / CommonMainScreen (asm/commonscreen.s, commonsubscreen.s, commonmainscreen.s)

Status: all non-dtor functions match byte-for-byte when split into three TUs
(CommonScreen.cpp, CommonSubScreen.cpp, CommonMainScreen.cpp).  Header patch makes
isWirelessSyncActive, receiveWirelessData, canSendWirelessData, writeWirelessData and isBrightAdjusted return BOOL.

Remaining problem: the CommonSubScreen destructors.
  orig: 0x0202B210 D0 (deleting, 0x14)  | Sub methods 0x224..0x2a8 | 0x0202B2AC D1 (bx lr)
  ours: Sub methods 0x210..0x294 | D0 0x298 | D1 0x2ac
mwcc emits them as weak (STB_LOPROC) sections after the strong functions; mwld keeps
them in file order.  Tried: dtor inline (default), dtor out-of-line at top / bottom
-> D1,D2,D0 together.  Hypothesis to test: D0 at 0x210 is emitted as a weak by the
*CommonScreen* TU (linked first) and D1 by the Sub TU.  Also rename FUN_0202b210 /
FUN_0202b2ac in asm/gamemodes_0.s + .inc to _ZN15CommonSubScreenD0Ev / D1Ev.
