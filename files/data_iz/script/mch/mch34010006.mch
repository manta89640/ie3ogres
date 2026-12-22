function 1, 0x2000 {
    op_3006 1
    if eq(op_4014(), 1) {
        if ge(op_4012(1), 100) {
            call_external 3, op_406d(op_4012(1)), 0x1001
            return
        }
    }
    else 1 {
        if ge(op_4012(2), 100) {
            call_external 3, op_406d(op_4012(2)), 0x1001
            return
        }
    }
    if ge(op_4012(1), 100) {
        call_external 3, 12000, 0x1001
        return
    }
    else 1
    if ge(op_4012(2), 100) {
        call_external 3, 12001, 0x1001
        return
    }
    if op_4017() {
        call_external 3, 50000, 0x1001
    }
    if op_40b2() {
        set &L1, 11000
        switch op_4012(1) {
            case 3, 2
            set &L1, add(L1, 20)
            break 3
        }
        switch op_4012(2) {
            case 3, 11
            set &L1, add(L1, 1)
            break 3
        }
    }
    else 1 {
        set &L1, 10000
        switch op_4012(1) {
            case 3, 2
            set &L1, add(L1, 20)
            break 3
        }
        switch op_4012(2) {
            case 3, 11
            set &L1, add(L1, 1)
            break 3
        }
    }
    call_external 3, L1, 0x1001
}
function 2, 0x2001 {
    op_3006 1
    set &L1, op_406d(op_400b())
    call_external 3, L1, 0x1001
}
function 3, 0x2002 {
    op_3006 1
    op_3070 "Kicker= %d", op_400b()
    op_3070 "GK    = %d", op_400c()
    set &L1, op_406d(op_400c())
    if eq(op_400d(), 0) {
        if lt(op_400c(), 100) {
            if and(ge(op_400b(), 100), lt(op_400b(), 496)) {
                set &L1, 100001
            }
        }
    }
    call_external 3, L1, 0x1001
}
function 4, 0x2003, 2 {
    set &L3, op_40ae(L2)
    set &L4, op_40af(L2)
    if lt(L3, 0) {
        set &L3, 5
    }
    if gt(L3, 100) {
        set &L3, 95
    }
    if lt(L4, 0) {
        set &L4, 5
    }
    if gt(L4, 100) {
        set &L4, 95
    }
    op_40ad L2, L3, L4
}
function 5, 0x2004, 2 {
    set &L3, op_40ae(L2)
    set &L4, op_40af(L2)
    if lt(L3, 0) {
        set &L3, 5
    }
    if gt(L3, 100) {
        set &L3, 95
    }
    if lt(L4, 10) {
        set &L4, 15
    }
    if gt(L4, 100) {
        set &L4, 95
    }
    op_40ad L2, L3, L4
}
function 6, 0x2005 {
    if eq(op_4109(), 1) {
        if op_410d(op_40ee(1)) {
            op_3006 1
        }
        call_external 3, op_40ef(op_40ee(1)), 0x1001
    }
    else 1
    if eq(op_4109(), 2) {
        if op_410d(op_40ee(2)) {
            op_3006 1
        }
        call_external 3, op_40ef(op_40ee(2)), 0x1001
    }
    else 1 {
        call_external 3, 450000, 0x1001
    }
}
function 7, 0x2006 {
    while 1 {
        open_message_window 5, 1, 0, 0, 0, 0
        show_message @"イナズマジャパンと{共|とも}に\n{世界|せかい}{一|いち}になることを\n{夢|ゆめ}{見|み}ているようです！", "", "", "", "", ""
        show_message @"{仲間|なかま}にしますか？", "" &
        show_yes_no_choice
        if first_choice_selected() {
            close_message
            fade_out 0
            op_307e 29
            break 3
        }
        else 2 {
            show_message @"{本当|ほんとう}に{仲間|なかま}にしなくていいのですね？", "", "" &
            show_yes_no_choice
            if first_choice_selected() {
                close_message
                fade_out 0
                op_307e 30
                break 4
            }
        }
    }
}
function 8, 0x2007, 5, 6, 7 {
    load_sprite 0, L6
    sprite_fullscreen 0
    show_sprite 0, 1
    op_306a 0, 1.0, 1.0, 1
    fade_in 1
    wait L7, 16385
    fade_out 1
    free_sprite 0
}
function 9, 0x2008, 5, 6, 8 {
    load_sprite L8, L6
    sprite_fullscreen L8
    show_sprite L8, 1
    op_306a L8, 1.0, 1.0, 1
    fade_in 1
}
function 10, 0x2009, 5, 8 {
    fade_out 1
    free_sprite 0
}
function 11, 0x200A, 5, 6, 8, 9, 10, 7, 11 {
    load_sprite L8, L6, L11
    set_sprite_pos L8, L9, L10
    show_sprite L8, 1
    op_306a L8, 0.0, 1.0, 30
    wait L7, 16385
    op_306a L8, 1.0, 0.0, 30
    free_sprite L8
}
function 12, 0x200B, 5, 6, 8, 9, 10, 7 {
    op_200a L5, L6, L8, L9, L10, L7, 0
}
function 13, 0x200C, 5, 6, 8, 9, 10 {
    load_sprite L8, L6
    set_sprite_pos L8, L9, L10
    show_sprite L8, 1
    op_306a L8, 0.0, 1.0, 30
}
function 14, 0x200D, 5, 8 {
    op_306a L8, 1.0, 0.0, 30
    free_sprite L8
}
function 15, 0x200E, 5, 6, 8, 9, 10, 7 {
    load_sprite L8, L6
    set_sprite_pos L8, sub(L9, 256), L10
    show_sprite L8, 1
    move_sprite L8, L9, L10, L7 &5
}
function 16, 0x200F, 5, 8, 9, 10, 7 {
    move_sprite L8, add(L9, 256), L10, L7
    free_sprite L8
}
function 17, 0x2010, 12 {
    fade_in 1 &
    load_se_bank 1, "2D_014"
    load_sprite 0, L12, 0, 25000
    set_sprite_pos 0, -256, 0
    show_sprite 0, 1
    play_se 1, 215 &
    move_sprite 0, 0, 0, 16
    wait -1, 16385
    play_se 0, 1
    move_sprite 0, 256, 0, 6
    free_sprite 0
}
function 18, 0x2011, 13 {
    fade_in 1 &
    load_sprite 0, L13, 0, 25000
    set_sprite_pos 0, -256, 0
    show_sprite 0, 1
    move_sprite 0, 0, 0, 16
    wait -1, 16385
    play_se 0, 1
    move_sprite 0, 256, 0, 6
    free_sprite 0
}
function 19, 0x1019 {
    if eq(op_4025(), op_4003(op_4008())) {
        op_3006 1
        if eq(op_4085(), 5) {
            if eq(op_4025(), 1) {
                set &L1, 110001
            }
            else 3 {
                set &L1, 110011
            }
        }
        else 2 {
            if eq(op_4025(), 1) {
                set &L1, 110000
            }
            else 3 {
                set &L1, 110010
            }
        }
        call_external 3, L1, 0x1001
    }
    else 1 {
        update_goal_scoreboard
        play_result_jingle &
    }
}
function 20, 0x2012, 14 {
    set &G34, or(G34, L14)
}
function 21, 0x2013 {
    op_3070 "■試合終了演出" &
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J04.SAD" &
        fade_in 1 &
        op_200b 0, "gmdn_v00", 0, 32, 16, 300
    }
    else 1
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J05.SAD" &
        fade_in 1 &
        op_200b 0, "gmdn_v02", 0, 32, 16, 300
    }
    else 1
    if or(lt(op_4006(1), op_4006(2)), and(eq(op_4085(), 5), not(op_406c()))) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J05.SAD" &
        fade_in 1 &
        op_200b 0, "gmdn_v01", 0, 32, 16, 300
    }
    else 1 {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J05.SAD" &
        fade_in 1 &
        op_3070 "■■■試合結果が不正です■■■"
    }
}
function 22, 0x2014 {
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
        load_script_slot 2, G26
    }
    set &F5, 0
    set &G12, 0
    set &G21, 0
    set &G26, 0
    stop_stream 0, 0, 500
    queue_game_mode 3
}
function 23, 0x2015 {
    op_3070 "■MatchFieldSelect"
    override_match_settings map_field_id(current_map_name()), 0, 0
}
function 24, 0x2016 {
    play_previous_bgm 0
    op_307b
    fade_in 1
}
function 25, 0x2017 {
    stop_stream 0, 0, 500
    op_2014
}
function 26, 0x2018 {
    if eq(op_406c(), 1) {
        set_bgm 0, "J15", 500
        timeline 0 {
            at_frame 10 {
                op_200a 1, "mbdn_u02", 0, 0, 80, 200, 0
                set &G9, 1
            }
            at_frame 0 {
                play_bgm 0, 0
                wait 100
            }
        }
        play_stream 0, "J17_LOOP.SAD"
    }
    else 1 {
        set_bgm 0, "J16", 500
        timeline 0 {
            at_frame 0 {
                op_200a 1, "mbdn_u02", 0, 0, 80, 200, 2
                set &G9, 3
            }
            at_frame 0 {
                play_bgm 0, 0
                wait 100
            }
        }
    }
}
function 27, 0x2019, 15 {
    if le(37032768, L15) {
        set &L15, sub(L15, 32768)
    }
    if event_exists(L15) {
        op_3070 "■MatchTalkFile=%d", L15
    }
    else 1 {
        if eq(unit_gender(sub(L15, 37000000)), 1) {
            set &L16, rand(9995, 9996)
        }
        else 2
        if eq(unit_gender(sub(L15, 37000000)), 2) {
            set &L16, rand(9997, 9998)
        }
        else 2 {
            set &L16, 9999
        }
        set &L15, add(L16, 37000000)
        op_3070 "■■MatchTalkFile=%d", L15
    }
    return L15
}
function 28, 0x201A, 17 {
    set &G21, op_406a(L17, rand(1, 11))
    if eq(G21, 0) {
        op_3070 "■フィールドに空きがあった"
        set &G21, op_406a(L17, 1)
    }
    set &F6, add(37000000, G21)
}
function 29, 0x201B {
    set &G12, 0
    set &G21, 0
}
function 30, 0x201D {
    op_3070 "■試合終了" &
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        set &G12, 10
        op_201a 1
    }
    else 1
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        set &G12, 9
        op_201a 1
    }
    else 1 {
        set &G12, 9
        op_201a 2
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        set &G12, 11
        op_201a 2
    }
    else 1
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        set &G12, 12
        op_201a 2
    }
    else 1 {
        set &G12, 12
        op_201a 1
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    op_201b
    if and(eq(and(F5, 4096), 4096), not(op_406c())) {
        op_201c
    }
}
function 31, 0x201E {
    op_3070 "■ゴールした"
    set &G12, 1
    set &F6, add(37000000, op_4008())
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    set &G12, 2
    if eq(op_4025(), 1) {
        set &F6, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(1, 1))
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    op_201b
}
function 32, 0x201F {
    op_3070 "■オウンゴール"
    set &G12, 3
    set &F6, add(37000000, op_4008())
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    set &G12, 4
    if eq(op_4025(), 1) {
        set &F6, add(37000000, op_406a(1, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(2, 1))
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    op_201b
}
function 33, 0x2020 {
    op_3070 "■シュートキーパーにとられる"
    set &G12, 5
    set &F6, add(37000000, op_4009())
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    set &G12, 6
    if eq(op_4003(op_4009()), 1) {
        set &F6, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(1, 1))
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    op_201b
}
function 34, 0x2021 {
    op_3070 "■シュート枠外へ"
    set &G12, 7
    set &F6, add(37000000, op_4009())
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    set &G12, 8
    if eq(op_4003(op_4009()), 1) {
        set &F6, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(1, 1))
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    op_201b
}
function 35, 0x2022 {
    op_3070 "■前半終了"
    if ne(match_end_rule(), 9) {
        if eq(op_4006(2), op_4006(1)) {
            set &G12, 14
            op_201a 1
        }
        else 2
        if lt(op_4006(2), op_4006(1)) {
            set &G12, 13
            op_201a 1
        }
        else 2 {
            set &G12, 13
            op_201a 2
        }
        set &F6, op_2019(F6)
        call_external 1, F6, 0x2000
        if eq(op_4006(2), op_4006(1)) {
            set &G12, 15
            op_201a 2
        }
        else 2
        if lt(op_4006(2), op_4006(1)) {
            set &G12, 16
            op_201a 2
        }
        else 2 {
            set &G12, 16
            op_201a 1
        }
        set &F6, op_2019(F6)
        call_external 1, F6, 0x2000
    }
    else 1 {
        if not(and(F5, 16)) {
            op_2013
            op_201d
        }
    }
    op_201b
}
function 36, 0x2023 {
    op_3070 "■後半戦終了"
    if and(eq(op_4006(2), op_4006(1)), and(ne(match_end_rule(), 10), and(ne(match_end_rule(), 1), not(and(le(5, match_end_rule()), lt(match_end_rule(), 8)))))) {
        if eq(match_end_rule(), 3) {
            set &G12, 23
            op_201a 1
            set &F6, op_2019(F6)
            call_external 1, F6, 0x2000
            set &G12, 24
            op_201a 2
            set &F6, op_2019(F6)
            call_external 1, F6, 0x2000
        }
        else 2 {
            set &G12, 17
            op_201a 1
            set &F6, op_2019(F6)
            call_external 1, F6, 0x2000
            set &G12, 18
            op_201a 2
            set &F6, op_2019(F6)
            call_external 1, F6, 0x2000
        }
    }
    else 1 {
        if not(and(F5, 16)) {
            op_2013
            op_201d
        }
    }
    op_201b
}
function 37, 0x2024 {
    op_3070 "■延長前半終了"
    if eq(op_4006(2), op_4006(1)) {
        set &G12, 20
        op_201a 1
    }
    else 1
    if lt(op_4006(2), op_4006(1)) {
        set &G12, 19
        op_201a 1
    }
    else 1 {
        set &G12, 19
        op_201a 2
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    if eq(op_4006(2), op_4006(1)) {
        set &G12, 21
        op_201a 2
    }
    else 1
    if lt(op_4006(2), op_4006(1)) {
        set &G12, 22
        op_201a 2
    }
    else 1 {
        set &G12, 22
        op_201a 1
    }
    set &F6, op_2019(F6)
    call_external 1, F6, 0x2000
    op_201b
}
function 38, 0x2025 {
    op_3070 "■延長後半終了"
    if and(eq(op_4006(2), op_4006(1)), or(eq(match_end_rule(), 3), eq(match_end_rule(), 4), eq(match_end_rule(), 8))) {
        set &G12, 23
        op_201a 1
        set &F6, op_2019(F6)
        call_external 1, F6, 0x2000
        set &G12, 24
        op_201a 2
        set &F6, op_2019(F6)
        call_external 1, F6, 0x2000
    }
    else 1 {
        if not(and(F5, 16)) {
            op_2013
            op_201d
        }
    }
    op_201b
}
function 39, 0x2026 {
    op_3070 "■延長ＰＫ終了"
    if not(and(F5, 16)) {
        op_2013
        op_201d
    }
    op_201b
}
function 40, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F5, 1)) {
    op_201e
}
function 41, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F5, 2)) {
    op_201f
}
function 42, 0x100C
guard ne(op_400d(), 0), not(and(F5, 4)) {
    op_2020
}
function 43, 0x100D
guard ne(op_400d(), 0), not(and(F5, 4)) {
    op_2020
}
function 44, 0x100C
guard eq(op_400d(), 0), not(and(F5, 8)) {
    op_2021
}
function 45, 0x100D
guard eq(op_400d(), 0), not(and(F5, 8)) {
    op_2021
}
function 46, 0x1005
guard not(and(F5, 32)) {
    op_2022
}
function 47, 0x1006
guard not(and(F5, 64)) {
    op_2023
}
function 48, 0x1007
guard not(and(F5, 128)) {
    op_2024
}
function 49, 0x1008
guard not(and(F5, 256)) {
    op_2025
}
function 50, 0x1029
guard not(and(F5, 256)) {
    op_2026
}
function 51, 0x2027 {
    fade_out 1
    op_406b -1, 0
    op_406b -2, 0
    op_4060 op_400f(1, 1)
    op_309e 2, 2 &
    call_external 3, op_40ef(2), 0x1001
    op_309f
    set &F1, 10
    op_40e7 1
    load_se_bank 1, "2D_000"
    fade_in 1
    timeline 0 {
        at_frame 0 {
            open_unit_message 2, add(3029, 32768), 0, 2
            show_message @"これが　オレたちの\n「ボックスロック・ディフェンス」！\nおまえたちに{抜|ぬ}け{出|だ}すことは{不可能|ふかのう}だ！", "", "", ""
            open_unit_message 2, 0, 0, 2 &
            open_unit_message 1, 12, 0, 2
            show_message @"あれは　ただの{戦術|せんじゅつ}ではありません！\nまるで{必殺技|ひっさつわざ}…。\nまさに「{必殺|ひっさつ}タクティクス」です！", "", "", ""
            open_unit_message 1, 10, 0, 1
            show_message @"…！　{雷門中|らいもんちゅう}で{綱海|つなみ}が{感|かん}じた\n{箱|はこ}の{中|なか}に{入|い}れられている{感|かん}じとは\nこれのことか！", "", "", "", "", "", "", ""
            close_message
        }
        at_frame 0 {
            op_3102 op_401c(), add(3029, 32768), 0
            op_40f6 0
            op_310e add(3029, 32768), 1, -1 &
            op_40f7 add(3029, 32768), 300
            op_3101 add(3029, 32768), 55, 80, 2
            op_310e add(3029, 32768), 1, 0
            op_310e add(3029, 32768), 0, -1
            op_310d add(3029, 32768), 90, 30, 0
        }
        at_frame 0 {
            set &F4, op_401b(1)
            op_4116 F4, 10
            op_310e F4, 1, -1 &
            op_3101 F4, 50, 98, 2
            op_310e F4, 1, 0
            op_310e F4, 0, -1
            op_310d F4, 270, 30, 0
        }
        at_frame 0 {
            op_40fd 0
        }
    }
    fade_out 1
    op_40e7 0
    set &G22, add(3029, 32768)
    op_3006 1
    call_external 3, 905202, 0x1001
    set &G22, op_401b(1)
    call_external 3, 905103, 0x1001
    call_external 3, 905101, 0x1001
    op_40e4 2
    op_404e 2, add(op_4006(2), 1)
    op_40c8 add(3029, 32768)
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40fa 50, 100, 0, 2
    op_3006 0
    op_40e7 0
    fade_in 1
    open_unit_message 1, 15, 5, 2
    show_message @"こんな{簡単|かんたん}に１{点|てん}{取|と}られるなんて…。\n{監督|かんとく}の{言|い}うとおりだわ\n{世界|せかい}のレベルは…　すごい…。", "", "", "", "", "", ""
    open_unit_message 1, 3005, 0, 1
    show_message @"…{出番|でばん}が{早|はや}まりそうだな。", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"{今|いま}のはチーム{練習|れんしゅう}をしていれば\n{防|ふせ}げたのかもしれない…。\n{監督|かんとく}が{練習|れんしゅう}{禁止|きんし}にしなければ…。", "", "", "", "", "", ""
    open_unit_message 1, 14, 1, 1
    show_message @"で　でも　まだまだ{試合|しあい}は\n{始|はじ}まったばかりです！\nさあ　こちらのキックオフですよ！", "", ""
    close_message
    fade_in 0
    op_40c3 1, 1
    op_40e5 0
    set &F1, 15
    op_4067 0
}
function 52, 0x2028 {
    op_2013
    if op_406c() {
        open_unit_message 2, add(3029, 32768), 0, 2
        show_message @"{負|ま}けたよ。\nどうやら　ジャパンの{波|なみ}を\n{甘|あま}く{見|み}ていたようだ。", "", "", "", ""
        open_unit_message 1, 2404, 2, 2
        show_message @"おう！　わかりゃいーんだ。\n{今度|こんど}はいっしょに\nサーフィンやろうぜ！", ""
        open_unit_message 2, add(3029, 32768), 0, 2
        show_message @"オーケー！　アジア{地区|ちく}{予選|よせん}\nオレたちのぶんまで{勝|か}ち{抜|ぬ}いてくれよ。\nイナズマジャパン！", "", "", "", ""
        close_message
    }
    else 1 {
        op_201d
    }
}
function 53, 0x1022 {
}
function 54, 0x1003 {
    op_2008 1, "mpd_m01", 0
    wait -1, 16384
    call_2009 1, 0
    set_bgm 0, "E308"
    play_bgm 0, 0 &
    op_3006 1
    call_external 3, 142600, 0x1001
    op_3006 0
    stop_bgm 0, 0, 500
    op_405c 254, 1
    op_405c 235, 1
    set &F5, or(F5, 4464)
    set &F1, 0
    op_4067 0
}
function 55, 0x1026
guard eq(F1, 0) {
    op_40e7 1
    open_unit_message 1, 30, 2, 2
    show_message @"いいぞ　パスをまわせ！"
    open_unit_message 2, add(3029, 32768), 0, 2
    show_message @"…{見|み}せてやろう　オレたちの\n{鉄壁|てっぺき}のフォーメーション！\n「ボックスロック・ディフェンス」を！", "", ""
    close_message
    op_2027
}
function 56, 0x1026
guard eq(F1, 15) {
    op_40e7 1
    open_unit_message 2, add(3029, 32768), 0, 2
    show_message @"ハッ　{甘|あま}いな！\nみんな！\nボックスロック・ディフェンスだ！", ""
    open_unit_message 2, 0, 0, 2
    open_unit_message 1, 1, 8, 2
    show_message @"くっ　またか…！\nあれには　ドリブルもパスも\n{通|つう}じないのに　どうすれば…！？", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"まだ　{気|き}づかないのか？\n「{箱|はこ}のカギ」は\nおまえたちの{中|なか}にある。", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"{箱|はこ}のカギ…？", ""
    close_message
    load_se_bank 1, "2D_404"
    timeline 0 {
        at_frame 0 {
        }
        at_frame 0 {
            play_se 1, 4
        }
        at_frame 0 {
            fade_out 1
        }
        at_frame 30 {
            op_2008 1, "edn_bg00", 0
        }
    }
    open_unit_message 1, 2404, 0, 1, 479
    show_message @"そう！　まるで{箱|はこ}の{中|なか}に\n{入|い}れられちまったみたいな{感|かん}じだ！", "", "", "", ""
    close_message
    timeline 0 {
        at_frame 0 {
        }
        at_frame 0 {
            play_se 1, 2
        }
        at_frame 0 {
            fade_out 1
        }
        at_frame 150 {
            call_2009 1, 0
        }
    }
    load_se_bank 1, "2D_000"
    op_406b -1, 0
    op_406b -2, 0
    fade_in 1
    open_unit_message 1, 30, 0, 1
    show_message @"{箱|はこ}…　４{枚|まい}の{壁|かべ}…。\nそうか！", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"みんな！\nボックスロック・ディフェンスを\n{自分|じぶん}の{部屋|へや}だとイメージするんだ！", "", ""
    open_unit_message 1, 30, 2, 1
    show_message @"ボックスロックは４{枚|まい}の{壁|かべ}！\n{部屋|へや}の{中|なか}での{特訓|とっくん}を{思|おも}い{出|だ}せ！\nつまり…　こういうことだ！", "", "", "", "", "", "", ""
    close_message
    fade_out 1
    op_4060 op_400f(1, 1)
    op_309e 1, 19 &
    call_external 3, op_40ef(19), 0x1001
    op_309f
    op_40e7 1
    op_40fc 1
    open_unit_message 1, 1, 2, 2
    show_message @"やったあ！\nボックスロック・ディフェンスを\n{打|う}ちくずしたぞ！", ""
    open_unit_message 1, 30, 0, 1
    show_message @"…まさか　{監督|かんとく}が\n{練習|れんしゅう}を{禁止|きんし}にしたのはこのために？", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"{部屋|へや}を{敵|てき}のディフェンスに{見立|みた}て\n{攻略法|こうりゃくほう}を{見|み}つけさせる\nためだったのか…。", "", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"…。"
    close_message
    op_404b 899
    wait 30
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{必殺|ひっさつ}タクティクス\n「ダンシングボールエスケープ」を\n{覚|おぼ}えた！", "", ""
    close_message
    load_se_bank 1, "2D_000"
    op_40e7 0
}
function 57, 0x1005
guard 1 {
    open_unit_message 1, 1811, 0, 2
    show_message @"{虎丸|とらまる}　{後半|こうはん}{頭|あたま}から{行|い}くぞ。", "", "", "", ""
    open_unit_message 1, 3001, 1, 1
    show_message @"は　はい！\nみなさんに{迷惑|めいわく}がかからない\nプレーを{心|こころ}がけます！", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"それから　{綱海|つなみ}！\nおまえはオレの{指示|しじ}を{聞|き}かず\n{外|そと}へ{出|で}て{特訓|とっくん}をしていたようだな。", "", "", "", "", "", ""
    open_unit_message 1, 2404, 2, 1
    show_message @"え！　あ…　バレてた？"
    open_unit_message 1, 1811, 0, 1
    show_message @"おまえには{責任|せきにん}を{取|と}ってもらう。\n{綱海|つなみ}　{点|てん}を{取|と}れ。\n{新|あら}たな{必殺技|ひっさつわざ}でな。", "", "", "", "", "", "", ""
    open_unit_message 1, 1, 2, 1
    show_message @"{新|あたら}しい{必殺技|ひっさつわざ}！？\nそんなのがあるのか！", "", ""
    open_unit_message 1, 2404, 0, 1
    show_message @"{知|し}ってんのか？\nけど　まだ{全然|ぜんぜん}できてなくてよ。", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"ヤツらを{倒|たお}すにはどんな{技|わざ}がいるか\n{頭|あたま}にビジョンを{描|えが}け。\nおまえには　わかるはずだ。", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"ヒントは　あのフィールドにある。"
    open_unit_message 1, 1811, 0, 1
    show_message @"{誰|だれ}にだって{自分|じぶん}だけのステージがある。\n{行|い}け！　{海|うみ}はおまえのものだと\n{証明|しょうめい}しろ！", "", "", "", "", ""
    open_unit_message 1, 2404, 0, 1
    show_message @"……ヒント？\nなんだ　それ…。"
    open_unit_message 1, 1, 8, 1
    show_message @"だ　{大丈夫|だいじょうぶ}なのかなあ。", ""
    close_message
    fade_out 0
    op_40d7 3001, 0
    if or(and(ne(party_status(2404), 1), ne(party_status(2404), 0)), and(ne(party_status(3001), 1), ne(party_status(3001), 0))) {
        op_3070 "■ポジション強制コマンド 2009/7/14版"
        while 1 {
            fade_out 1
            wait 90
            op_2008 1, "edn_bg00", 0
            set_text_speed 4
            open_message_window 5, 1, 0, 0, 0, 0
            show_message @"{綱海|つなみ}と{虎丸|とらまる}を\nフィールドプレイヤーにしてください。", "", ""
            close_message
            fade_out 0
            call_2009 1, 0
            op_307e 25
            if and(eq(party_status(2404), 1), eq(party_status(3001), 1)) {
                break 4
            }
        }
    }
    op_40cd 3001, 1
    set &F1, 20
    op_4067 0
}
function 58, 0x1026
guard eq(F1, 20) {
    open_unit_message 2, add(3027, 32768), 0, 2
    show_message @"そう{簡単|かんたん}に\nボールをわたしてたまるか！", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 3001, 0, 2
    show_message @"…！　もらった！"
    close_message
    fade_out 1
    op_3006 1
    call_external 3, 900201, 0x1001
    op_3006 0
    op_40e7 1
    op_40ad 3001, 55, 50
    op_4060 3001
    op_4116 3001, 10
    op_40fc 1
    set &F3, op_400e(3001, 0, 1)
    op_40ad F3, 80, 65
    op_40f6 0
    op_310e -1, 0, -1
    op_310e -2, 0, -1
    fade_in 0
    timeline 0 {
        at_frame 0 {
        }
        at_frame 0 {
            open_unit_message 1, 2310, 2, 2, 233
            show_message @"すごい！　あの{虎丸|とらまる}とかいうヤツ\nあっという{間|ま}にボールを\nうばいとったぞ！", "", ""
            open_unit_message 1, 2450, 2, 1, 261
            show_message @"ドリブルも　めっちゃ{速|はや}いで！\n{行|い}けーっ！　そのままシュートや！", "", ""
            close_message
        }
        at_frame 0 {
            op_310e 3001, 1, -1 &
            op_3101 3001, 55, 18, 2
            op_310e 3001, 1, 0
            op_40f7 3001, 100
            op_310e 3001, 0, 1
        }
        at_frame 0 {
            op_310e F3, 1, -1 &
            op_3101 F3, 70, 18, 2
            op_310e F3, 1, 0
            op_310e F3, 0, 1
            op_310d F3, -90, 30, 1
        }
        at_frame 0 {
            op_40fd 0
        }
        at_frame 0 {
            op_40f7 3001, 100
            op_40f7 F3, 90
            wait 30
            op_40f7 3001, 150
            op_40f7 F3, 130
            wait 30
            op_40f7 3001, 200
            op_40f7 F3, 150
            wait 30
            op_40f7 3001, 250
            op_40f7 F3, 200
            wait 30
        }
    }
    timeline 0 {
        at_frame 0 {
        }
        at_frame 0 {
            op_310d 3001, 360, 30
            open_unit_message 1, 3001, 0, 2
            show_message @"あと　お{願|ねが}いします！", ""
            open_unit_message 1, F3, 0, 1
            show_message @"…！"
            close_message
            op_3102 3001, F3, 1
        }
        at_frame 0 {
            op_40fd 0
        }
    }
    op_3006 1
    set &G22, F3
    call_external 3, 905102, 0x1001
    set &G22, op_406a(2, 1)
    call_external 3, 905302, 0x1001
    op_4060 op_406a(2, 1)
    op_3006 0
    fade_in 0
    open_unit_message 1, 2450, 0, 2, 261
    show_message @"あーっ　おしい！\nあのアホ　なんで{自分|じぶん}で\nシュートせんねん！", ""
    close_message
    open_unit_message 1, 2404, 0, 2
    show_message @"…！\n{今|いま}のキーパー{技|わざ}…。\n{水|みず}の…　{壁|かべ}…。", "", "", "", ""
    open_unit_message 1, 2404, 2, 1
    show_message @"……{見|み}えた！\nあの{波|なみ}を　{乗|の}りこなす{方法|ほうほう}が！", "", "", "", ""
    open_unit_message 1, 2404, 2, 1
    show_message @"おい　ボールをオレにまわせ！\n{見|み}えたんだ！\n{今|いま}なら　あの{波|なみ}を{乗|の}りこなせるぜ！", "", "", "", ""
    close_message
    op_4059 2404, 235
    wait 30
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{綱海|つなみ}はノリノリ♪\nＴＰが{全|ぜん}{回復|かいふく}した！\n{綱海|つなみ}にシュートを{打|う}たせよう！", "", "", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
    adjust_tp_percent 2404, 100, 1
    op_40e7 0
    set &F1, 30
}
function 59, 0x101B
guard eq(F1, 30), eq(op_4009(), 2404), eq(op_40eb(), 0) {
    open_unit_message 1, 2404, 2, 2
    show_message @"{行|い}くぜ！\nこれがオレの{必殺技|ひっさつわざ}！\n「ザ・タイフーン」だああああ！！", "", ""
    close_message
    load_se_bank 1, "2D_402"
    play_se 1, 852
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{綱海|つなみ}のＴＰが{全|ぜん}{回復|かいふく}した！", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
    adjust_tp_percent 2404, 100, 1
    set &F1, 40
    op_406f 1, 2404, 235
    set &F5, or(F5, 15)
}
function 60, 0x100B
guard eq(F1, 40), eq(op_400b(), 235) {
    open_unit_message 1, 1, 2, 2
    show_message @"やったな　{綱海|つなみ}！！", ""
    open_unit_message 1, 2404, 2, 1
    show_message @"よっしゃーーっ！！\nどうだ　オレに{乗|の}れねぇ{波|なみ}はねえ！！", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"…まさか{久遠|くどう}{監督|かんとく}は\nこうなることを\n{見抜|みぬ}いていたというのか！？", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"…。"
    close_message
    set &F1, 50
    set &F5, and(F5, 65520)
}
function 61, 0x100C
guard eq(F1, 40), eq(op_400b(), 235) {
    if ne(op_400d(), 0) {
        op_2021
    }
    else 1 {
        op_2020
    }
    set &F1, 30
    set &F5, and(F5, 65520)
}
function 62, 0x1010
guard eq(3001, op_4009()), ne(op_400b(), 501), eq(op_40eb(), 0) {
    set &F3, op_400e(3001, 0, 1)
    open_unit_message 1, 3001, 0, 2
    show_message @"あと　お{願|ねが}いします！", ""
    open_unit_message 1, F3, 0, 1
    show_message @"…！"
    close_message
    fade_out 1
    op_3006 1
    op_4060 F3
    op_3006 0
    fade_in 1
}
function 63, 0x1006
guard 1 {
    if ne(op_4006(1), op_4006(2)) {
        op_2028
    }
    else 1 {
        op_2023
    }
}
function 64, 0x1008
guard 1 {
    if ne(op_4006(1), op_4006(2)) {
        op_2028
    }
    else 1 {
        op_2025
    }
}
function 65, 0x1029
guard 1 {
    op_2028
}
function 66, 0x1004 {
    op_405c 254, 0
    op_405c 235, 0
    op_40cd 3001, 0
    op_2012 16384
    op_2014
}
function 67, 0x201C {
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
            stop_stream 0, 0, 500
        }
    }
    fade_out 1
    op_2008 1, "edn_bg00", 0
    set_text_speed 1
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"こうして　オレたちの\n{世界|せかい}への{挑戦|ちょうせん}が\n{終|お}わってしまった。", "", "", ""
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{本当|ほんとう}に　ここで{終|お}わってしまって\nいいんだろうか…。", "", ""
    close_message
    wait 30
    open_unit_message 1, 1, 9, 2
    show_message @"ダメだ　ダメだ！\nこんなところで\nあきらめちゃいけないっ！！"
    open_unit_message 1, 2404, 2, 2
    show_message @"{円堂|えんどう}！\nここで　とっておきの{情報|じょうほう}だぜ！！", "", ""
    open_unit_message 1, 2404, 2, 1
    show_message @"{後半|こうはん}からは　オレに{任|まか}せとけ！\n{新|あたら}しい{必殺技|ひっさつわざ}をバンバン{打|う}つんだ！\n{今|いま}なら　あの{波|なみ}を{乗|の}りこなせるぜ！", "", "", "", "", "", "", "", ""
    open_unit_message 1, 10, 2, 2
    show_message @"オレの{新|しん}{必殺技|ひっさつわざ}\n「ばくねつスクリュー」も{忘|わす}れるなよ。\n{勝利|しょうり}のカギは　この２つの{技|わざ}だ！", "", "", "", "", ""
    open_unit_message 1, 1, 2, 2
    show_message @"そっか！　よーっし！\n{次|つぎ}こそは　ゼッタイに{勝|か}つぞー！", "", ""
    close_message
    close_message
    fade_out 1
    call_2009 1, 0
    load_se_bank 1, "2D_406"
    play_se 1, 1 &
    op_2007 1, "go_01", 180
    op_307c
    queue_game_mode 1
}
