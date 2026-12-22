function 1, 0x2000, 1, 2, 3 {
    load_sprite 0, L2
    sprite_fullscreen 0
    show_sprite 0, 1
    op_306a 0, 1.0, 1.0, 1
    fade_in 1
    wait L3, 16385
    fade_out 1
    free_sprite 0
}
function 2, 0x2001, 1, 2, 4 {
    load_sprite L4, L2
    sprite_fullscreen L4
    show_sprite L4, 1
    op_306a L4, 1.0, 1.0, 1
    fade_in 1
}
function 3, 0x2002, 1, 4 {
    fade_out 1
    free_sprite 0
}
function 4, 0x2003, 1, 2, 4, 5, 6, 3, 7 {
    load_sprite L4, L2, L7
    set_sprite_pos L4, L5, L6
    show_sprite L4, 1
    op_306a L4, 0.0, 1.0, 30
    wait L3, 16385
    op_306a L4, 1.0, 0.0, 30
    free_sprite L4
}
function 5, 0x2004, 1, 2, 4, 5, 6, 3 {
    call_2003 L1, L2, L4, L5, L6, L3, 0
}
function 6, 0x2005, 1, 2, 4, 5, 6 {
    load_sprite L4, L2
    set_sprite_pos L4, L5, L6
    show_sprite L4, 1
    op_306a L4, 0.0, 1.0, 30
}
function 7, 0x2006, 1, 4 {
    op_306a L4, 1.0, 0.0, 30
    free_sprite L4
}
function 8, 0x2007, 1, 2, 4, 5, 6, 3 {
    load_sprite L4, L2
    set_sprite_pos L4, sub(L5, 256), L6
    show_sprite L4, 1
    move_sprite L4, L5, L6, L3
}
function 9, 0x2008, 1, 4, 5, 6, 3 {
    move_sprite L4, add(L5, 256), L6, L3
    free_sprite L4
}
function 10, 0x2009, 8 {
    fade_in 1 &
    load_se_bank 1, "2D_014"
    load_sprite 0, L8, 0, 25000
    set_sprite_pos 0, -256, 0
    show_sprite 0, 1
    play_se 1, 215 &
    move_sprite 0, 0, 0, 16
    wait -1, 16385
    play_se 0, 1
    move_sprite 0, 256, 0, 6
    free_sprite 0
}
function 11, 0x200A, 9 {
    fade_in 1 &
    load_sprite 0, L9, 0, 25000
    set_sprite_pos 0, -256, 0
    show_sprite 0, 1
    move_sprite 0, 0, 0, 16
    wait -1, 16385
    play_se 0, 1
    move_sprite 0, 256, 0, 6
    free_sprite 0
}
function 12, 0x1019 {
    if eq(op_4025(), op_4003(op_4008())) {
        op_3006 1
        if eq(op_4085(), 5) {
            if eq(op_4025(), 1) {
                set &L10, 110001
            }
            else 3 {
                set &L10, 110011
            }
        }
        else 2 {
            if eq(op_4025(), 1) {
                set &L10, 110000
            }
            else 3 {
                set &L10, 110010
            }
        }
        call_external 3, L10, 0x1001
    }
    else 1 {
        op_3053
        play_result_jingle &
    }
}
function 13, 0x200B {
    op_3070 "■試合終了演出" &
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        op_3017 0, "J04.SAD" &
        fade_in 1 &
        op_2004 0, "gmdn_v00", 0, 32, 16, 300
    }
    else 1
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        op_3017 0, "J05.SAD" &
        fade_in 1 &
        op_2004 0, "gmdn_v02", 0, 32, 16, 300
    }
    else 1
    if or(lt(op_4006(1), op_4006(2)), and(eq(op_4085(), 5), not(op_406c()))) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        op_3017 0, "J05.SAD" &
        fade_in 1 &
        op_2004 0, "gmdn_v01", 0, 32, 16, 300
    }
    else 1 {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        op_3017 0, "J05.SAD" &
        fade_in 1 &
        op_3070 "■■■試合結果が不正です■■■"
    }
}
function 14, 0x200C {
    if and(le(2, G10), eq(G9, 0)) {
        if eq(op_406c(), 1) {
            set &G9, 1
            op_3070 "■■■ゲーム勝利■■■"
        }
        else 2 {
            set &G9, 3
            op_3070 "■■■ゲーム敗北■■■"
        }
    }
    else 1 {
        op_3070 "■■■試合勝敗結果=%d■■■", G9
    }
    if ne(G26, 0) {
        op_4047 2, G26
    }
    set &F1, 0
    set &G12, 0
    set &G21, 0
    set &G26, 0
    op_3018 0, 0, 500
    queue_game_mode 3
}
function 15, 0x200D {
    op_3070 "■MatchFieldSelect"
    override_match_settings op_40e2(op_4027()), 0, 0
}
function 16, 0x200E {
    op_308a 0
    op_307b
    fade_in 1
}
function 17, 0x200F {
    op_3018 0, 0, 500
    op_200c
}
function 18, 0x2010 {
    if eq(op_406c(), 1) {
        op_3011 0, "J15", 500
        timeline 0 {
            at_frame 10 {
                call_2003 1, "mbdn_u02", 0, 0, 80, 200, 0
                set &G9, 1
            }
            at_frame 0 {
                op_3012 0, 0
                wait 100
            }
        }
        op_3017 0, "J17_LOOP.SAD"
    }
    else 1 {
        op_3011 0, "J16", 500
        timeline 0 {
            at_frame 0 {
                call_2003 1, "mbdn_u02", 0, 0, 80, 200, 2
                set &G9, 3
            }
            at_frame 0 {
                op_3012 0, 0
                wait 100
            }
        }
    }
}
function 19, 0x2011, 11 {
    if le(37032768, L11) {
        set &L11, sub(L11, 32768)
    }
    if op_40b7(L11) {
        op_3070 "■MatchTalkFile=%d", L11
    }
    else 1 {
        if eq(op_40bd(sub(L11, 37000000)), 1) {
            set &L12, rand(9995, 9996)
        }
        else 2
        if eq(op_40bd(sub(L11, 37000000)), 2) {
            set &L12, rand(9997, 9998)
        }
        else 2 {
            set &L12, 9999
        }
        set &L11, add(L12, 37000000)
        op_3070 "■■MatchTalkFile=%d", L11
    }
    return L11
}
function 20, 0x2012, 13 {
    set &G21, op_406a(L13, rand(1, 11))
    if eq(G21, 0) {
        op_3070 "■フィールドに空きがあった"
        set &G21, op_406a(L13, 1)
    }
    set &F2, add(37000000, G21)
}
function 21, 0x2013 {
    set &G12, 0
    set &G21, 0
}
function 22, 0x2015 {
    op_3070 "■試合終了" &
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        set &G12, 10
        op_2012 1
    }
    else 1
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        set &G12, 9
        op_2012 1
    }
    else 1 {
        set &G12, 9
        op_2012 2
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        set &G12, 11
        op_2012 2
    }
    else 1
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        set &G12, 12
        op_2012 2
    }
    else 1 {
        set &G12, 12
        op_2012 1
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    op_2013
    if and(eq(and(F1, 4096), 4096), not(op_406c())) {
        op_2014
    }
}
function 23, 0x2016 {
    op_3070 "■ゴールした"
    set &G12, 1
    set &F2, add(37000000, op_4008())
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    set &G12, 2
    if eq(op_4025(), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    op_2013
}
function 24, 0x2017 {
    op_3070 "■オウンゴール"
    set &G12, 3
    set &F2, add(37000000, op_4008())
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    set &G12, 4
    if eq(op_4025(), 1) {
        set &F2, add(37000000, op_406a(1, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(2, 1))
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    op_2013
}
function 25, 0x2018 {
    op_3070 "■シュートキーパーにとられる"
    set &G12, 5
    set &F2, add(37000000, op_4009())
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    set &G12, 6
    if eq(op_4003(op_4009()), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    op_2013
}
function 26, 0x2019 {
    op_3070 "■シュート枠外へ"
    set &G12, 7
    set &F2, add(37000000, op_4009())
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    set &G12, 8
    if eq(op_4003(op_4009()), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    op_2013
}
function 27, 0x201A {
    op_3070 "■前半終了"
    if ne(match_end_rule(), 9) {
        if eq(op_4006(2), op_4006(1)) {
            set &G12, 14
            op_2012 1
        }
        else 2
        if lt(op_4006(2), op_4006(1)) {
            set &G12, 13
            op_2012 1
        }
        else 2 {
            set &G12, 13
            op_2012 2
        }
        set &F2, op_2011(F2)
        call_external 1, F2, 0x2000
        if eq(op_4006(2), op_4006(1)) {
            set &G12, 15
            op_2012 2
        }
        else 2
        if lt(op_4006(2), op_4006(1)) {
            set &G12, 16
            op_2012 2
        }
        else 2 {
            set &G12, 16
            op_2012 1
        }
        set &F2, op_2011(F2)
        call_external 1, F2, 0x2000
    }
    else 1 {
        if not(and(F1, 16)) {
            op_200b
            op_2015
        }
    }
    op_2013
}
function 28, 0x201B {
    op_3070 "■後半戦終了"
    if and(eq(op_4006(2), op_4006(1)), and(ne(match_end_rule(), 10), and(ne(match_end_rule(), 1), not(and(le(5, match_end_rule()), lt(match_end_rule(), 8)))))) {
        if eq(match_end_rule(), 3) {
            set &G12, 23
            op_2012 1
            set &F2, op_2011(F2)
            call_external 1, F2, 0x2000
            set &G12, 24
            op_2012 2
            set &F2, op_2011(F2)
            call_external 1, F2, 0x2000
        }
        else 2 {
            set &G12, 17
            op_2012 1
            set &F2, op_2011(F2)
            call_external 1, F2, 0x2000
            set &G12, 18
            op_2012 2
            set &F2, op_2011(F2)
            call_external 1, F2, 0x2000
        }
    }
    else 1 {
        if not(and(F1, 16)) {
            op_200b
            op_2015
        }
    }
    op_2013
}
function 29, 0x201C {
    op_3070 "■延長前半終了"
    if eq(op_4006(2), op_4006(1)) {
        set &G12, 20
        op_2012 1
    }
    else 1
    if lt(op_4006(2), op_4006(1)) {
        set &G12, 19
        op_2012 1
    }
    else 1 {
        set &G12, 19
        op_2012 2
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    if eq(op_4006(2), op_4006(1)) {
        set &G12, 21
        op_2012 2
    }
    else 1
    if lt(op_4006(2), op_4006(1)) {
        set &G12, 22
        op_2012 2
    }
    else 1 {
        set &G12, 22
        op_2012 1
    }
    set &F2, op_2011(F2)
    call_external 1, F2, 0x2000
    op_2013
}
function 30, 0x201D {
    op_3070 "■延長後半終了"
    if and(eq(op_4006(2), op_4006(1)), or(eq(match_end_rule(), 3), eq(match_end_rule(), 4), eq(match_end_rule(), 8))) {
        set &G12, 23
        op_2012 1
        set &F2, op_2011(F2)
        call_external 1, F2, 0x2000
        set &G12, 24
        op_2012 2
        set &F2, op_2011(F2)
        call_external 1, F2, 0x2000
    }
    else 1 {
        if not(and(F1, 16)) {
            op_200b
            op_2015
        }
    }
    op_2013
}
function 31, 0x201E {
    op_3070 "■延長ＰＫ終了"
    if not(and(F1, 16)) {
        op_200b
        op_2015
    }
    op_2013
}
function 32, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F1, 1)) {
    op_2016
}
function 33, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F1, 2)) {
    op_2017
}
function 34, 0x100C
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_2018
}
function 35, 0x100D
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_2018
}
function 36, 0x100C
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2019
}
function 37, 0x100D
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2019
}
function 38, 0x1005
guard not(and(F1, 32)) {
    op_201a
}
function 39, 0x1006
guard not(and(F1, 64)) {
    op_201b
}
function 40, 0x1007
guard not(and(F1, 128)) {
    op_201c
}
function 41, 0x1008
guard not(and(F1, 256)) {
    op_201d
}
function 42, 0x1029
guard not(and(F1, 256)) {
    op_201e
}
function 43, 0x1003 {
    op_2001 1, "mpd_m01", 0
    wait -1, 16384
    op_2002 1, 0
    op_40b3 1
    set &F1, or(F1, 4096)
    set &F3, 20
    op_4086 2, 10, -1
    op_4067 0
}
function 44, 0x1026
guard eq(F3, 20) {
    op_301a 2, add(3147, 32768), 0, 2
    op_301d @"マーク！　ディラン！\n{決|き}めるぞ！", ""
    op_301a 2, add(3150, 32768), 0, 1
    op_301d @"オーケー！　\nビッグサプライズだね！"
    op_301e
    op_40e7 1
    fade_out 1
    op_4060 add(3149, 32768)
    set &F4, op_4103(add(3149, 32768), 2)
    set &F5, op_4104(add(3149, 32768), 2)
    op_4105 add(3147, 32768), F4, F5, 2
    op_4105 add(3150, 32768), F4, F5, 2
    op_40e7 1
    op_40fc 1
    op_309e 2, 10 &
    call_external 3, op_40ef(10), 0x1001
    op_309f
    op_40fd 1, op_4103(add(3149, 32768)), op_4104(add(3149, 32768))
    fade_in 1
    op_301a 1, 14, 0, 2
    op_301d @"ああっ！\nゴール{前|まえ}がガラ{空|あ}きですよ！", "", ""
    op_301a 1, 0, 0, 2 &
    op_301a 2, add(3149, 32768), 0, 2
    op_301d @"{行|い}くぞ！　「グランフェンリル」！", ""
    op_301e
    fade_out 1
    op_40e7 0
    op_40ad op_406a(1, 1), 50, 98
    op_310d op_406a(1, 1), 270, 30, 0
    op_3006 1
    call_external 3, 900701, 0x1001
    set &G22, op_401b(1)
    call_external 3, 905104, 0x1001
    call_external 3, 905101, 0x1001
    op_40e4 2
    op_404e 2, add(op_4006(2), 1)
    op_40c8 add(3149, 32768)
    op_3051
    op_3053
    op_3054
    op_40fa 50, 100, 0, 2
    op_3006 0
    op_40e7 0
    fade_in 1
    op_301a 1, 1, 9, 2
    op_301d @"うわあああっ！！"
    op_301a 1, 0, 0, 2 &
    op_301a 2, add(3150, 32768), 0, 2
    op_301d @"ヒャッホウ！\nギンギンに{決|き}まったね　カズヤ！", ""
    op_301a 2, add(3149, 32768), 0, 1
    op_301d @"カズヤ？　どうした\nすごい{汗|あせ}だぞ。", ""
    op_301a 2, add(3147, 32768), 9, 1
    op_301d @"…はあ　はあ。\n{円堂|えんどう}！　この{試合|しあい}は…\nオレたちが{勝|か}つ！！", "", "", ""
    op_301a 2, 0, 0, 2 &
    op_301a 1, 1, 10, 2
    op_301d @"ぐっ…　{負|ま}けるもんか！\n{次|つぎ}は{止|と}めてみせるぜ　{一之瀬|いちのせ}！", "", "", "", ""
    op_301a 1, 14, 0, 1
    op_301d @"なんだか　こわいくらいの\n{迫力|はくりょく}ですね。\n{一之瀬|いちのせ}さんもキャプテンも…。", "", ""
    op_301a 1, 15, 0, 1
    op_301d @"…。"
    op_301e
    fade_in 0
    op_40c3 1, 1
    op_40e5 0
    op_40fd 0
    set &F3, 30
    op_4067 15
}
function 45, 0x1026
guard eq(F3, 30) {
    op_301a 2, add(3147, 32768), 9, 2
    op_301d @"はあ　はあ　はあ…。\nまだだ…　まだ{終|お}わりじゃない…！", ""
    op_301a 2, 1817, 0, 1
    op_301d @"イチノセ…　{交代|こうたい}だ。", ""
    op_301a 2, add(3147, 32768), 0, 1
    op_301d @"えっ…！？"
    op_301a 2, add(3149, 32768), 0, 1
    op_301d @"{監督|かんとく}！\nなぜカズヤを{下|さ}げるんですか！？", "", ""
    op_301a 2, add(3150, 32768), 0, 1
    op_301d @"そうです！\nギンギンに{攻|せ}めている\nとこだっていうのに！", ""
    op_301a 2, add(3147, 32768), 0, 1
    op_301d @"{監督|かんとく}！\nおねがいです　このまま\n{戦|たたか}わせてください！", "", ""
    op_301a 2, 1817, 0, 1
    op_301d @"おまえは　ずっと{全力|ぜんりょく}の\n{戦|たたか}いをしてきた。\n{疲労|ひろう}がはげしいはずだ。", "", "", ""
    op_301a 2, add(3147, 32768), 0, 1
    op_301d @"{大丈夫|だいじょうぶ}です　まだやれます！\n{今日|きょう}は{特別|とくべつ}な{試合|しあい}なんだ…。\nオレは{最後|さいご}までピッチに{立|た}っていたい！", "", "", "", "", "", ""
    op_301a 2, 1817, 0, 1
    op_301d @"…。"
    op_301a 2, add(3147, 32768), 9, 1
    op_301d @"いやだ…　オレはまだ…。"
    op_301a 2, 1817, 0, 1
    op_301d @"…わたしには{選手|せんしゅ}を{守|まも}る\n{責任|せきにん}がある。\nもう{交代|こうたい}はみとめられた。", "", "", "", ""
    op_301a 2, add(3145, 32768), 5, 1
    op_301d @"{監督|かんとく}！　もしかして…\n{一之瀬|いちのせ}の{身体|からだ}のことを？", "", "", ""
    op_301a 2, add(3147, 32768), 9, 1
    op_301d @"く……。"
    op_301a 2, add(3147, 32768), 0, 1
    op_301d @"…。\n…みんな　{後|あと}は{頼|たの}む。", "", ""
    op_301a 2, 0, 0, 2 &
    op_301a 1, 1, 0, 2
    op_301d @"{一之瀬|いちのせ}…！", ""
    op_301e
    fade_out 1
    op_2001 1, "c3t0703", 0
    wait 120
    op_301a 2, 1114, 0, 1
    op_306b 1
    op_3019 "イチノセ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    op_301d @"{試合|しあい}がつづいているのに…\nあの{中|なか}にオレはいない…。", "", ""
    op_3019 "イチノセ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    op_301d @"これが　オレのサッカーの\n{終|お}わりだって{言|い}うのか…？", "", ""
    op_3019 "イチノセ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    op_301d @"……だったら　なんなんだ。\nこの{胸|むね}の{奥|おく}から\n{燃|も}え{上|あ}がるものは……。", "", "", "", ""
    op_301a 2, 0, 0, 2 &
    op_301a 1, 1, 0, 2
    op_301d @"…{一之瀬|いちのせ}の{気|き}もちは\nまだピッチにある。\nオレは　それに{応|こた}える！", "", "", ""
    op_301a 1, 0, 0, 2 &
    op_301a 2, 1114, 0, 1
    op_306b 1
    op_3019 "イチノセ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    op_301d @"オレは…　いやだ！\nこれが{最後|さいご}だなんて！！", ""
    op_3019 "イチノセ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    op_301d @"オレは…　オレは……。"
    op_3019 "イチノセ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    op_301d @"オレは…　サッカーがしたいんだ！！"
    op_301e
    op_2002 1, 0
    op_40e7 1
    if eq(op_401c(), add(3147, 32768)) {
        op_4060 op_400f(1, 2)
    }
    op_4073 3147, 16, 2
    op_4120
    op_411d
    op_3100 3156, 1
    op_40e7 0
    op_40e5 0
    fade_in 1
    set &F3, 40
}
function 46, 0x1004 {
    op_200c
}
function 47, 0x2014 {
    timeline 0 {
        at_frame 0 {
        }
        at_frame 0 {
            fade_out 1, 30
        }
        at_frame 0 {
            stop_bgm 0, 0, 500
        }
        at_frame 0 {
            op_3018 0, 0, 500
        }
    }
    fade_out 1
    op_2001 1, "edn_bg00", 0
    op_306b 1
    op_301c 5, 2, 0, 0, 0, 0
    op_301d @"こうして　オレたちの\n{世界|せかい}への{挑戦|ちょうせん}が\n{終|お}わってしまった。", "", "", ""
    op_301c 5, 2, 0, 0, 0, 0
    op_301d @"{本当|ほんとう}に　ここで{終|お}わってしまって\nいいんだろうか…。", "", ""
    op_301e
    wait 30
    op_301a 1, 1, 9, 2
    op_301d @"ダメだ　ダメだ！\nこんなところで\nあきらめちゃいけないっ！！"
    op_301a 1, 30, 0, 2
    op_301d @"{円堂|えんどう}！\nここで　とっておきの{情報|じょうほう}だ。", "", ""
    op_301a 1, 30, 0, 1
    op_301d @"{後半|こうはん}の　マークのシュートは\nどうやっても　{止|と}められないと{思|おも}う…。", "", "", ""
    op_301a 1, 30, 0, 1
    op_301d @"だから　オレたちは\n２{点|てん}{取|と}り{返|かえ}せばいいんだ！", "", "", ""
    op_301a 1, 1, 2, 2
    op_301d @"そっか！　よーっし！\n{次|つぎ}こそは　ゼッタイに{勝|か}つぞー！", "", ""
    op_301e
    op_301e
    fade_out 1
    op_2002 1, 0
    load_se_bank 1, "2D_406"
    play_se 1, 1 &
    op_2000 1, "go_01", 180
    op_307c
    queue_game_mode 1
}
