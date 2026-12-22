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
function 20, 0x2012 {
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
function 21, 0x2013 {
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
function 22, 0x2014 {
    op_3070 "■MatchFieldSelect"
    override_match_settings map_field_id(current_map_name()), 0, 0
}
function 23, 0x2015 {
    play_previous_bgm 0
    op_307b
    fade_in 1
}
function 24, 0x2016 {
    stop_stream 0, 0, 500
    op_2013
}
function 25, 0x2017 {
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
function 26, 0x2018, 14 {
    if le(37032768, L14) {
        set &L14, sub(L14, 32768)
    }
    if event_exists(L14) {
        op_3070 "■MatchTalkFile=%d", L14
    }
    else 1 {
        if eq(unit_gender(sub(L14, 37000000)), 1) {
            set &L15, rand(9995, 9996)
        }
        else 2
        if eq(unit_gender(sub(L14, 37000000)), 2) {
            set &L15, rand(9997, 9998)
        }
        else 2 {
            set &L15, 9999
        }
        set &L14, add(L15, 37000000)
        op_3070 "■■MatchTalkFile=%d", L14
    }
    return L14
}
function 27, 0x2019, 16 {
    set &G21, op_406a(L16, rand(1, 11))
    if eq(G21, 0) {
        op_3070 "■フィールドに空きがあった"
        set &G21, op_406a(L16, 1)
    }
    set &F2, add(37000000, G21)
}
function 28, 0x201A {
    set &G12, 0
    set &G21, 0
}
function 29, 0x201C {
    op_3070 "■試合終了" &
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        set &G12, 10
        op_2019 1
    }
    else 1
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        set &G12, 9
        op_2019 1
    }
    else 1 {
        set &G12, 9
        op_2019 2
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        set &G12, 11
        op_2019 2
    }
    else 1
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        set &G12, 12
        op_2019 2
    }
    else 1 {
        set &G12, 12
        op_2019 1
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    op_201a
    if and(eq(and(F1, 4096), 4096), not(op_406c())) {
        op_201b
    }
}
function 30, 0x201D {
    op_3070 "■ゴールした"
    set &G12, 1
    set &F2, add(37000000, op_4008())
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    set &G12, 2
    if eq(op_4025(), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    op_201a
}
function 31, 0x201E {
    op_3070 "■オウンゴール"
    set &G12, 3
    set &F2, add(37000000, op_4008())
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    set &G12, 4
    if eq(op_4025(), 1) {
        set &F2, add(37000000, op_406a(1, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(2, 1))
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    op_201a
}
function 32, 0x201F {
    op_3070 "■シュートキーパーにとられる"
    set &G12, 5
    set &F2, add(37000000, op_4009())
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    set &G12, 6
    if eq(op_4003(op_4009()), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    op_201a
}
function 33, 0x2020 {
    op_3070 "■シュート枠外へ"
    set &G12, 7
    set &F2, add(37000000, op_4009())
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    set &G12, 8
    if eq(op_4003(op_4009()), 1) {
        set &F2, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F2, add(37000000, op_406a(1, 1))
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    op_201a
}
function 34, 0x2021 {
    op_3070 "■前半終了"
    if ne(match_end_rule(), 9) {
        if eq(op_4006(2), op_4006(1)) {
            set &G12, 14
            op_2019 1
        }
        else 2
        if lt(op_4006(2), op_4006(1)) {
            set &G12, 13
            op_2019 1
        }
        else 2 {
            set &G12, 13
            op_2019 2
        }
        set &F2, op_2018(F2)
        call_external 1, F2, 0x2000
        if eq(op_4006(2), op_4006(1)) {
            set &G12, 15
            op_2019 2
        }
        else 2
        if lt(op_4006(2), op_4006(1)) {
            set &G12, 16
            op_2019 2
        }
        else 2 {
            set &G12, 16
            op_2019 1
        }
        set &F2, op_2018(F2)
        call_external 1, F2, 0x2000
    }
    else 1 {
        if not(and(F1, 16)) {
            op_2012
            op_201c
        }
    }
    op_201a
}
function 35, 0x2022 {
    op_3070 "■後半戦終了"
    if and(eq(op_4006(2), op_4006(1)), and(ne(match_end_rule(), 10), and(ne(match_end_rule(), 1), not(and(le(5, match_end_rule()), lt(match_end_rule(), 8)))))) {
        if eq(match_end_rule(), 3) {
            set &G12, 23
            op_2019 1
            set &F2, op_2018(F2)
            call_external 1, F2, 0x2000
            set &G12, 24
            op_2019 2
            set &F2, op_2018(F2)
            call_external 1, F2, 0x2000
        }
        else 2 {
            set &G12, 17
            op_2019 1
            set &F2, op_2018(F2)
            call_external 1, F2, 0x2000
            set &G12, 18
            op_2019 2
            set &F2, op_2018(F2)
            call_external 1, F2, 0x2000
        }
    }
    else 1 {
        if not(and(F1, 16)) {
            op_2012
            op_201c
        }
    }
    op_201a
}
function 36, 0x2023 {
    op_3070 "■延長前半終了"
    if eq(op_4006(2), op_4006(1)) {
        set &G12, 20
        op_2019 1
    }
    else 1
    if lt(op_4006(2), op_4006(1)) {
        set &G12, 19
        op_2019 1
    }
    else 1 {
        set &G12, 19
        op_2019 2
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    if eq(op_4006(2), op_4006(1)) {
        set &G12, 21
        op_2019 2
    }
    else 1
    if lt(op_4006(2), op_4006(1)) {
        set &G12, 22
        op_2019 2
    }
    else 1 {
        set &G12, 22
        op_2019 1
    }
    set &F2, op_2018(F2)
    call_external 1, F2, 0x2000
    op_201a
}
function 37, 0x2024 {
    op_3070 "■延長後半終了"
    if and(eq(op_4006(2), op_4006(1)), or(eq(match_end_rule(), 3), eq(match_end_rule(), 4), eq(match_end_rule(), 8))) {
        set &G12, 23
        op_2019 1
        set &F2, op_2018(F2)
        call_external 1, F2, 0x2000
        set &G12, 24
        op_2019 2
        set &F2, op_2018(F2)
        call_external 1, F2, 0x2000
    }
    else 1 {
        if not(and(F1, 16)) {
            op_2012
            op_201c
        }
    }
    op_201a
}
function 38, 0x2025 {
    op_3070 "■延長ＰＫ終了"
    if not(and(F1, 16)) {
        op_2012
        op_201c
    }
    op_201a
}
function 39, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F1, 1)) {
    op_201d
}
function 40, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F1, 2)) {
    op_201e
}
function 41, 0x100C
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_201f
}
function 42, 0x100D
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_201f
}
function 43, 0x100C
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2020
}
function 44, 0x100D
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2020
}
function 45, 0x1005
guard not(and(F1, 32)) {
    op_2021
}
function 46, 0x1006
guard not(and(F1, 64)) {
    op_2022
}
function 47, 0x1007
guard not(and(F1, 128)) {
    op_2023
}
function 48, 0x1008
guard not(and(F1, 256)) {
    op_2024
}
function 49, 0x1029
guard not(and(F1, 256)) {
    op_2025
}
function 50, 0x1003 {
    op_2008 1, "mpd_m01", 0
    wait -1, 16384
    call_2009 1, 0
    set_bgm 0, "E308"
    play_bgm 0, 0 &
    op_3006 1
    call_external 3, 142900, 0x1001
    op_3006 0
    fade_out 1
    stop_bgm 0, 0, 500
    for &F3, 1, 16, 1 {
        op_405b op_406a(2, F3), 1
    }
    op_405e 1, 2, 1
    op_405c 428, 2
    op_405c 259, 2
    op_40ac 1
    set &F1, or(F1, 4128)
    op_4067 0
}
function 51, 0x1026
guard eq(F4, 0) {
    open_unit_message 2, add(3130, 32768), 0, 2
    show_message @"ヘッ　そんなとろい{動|うご}きが\nオレたちに{通|つう}じるかよ。\nボール　いただきだぜ！", "", ""
    close_message
    fade_out 1
    op_40e7 1
    op_40fc 1
    set &F5, op_400e(op_401c(), 0, 1)
    set &F6, op_401c()
    op_4060 F5
    op_4060 F6
    op_40f7 add(3130, 32768), 500
    op_40f6 0
    fade_in 1
    op_310e add(3130, 32768), 1, -1 &
    op_3101 add(3130, 32768), op_40f8(2), op_40f9(2), 2
    op_310e add(3130, 32768), 0, 0
    play_se 1, 103
    op_4060 add(3130, 32768)
    fade_out 1
    op_406b F6, 60, 1
    op_40e7 0
    set &F4, 10
    fade_in 1
}
function 52, 0x100E
guard eq(F4, 10), eq(op_4013(), 2) {
    op_2000
    op_3006 0
    op_3070 "■EV15"
    fade_in 0
    open_unit_message 1, 2, 0, 2
    show_message @"…！　なんて{速|はや}さなんだ。\nしかもあの{動|うご}き…。\nエモノをねらうオオカミのようだ！", "", ""
    close_message
    set &F4, 20
    op_40e7 0
}
function 53, 0x1010
guard or(eq(F4, 10), eq(F4, 20)), eq(op_4003(op_4009()), 2), ne(op_400c(), 0), or(eq(op_40eb(), 0), eq(op_40eb(), 1)) {
    open_unit_message 1, 2381, 1, 2
    show_message @"…くっ　{速|はや}い！\n{本当|ほんとう}にオレに　このシュートを\n{止|と}められるのか…！？", "", "", ""
    close_message
    fade_out 1
    op_3070 "★Get_MATCH_SHOOT_COMMAND = %d", op_400b()
    op_3070 "★Get_MATCH_SHOOT_GOALKEEPER_COMMAND = %d", op_400c()
    set &F4, 30
    op_2001
    op_2002
    call_external 3, 905101, 0x1001
    op_40e4 2
    op_404e 2, add(op_4006(2), 1)
    op_40c8 op_4009()
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40ad op_406a(1, 1), 50, 98
    op_310d op_406a(1, 1), 270, 2
    op_40fa 50, 100, 0, 2
    op_3006 0
    op_40e7 0
    fade_in 1
    open_unit_message 2, add(3130, 32768), 0, 2
    show_message @"フン　ちょろいな。"
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 2381, 1, 2
    show_message @"と　{止|と}められなかった…。", ""
    open_unit_message 1, 15, 5, 1
    show_message @"…こんな{時|とき}　{円堂|えんどう}くんが\nいてくれたら。", "", ""
    open_unit_message 1, 1810, 5, 1
    show_message @"…み　みなさん…。"
    open_unit_message 1, 1810, 5, 1
    show_message @"みなさん…　どうしたんですか！\nまだ{試合|しあい}は{終|お}わってないんですよ。\nなのに　あきらめるんですか？", "", ""
    open_unit_message 1, 1810, 5, 1
    show_message @"{何|なに}があっても　あきらめない。\nそれがイナズマジャパンの\nサッカーじゃなかったんですか！", ""
    open_unit_message 1, 15, 1, 1
    show_message @"…！　{冬花|ふゆか}さん。\nそうね　そうよね。\n{冬花|ふゆか}さんの{言|い}うとおりだわ。", "", "", ""
    open_unit_message 1, 2, 2, 1
    show_message @"ああ…　やろう！\nイナズマジャパンのサッカーを！"
    open_unit_message 1, 1810, 2, 1
    show_message @"みなさん…！"
    open_unit_message 1, 2381, 1, 1
    show_message @"これ{以上|いじょう}　{点|てん}はやれない。\nでも　どうすればいいんだ…。", "", ""
    open_unit_message 1, 2381, 1, 1
    show_message @"{今|いま}までの{技|わざ}じゃ　{止|と}められないし\n{新|あたら}しい{必殺技|ひっさつわざ}をやって\nもし{失敗|しっぱい}したら…。", "", "", "", "", "", ""
    open_unit_message 1, 3002, 0, 1
    show_message @"こわがってんのか！"
    open_unit_message 1, 2381, 0, 1
    show_message @"えっ？"
    open_unit_message 1, 3002, 0, 1
    show_message @"{失敗|しっぱい}したって{良|い}い！\nおまえの{全部|ぜんぶ}をぶつけるんだ！", "", "", ""
    open_unit_message 1, 2381, 1, 1
    show_message @"{失敗|しっぱい}してもいい…。\nオレの{全部|ぜんぶ}をぶつければ……。", "", ""
    open_unit_message 1, 2, 0, 1
    show_message @"みんな　{試合|しあい}{再開|さいかい}だ！\n{行|い}くぞ！", "", "", ""
    close_message
    fade_out 1
    op_40e7 0
    op_40c3 1, 1
    set &F4, 30
    op_4067 0
}
function 54, 0x1026
guard eq(F4, 30) {
    fade_out 1
    op_40e7 1
    op_40fc 1
    set &F6, op_400f(0, 1)
    set &F5, op_400f(1, 1)
    op_4060 F5
    op_4060 F6
    op_40f7 op_406a(2, 10), 500
    op_4116 op_406a(2, 10), 10
    op_40f6 0
    fade_in 1
    op_310e op_406a(2, 10), 1, -1 &
    op_3101 op_406a(2, 10), op_40f8(2), op_40f9(2), 2
    op_310e op_406a(2, 10), 0, 0
    play_se 1, 103
    op_4060 op_406a(2, 10)
    op_40f7 op_406a(2, 10), 250
    open_unit_message 2, add(3130, 32768), 0, 2
    show_message @"もう１{点|てん}　いただきだ！\nいけぇー！", ""
    close_message
    op_406b F6, 60, 1
    op_40e7 0
    set &F4, 40
}
function 55, 0x1010
guard eq(F4, 40), eq(op_4003(op_4009()), 2), ne(op_400c(), 0), or(eq(op_40eb(), 0), eq(op_40eb(), 1)) {
    op_2001
    op_3006 0
    fade_in 0
    op_3070 "★Get_MATCH_SHOOT_COMMAND = %d", op_400b()
    op_3070 "★Get_MATCH_SHOOT_GOALKEEPER_COMMAND = %d", op_400c()
    open_unit_message 1, 2381, 1, 2
    show_message @"…！　やっぱり{速|はや}い。\n{今度|こんど}こそ{止|と}められるのか…。", "", "", ""
    close_message
    load_se_bank 1, "2D_404"
    play_se 1, 4 &
    stop_bgm 0, 0, 500 &
    fade_out 1
    op_2008 1, "edn_bg00", 0
    open_unit_message 1, 1810, 5, 2
    show_message @"{何|なに}があっても　あきらめない。\nそれがイナズマジャパンの\nサッカーじゃなかったんですか！", ""
    open_unit_message 1, 3002, 0, 2
    show_message @"{失敗|しっぱい}したって{良|い}い！\nおまえの{全部|ぜんぶ}をぶつけるんだ！", "", "", ""
    close_message
    fade_out 1
    call_2009 1, 0
    play_se 1, 2 &
    resume_bgm 0, 0, 500 &
    fade_in 1
    open_unit_message 1, 2381, 1, 2
    show_message @"…！\nこれが…　オレの{全部|ぜんぶ}だーーーーっ！！", ""
    close_message
    fade_out 1
    op_4059 2381, 428
    op_3006 1
    set &G22, 2381
    call_external 3, 905309, 0x1001
    for &F3, 1, 16, 1 {
        op_405b op_406a(2, F3), 0
    }
    op_40ac 0
    op_40ad 10, 50, 55
    op_40ad 3004, 60, 50
    op_40ad 3001, 40, 50
    op_40ad op_406a(1, 1), 50, 98
    op_4116 10, 10
    op_4116 3004, 10
    op_4116 3001, 10
    op_40f7 10, 300
    op_40f7 3004, 300
    op_40f7 3001, 300
    timeline 0 {
        at_frame 0 {
            op_310d 10, 270, 2
        }
        at_frame 0 {
            op_310d 3004, 270, 2
        }
        at_frame 0 {
            op_310d 3001, 270, 2
        }
        at_frame 0 {
            op_310d op_406a(1, 1), 270, 2
        }
    }
    op_4059 10, 259
    op_409a 10, 259, 3004, 3001
    op_4060 2381
    op_40fd 0
    op_3006 0
    fade_in 1
    open_unit_message 1, 2381, 1, 2
    show_message @"と　{止|と}めた…？", ""
    open_unit_message 1, 14, 2, 1
    show_message @"やりましたね　{立向居|たちむかい}さん！\nついに{完成|かんせい}したんですね\n{自分|じぶん}{自身|じしん}の{必殺技|ひっさつわざ}が！", "", "", "", "", ""
    close_message
    wait 15
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{立向居|たちむかい}が{必殺技|ひっさつわざ}\n「まおう・ザ・ハンド」を\n{使|つか}えるようになった！", "", "", ""
    close_message
    wait 25
    load_se_bank 1, "2D_000"
    open_unit_message 1, 10, 0, 2
    show_message @"パスだ　{立向居|たちむかい}！", ""
    open_unit_message 1, 2381, 1, 1
    show_message @"…！　は　はいっ！\n{豪炎寺|ごうえんじ}さん　お{願|ねが}いします！", "", ""
    close_message
    op_40e7 1
    op_40fc 1
    op_40fd 0
    op_3102 2381, 10, 1
    open_unit_message 1, 10, 0, 2
    show_message @"{任|まか}せろ！\n{行|い}くぞ　ヒロト！　{虎丸|とらまる}！", "", "", ""
    close_message
    op_40e7 0
    set &F4, 50
}
function 56, 0x101B
guard eq(F4, 50), eq(op_4009(), 10) {
    open_unit_message 1, 10, 0, 2
    show_message @"{行|い}くぞっ！\nヒロト！　{虎丸|とらまる}！", "", ""
    close_message
    wait 10
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{豪炎寺|ごうえんじ}　ヒロト　{虎丸|とらまる}の\n{力|ちから}がみなぎる…！\n３{人|にん}のＴＰが　{全|ぜん}{回復|かいふく}した！", "", "", "", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
    adjust_tp_percent 10, 100, 1
    adjust_tp_percent 3001, 100, 1
    adjust_tp_percent 3004, 100, 1
    op_406f 1, 10, 259
    set &F4, 60
}
function 57, 0x1010
guard eq(F4, 60), eq(op_4009(), 10), eq(op_400b(), 259) {
    fade_out 1
    stop_bgm 0, 0, 500 &
    op_3006 2
    op_3010 "a3m30a", 1
    unlock_movie 40
    resume_bgm 0, 0, 500 &
    set &F4, 70
    op_3006 1
    set &G22, op_401b(2)
    call_external 3, 905105, 0x1001
    call_external 3, 905101, 0x1001
    op_40e4 1
    op_404e 1, add(op_4006(1), 1)
    op_40c8 10
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40e7 1
    op_40fa 50, 0, 0, 2
    op_40e7 0
    op_3006 0
    fade_in 1
    open_unit_message 2, add(3122, 32768), 0, 2
    show_message @"そ　そんなバカな…。\nオレたちが{点|てん}を{取|と}られるなんて…。", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 14, 2, 2
    show_message @"やった　やったーー！\nついにジ・エンパイアの\n{鉄壁|てっぺき}の{守|まも}りをくずしましたよ！！", "", ""
    open_unit_message 1, 15, 2, 1
    show_message @"やったわね　{冬花|ふゆか}さん！", ""
    open_unit_message 1, 1810, 2, 1
    show_message @"はい！"
    open_unit_message 1, 3001, 0, 1
    show_message @"{決|き}まりましたね　{豪炎寺|ごうえんじ}さん！\nヒロトさん！\nこの{調子|ちょうし}で{攻|せ}めて{行|い}きましょう！", "", "", "", "", ""
    open_unit_message 1, 10, 0, 1
    show_message @"ああ　だが…。"
    open_unit_message 1, 2381, 1, 1
    show_message @"はあはあ…　ぐっ。"
    open_unit_message 1, 3004, 0, 1
    show_message @"みんな　{疲|つか}れが{見|み}えてきている。\nこれじゃあ…。", "", ""
    close_message
    fade_out 0
    stop_bgm 0, 0, 500 &
    fade_out 1
    op_2008 1, "edn_bg00", 0
    open_unit_message 1, 0, 0, 2
    show_message @"みんなが{力|ちから}を{合|あ}わせたことで\nジ・エンパイアのディフェンスから\n１{点|てん}をもぎとることができた。", "", "", ""
    open_unit_message 1, 0, 0, 1
    show_message @"だけど　{世界|せかい}の{壁|かべ}は{厚|あつ}く\nジ・エンパイアも　はげしく\n{攻|せ}め{上|あ}がってきたんだ。", "", "", "", "", ""
    open_unit_message 1, 0, 0, 1
    show_message @"みんなも{負|ま}けずに{攻|せ}めて{行|い}って\n{立向居|たちむかい}も　{必死|ひっし}で{守|まも}った！\nでもみんな　{疲|つか}れが{出|で}てきていた…。", "", "", "", "", "", "", "", ""
    open_unit_message 1, 0, 0, 1
    show_message @"そして…　{失点|しってん}をしてしまい\nイナズマジャパンは…\n{負|ま}けてしまったんだ。", "", ""
    close_message
    fade_out 1
    call_2009 1, 0
    set &G9, 1
    op_307d
}
function 58, 0x1005 {
    op_2021
    op_201b
    fade_out 0
    op_307d
}
function 59, 0x1004 {
    for &F3, 1, 16, 1 {
        op_405b op_406a(2, F3), 0
    }
    op_405e 0, 2, 1
    op_405c 428, 0
    op_405c 259, 0
    op_40ac 0
    op_406f 0, 10, 259
    op_2013
}
function 60, 0x201B {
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
    show_message @"{結局|けっきょく}　{後半|こうはん}でアルゼンチンに\n{得点|とくてん}を{決|き}められ　オレたちは\n{負|ま}けてしまった。", "", "", "", "", ""
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"こうして　オレたちの\n{決勝|けっしょう}{大会|たいかい}{進出|しんしゅつ}が\n{一歩|いっぽ}　{遠|とお}のいてしまった。", "", "", "", "", ""
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{本当|ほんとう}に　ここで{終|お}わってしまって\nいいんだろうか…。", "", ""
    close_message
    wait 30
    open_unit_message 1, 2, 0, 2
    show_message @"っく…！\nやはり　あきらめちゃダメだ！"
    open_unit_message 1, 10, 2, 2
    show_message @"{風丸|かぜまる}！\nここで　とっておきの{情報|じょうほう}だ。", "", ""
    open_unit_message 1, 10, 0, 1
    show_message @"この{試合|しあい}…　もしかしたら\n{勝|か}つことができないかもしれない…。", "", ""
    open_unit_message 1, 10, 0, 1
    show_message @"でも　{頼|たの}む！\nオレにシュートを{打|う}たせてくれ！\n{何|なに}かが　おこせそうな{気|き}がするんだ！", "", "", "", ""
    open_unit_message 1, 2, 2, 2
    show_message @"そうだな！　よしっ！\n{次|つぎ}は　ゼッタイにあきらめるもんか！", ""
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
