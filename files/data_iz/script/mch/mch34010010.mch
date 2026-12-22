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
    set &F1, 0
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
    set &F2, add(37000000, G21)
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
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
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
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    op_201b
    if and(eq(and(F1, 4096), 4096), not(op_406c())) {
        op_201c
    }
}
function 31, 0x201E {
    op_3070 "■ゴールした"
    set &G12, 1
    set &F2, add(37000000, op_4008())
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    set &G12, 2
    if eq(op_4025(), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    op_201b
}
function 32, 0x201F {
    op_3070 "■オウンゴール"
    set &G12, 3
    set &F2, add(37000000, op_4008())
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    set &G12, 4
    if eq(op_4025(), 1) {
        set &F2, add(37000000, op_406a(1, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(2, 1))
    }
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    op_201b
}
function 33, 0x2020 {
    op_3070 "■シュートキーパーにとられる"
    set &G12, 5
    set &F2, add(37000000, op_4009())
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    set &G12, 6
    if eq(op_4003(op_4009()), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    op_201b
}
function 34, 0x2021 {
    op_3070 "■シュート枠外へ"
    set &G12, 7
    set &F2, add(37000000, op_4009())
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    set &G12, 8
    if eq(op_4003(op_4009()), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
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
        set &F2, op_2019(F2)
        call_external 1, F2, 0x2000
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
        set &F2, op_2019(F2)
        call_external 1, F2, 0x2000
    }
    else 1 {
        if not(and(F1, 16)) {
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
            set &F2, op_2019(F2)
            call_external 1, F2, 0x2000
            set &G12, 24
            op_201a 2
            set &F2, op_2019(F2)
            call_external 1, F2, 0x2000
        }
        else 2 {
            set &G12, 17
            op_201a 1
            set &F2, op_2019(F2)
            call_external 1, F2, 0x2000
            set &G12, 18
            op_201a 2
            set &F2, op_2019(F2)
            call_external 1, F2, 0x2000
        }
    }
    else 1 {
        if not(and(F1, 16)) {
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
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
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
    set &F2, op_2019(F2)
    call_external 1, F2, 0x2000
    op_201b
}
function 38, 0x2025 {
    op_3070 "■延長後半終了"
    if and(eq(op_4006(2), op_4006(1)), or(eq(match_end_rule(), 3), eq(match_end_rule(), 4), eq(match_end_rule(), 8))) {
        set &G12, 23
        op_201a 1
        set &F2, op_2019(F2)
        call_external 1, F2, 0x2000
        set &G12, 24
        op_201a 2
        set &F2, op_2019(F2)
        call_external 1, F2, 0x2000
    }
    else 1 {
        if not(and(F1, 16)) {
            op_2013
            op_201d
        }
    }
    op_201b
}
function 39, 0x2026 {
    op_3070 "■延長ＰＫ終了"
    if not(and(F1, 16)) {
        op_2013
        op_201d
    }
    op_201b
}
function 40, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F1, 1)) {
    op_201e
}
function 41, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F1, 2)) {
    op_201f
}
function 42, 0x100C
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_2020
}
function 43, 0x100D
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_2020
}
function 44, 0x100C
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2021
}
function 45, 0x100D
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2021
}
function 46, 0x1005
guard not(and(F1, 32)) {
    op_2022
}
function 47, 0x1006
guard not(and(F1, 64)) {
    op_2023
}
function 48, 0x1007
guard not(and(F1, 128)) {
    op_2024
}
function 49, 0x1008
guard not(and(F1, 256)) {
    op_2025
}
function 50, 0x1029
guard not(and(F1, 256)) {
    op_2026
}
function 51, 0x1003 {
    op_2008 1, "mpd_m01", 0
    wait -1, 16384
    call_2009 1, 0
    set_bgm 0, "E308"
    play_bgm 0, 0 &
    op_3006 1
    call_external 3, 142700, 0x1001
    op_3006 0
    stop_bgm 0, 0, 500
    set &F1, or(F1, 4128)
    op_4086 2, 6, 1
}
function 52, 0x1026
guard eq(F3, 0) {
    op_40e7 1
    open_unit_message 2, add(1819, 32768), 0, 2
    show_message @"{行|い}け！　{完全|かんぜん}{無欠|むけつ}の{騎士|きし}たちよ！", "", "", "", ""
    open_unit_message 2, add(3090, 32768), 0, 1
    show_message @"イエス　サー！"
    close_message
    fade_out 1
    op_4060 op_400f(1, 1)
    op_406b -1, 0
    op_406b -2, 0
    op_309e 2, 4
    call_external 3, op_40ef(4), 0x1001
    op_309f
    load_se_bank 1, "2D_000"
    op_40e7 1
    op_40fc 1
    fade_in 1
    timeline 0 {
        at_frame 0 {
            open_unit_message 1, 14, 1, 2
            show_message @"ナイツオブクィーンが\nフォーメーションを{変|か}えた！？\nボールをうばわれちゃいました！", ""
            close_message
            op_40fd 0
            op_3102 op_400f(0, 2), add(3090, 32768), 1
            open_unit_message 2, add(3090, 32768), 0, 1
            show_message @"ボールをもった{相手|あいて}に\n{次々|つぎつぎ}と{襲|おそ}いかかり\nそのボールをうばう…。", "", "", ""
            open_unit_message 2, 0, 0, 1 &
            open_unit_message 2, add(3090, 32768), 0, 1
            show_message @"これぞ　われらが{必殺|ひっさつ}タクティクス\n「アブソリュートナイツ」！", ""
            open_unit_message 2, 0, 0, 2 &
            open_unit_message 1, 15, 5, 2
            show_message @"ああっ！　そのまま\nエドガーがシュート{体勢|たいせい}に！！", ""
            close_message
        }
        at_frame 0 {
            set &F7, op_401b(1)
            op_4116 F7, 10
            op_310e F7, 1, -1 &
            op_3101 F7, 50, 98, 2
            op_310e F7, 1, 0
            op_310e F7, 0, -1
            op_310d F7, 270, 30, 0
        }
        at_frame 0 {
            op_40fd 0
        }
    }
    fade_out 1
    op_40e7 0
    set &G22, add(3090, 32768)
    op_3006 1
    call_external 3, 905203, 0x1001
    set &G22, 1
    call_external 3, 905304, 0x1001
    op_4060 1
    op_40e7 0
    op_3006 0
    fade_in 1
    open_unit_message 1, 14, 5, 2
    show_message @"な　なんとか{防|ふせ}ぎましたね…。", ""
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3090, 32768), 2, 2
    show_message @"ふん　これが{日本|にっぽん}のサッカーか。\nなかなか　がんばっているじゃないか。", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 1, 10, 2
    show_message @"くそっ！　まだまだ　これからだ！\n{行|い}くぞ！", ""
}
function 53, 0x1005
guard 1 {
    open_unit_message 1, 1811, 0, 2
    show_message @"いいか　{後半|こうはん}の{失点|しってん}はゆるされない。", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"{後半|こうはん}はボールをキープして\nつねに{動|うご}かしつづけろ。\nわかったな。", "", ""
    open_unit_message 1, 2, 0, 1
    show_message @"えっ　そんなこと\n{本当|ほんとう}にできるんですか？", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"できるのか　では{無|な}い。\nやるんだ。", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"{鬼|き}{道|どう}　そして{不動|ふどう}。\nおまえたちがボールを\nコントロールするように。", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"…！　{不動|ふどう}と…。", ""
    open_unit_message 1, 3005, 0, 1
    show_message @"ふっ…。"
    open_unit_message 1, 1811, 0, 1
    show_message @"{後半|こうはん}は　おまえたちが{司令塔|しれいとう}だ。\n{同時|どうじ}にピッチにいる{意味|いみ}を\n{考|かんが}えてプレーしろ。", "", "", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"…わかりました。\n{円堂|えんどう}　ゴールは{任|まか}せたぞ。", "", ""
    open_unit_message 1, 1, 2, 1
    show_message @"{鬼|き}{道|どう}…　ああ！", "", ""
    open_unit_message 1, 12, 0, 1
    show_message @"それにしても　エドガーの\nシュートは{強烈|きょうれつ}ですね。\nどうやったら{止|と}められるのか。", "", ""
    open_unit_message 1, 1810, 0, 1
    show_message @"…シュートが{外|はず}れてくれれば\n{止|と}めなくてもいいのに。", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"…え？"
    open_unit_message 1, 1810, 5, 1
    show_message @"ご　ごめんなさい。\nへんなことを{言|い}ってしまって。", ""
    open_unit_message 1, 1810, 0, 1
    show_message @"どんなシュートも\nゴールに{入|はい}らなければ\n{点|てん}にならないと{思|おも}って…。", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"さあ　{後半|こうはん}が{始|はじ}まるぞ！\nみんな　{気合|きあい}を{入|い}れていけ！", "", "", "", ""
    open_unit_message 1, 1, 2, 1
    show_message @"あ　ああ！"
    close_message
    fade_out 0
    set &F3, 20
    op_412c 1
    if or(and(ne(party_status(30), 1), ne(party_status(30), 0)), and(ne(party_status(3005), 1), ne(party_status(3005), 0))) {
        op_3070 "■ポジション強制コマンド 2009/7/14版"
        while 1 {
            fade_out 1
            wait 90
            op_2008 1, "edn_bg00", 0
            set_text_speed 4
            open_unit_message 1, 1811, 0, 2
            show_message @"{鬼道|きどう}　そして{不動|ふどう}。\n{後半|こうはん}は　おまえたちが{司令塔|しれいとう}だ。\n{早|はや}く　スタメンに{入|はい}れ。", "", "", "", "", "", ""
            close_message
            fade_out 1
            call_2009 1, 0
            op_307e 25
            if and(eq(party_status(30), 1), eq(party_status(3005), 1)) {
                break 4
            }
        }
    }
    op_40cd 30, 1
    op_40cd 3005, 1
    op_4067 0
}
function 54, 0x1026
guard eq(F3, 20) {
    fade_in 1
    op_412c 0
    open_unit_message 2, add(3090, 32768), 0, 2
    show_message @"わたしたちの{必殺|ひっさつ}タクティクスは\nアブソリュートナイツ\nだけでは{無|な}い！", "", ""
    open_unit_message 2, add(3090, 32768), 0, 1
    show_message @"{攻撃|こうげき}は{最大|さいだい}の{防御|ぼうぎょ}！\n{騎士|きし}たちよ　その{力|ちから}を{解|と}き{放|はな}て！", "", "", "", "", "", "", ""
    close_message
    fade_out 1
    op_4086 2, 6, -1
    op_4060 op_400f(1, 2)
    op_406b -1, 0
    op_406b -2, 0
    op_309e 2, 6
    call_external 3, op_40ef(6), 0x1001
    op_309f
    load_se_bank 1, "2D_000"
    op_40e7 1
    op_40fc 1
    op_4060 add(3090, 32768)
    op_310d -2, 90, 2
    fade_in 1
    open_unit_message 1, 15, 1, 2
    show_message @"またフォーメーションが{変化|へんか}した！？\nまるで　{騎士|きし}の{槍|やり}のような\nフォーメーションだわ。", "", "", ""
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3090, 32768), 0, 2
    show_message @"これぞ　{攻撃型|こうげきがた}{必殺|ひっさつ}タクティクス\n「{無敵|むてき}の{槍|やり}」！", "", "", "", ""
    open_unit_message 2, add(3090, 32768), 0, 1
    show_message @"そしてこれが…\n「パラディンストライク」だ！！"
    close_message
    fade_out 1
    op_40e7 0
    set &G22, add(3090, 32768)
    op_3006 1
    call_external 3, 905205, 0x1001
    op_40e7 1
    op_40ad op_406a(1, 1), 50, 98
    op_310d op_406a(1, 1), 270, 30, 0
    op_3006 0
    op_40fd 1, op_4103(1), op_4104(1)
    fade_in 1
    open_unit_message 1, 14, 1, 2
    show_message @"パラディンストライク！？\nまだ　あんなシュートを\nもっていたなんて！"
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3090, 32768), 0, 2
    show_message @"キミにわたしのシュートは\n{止|と}められない。\n{勝利|しょうり}はわたしたちのものだ！！", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 1, 9, 2
    show_message @"ぐっ！　エドガーのシュートを\n{止|と}めなければ…　{負|ま}ける。", "", ""
    open_unit_message 2, 0, 0, 1 &
    close_message
    fade_in 1
    load_se_bank 1, "2D_404"
    play_se 1, 4 &
    stop_bgm 0, 0, 500 &
    fade_out 1
    op_2008 1, "edn_bg00", 0
    open_unit_message 1, 1812, 1, 2
    open_message_with_speakers "？？？？", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{止|と}められないのなら…\n{止|と}めなければいいのかもしれんな。", "", ""
    open_unit_message 1, 1810, 0, 2
    show_message @"どんなシュートも\nゴールに{入|はい}らなければ\n{点|てん}にならないと{思|おも}って…。", "", "", ""
    close_message
    fade_out 1
    call_2009 1, 0
    play_se 1, 2 &
    resume_bgm 0, 0, 500 &
    fade_in 1
    open_unit_message 1, 1, 2, 2
    show_message @"…もしかして！\nつかめた　つかめたぞ。"
    open_unit_message 1, 1, 2, 1
    show_message @"シュートを{止|と}める{必要|ひつよう}は{無|な}い！\nただ　ゴールに{入|はい}れないように\nすればいいんだ！", "", "", "", ""
    close_message
    fade_out 1
    op_40e7 0
    op_3006 1
    set &G22, 1
    call_external 3, 905305, 0x1001
    op_40e7 1
    op_4060 1
    op_40fd 1, op_4103(1), op_4104(1)
    op_40ad op_406a(2, 1), 50, 55
    op_4114 op_406a(2, 1), 150.0, 0
    op_4114 op_406a(2, 1), 150.0, -1
    op_40ad op_406a(2, 1), 50, 2
    op_40ad 30, 46, 55
    op_40ad 3005, 54, 55
    op_3006 0
    load_se_bank 1, "2D_000"
    fade_in 1
    open_unit_message 2, add(3090, 32768), 0, 2
    show_message @"{外|はず}れた！？\nいや　{外|はず}させたのか…！？\nそんなことが…。", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 12, 0, 2
    show_message @"あんな{方法|ほうほう}を{思|おも}いつくなんて…。\n{今|いま}までのシュートを{止|と}める{技|わざ}とは\nまったく{次元|じげん}の{違|ちが}う{発想|はっそう}です…。", "", "", "", "", "", "", "", ""
    open_unit_message 1, 12, 0, 1
    show_message @"そう　まさしく\n「イジゲン・ザ・ハンド」！"
    close_message
    wait 15
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{円堂|えんどう}が{必殺技|ひっさつわざ}\n「イジゲン・ザ・ハンド」を\n{使|つか}えるようになった！", "", "", ""
    close_message
    wait 25
    open_unit_message 1, 30, 2, 2
    show_message @"やったか…　{円堂|えんどう}。", ""
    open_unit_message 1, 3005, 1, 1
    show_message @"ま　あの{技|わざ}も\nそう{何回|なんかい}も{打|う}てるってわけじゃ\n{無|な}さそうだな。", "", "", "", ""
    open_unit_message 1, 3005, 1, 1
    show_message @"エドガーにシュートを\n{打|う}たせないようにすんには\nどうしたらいいか　わかってるな？", ""
    open_unit_message 1, 30, 0, 1
    show_message @"…ああ。"
    open_unit_message 1, 3005, 0, 1
    show_message @"それじゃあやるか。\nオレの{足|あし}を{引|ひ}っぱるなよ\n{鬼道|きどう}クン。", "", "", ""
    open_unit_message 1, 30, 2, 1
    show_message @"おまえこそな！"
    close_message
    op_4059 1, 410
    op_40fc 1
    op_40fd 0
    op_3102 1, 30, 1
    fade_out 1
    op_4060 30
    op_406b -1, 0
    op_406b -2, 0
    op_309e 1, 3
    call_external 3, op_40ef(3), 0x1001
    op_309f
    op_40e7 1
    op_40fc 1
    op_40fd 1, op_4103(30), op_4104(30)
    fade_in 1
    open_unit_message 1, 1811, 0, 2
    show_message @"これが{新|あら}たな{必殺|ひっさつ}タクティクス…。\nときには{縦|たて}　ときには{横|よこ}と\n{自由|じゆう}{自在|じざい}に{動|うご}く２つの{台風|たいふう}…。", "", "", "", "", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"その{名|な}も「デュアルタイフーン」！", ""
    open_unit_message 1, 15, 2, 1
    show_message @"{鬼|き}{道|どう}くんと{不動|ふどう}くん。\n{２人|ふたり}の{天才|てんさい}{司令塔|しれいとう}がいるから\nできる{必殺|ひっさつ}タクティクスね！", "", "", "", "", "", "", ""
    open_unit_message 1, 1, 2, 1
    show_message @"よぉおおっし！\nみんな　{絶対|ぜったい}に{勝|か}つぞーっ！！", "", ""
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3090, 32768), 0, 2
    show_message @"イナズマジャパン…\n{彼|かれ}らへの{認識|にんしき}を　{改|あらた}めなければ\nならないな…。", "", "", ""
    open_unit_message 2, add(3090, 32768), 0, 1
    show_message @"だが　わたしたちは{負|ま}けない！\n{世界一|せかいいち}となり　わたしたちに{夢|ゆめ}を\nたくしている{人々|ひとびと}の{想|おも}いに{応|こた}えるんだ！", "", "", "", "", "", ""
    close_message
    op_404b 883
    op_40e7 0
    load_se_bank 1, "2D_000"
    op_40fd 0
}
function 55, 0x1004 {
    op_40cd 30, 0
    op_40cd 3005, 0
    op_2014
}
function 56, 0x201C {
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
    open_unit_message 1, 30, 2, 2
    show_message @"{円堂|えんどう}！\nここで　とっておきの{情報|じょうほう}だ。", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"{後半|こうはん}になったとき\nオレと{不動|ふどう}が　オーバーラップする。", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"そのときは　あせらずに\nシュートを　しっかり{決|き}めるんだ。", ""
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
