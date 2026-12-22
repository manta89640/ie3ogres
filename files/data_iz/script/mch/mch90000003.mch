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
function 12, 0x200B {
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
        set &L10, 11000
        switch op_4012(1) {
            case 3, 2
            set &L10, add(L10, 20)
            break 3
        }
        switch op_4012(2) {
            case 3, 11
            set &L10, add(L10, 1)
            break 3
        }
    }
    else 1 {
        set &L10, 10000
        switch op_4012(1) {
            case 3, 2
            set &L10, add(L10, 20)
            break 3
        }
        switch op_4012(2) {
            case 3, 11
            set &L10, add(L10, 1)
            break 3
        }
    }
    call_external 3, L10, 0x1001
}
function 13, 0x200C {
    op_3006 1
    set &L10, op_406d(op_400b())
    call_external 3, L10, 0x1001
}
function 14, 0x200D {
    op_3006 1
    op_3070 "Kicker= %d", op_400b()
    op_3070 "GK    = %d", op_400c()
    set &L10, op_406d(op_400c())
    if eq(op_400d(), 0) {
        if lt(op_400c(), 100) {
            if and(ge(op_400b(), 100), lt(op_400b(), 496)) {
                set &L10, 100001
            }
        }
    }
    call_external 3, L10, 0x1001
}
function 15, 0x200E, 11 {
    set &L12, op_40ae(L11)
    set &L13, op_40af(L11)
    if lt(L12, 0) {
        set &L12, 5
    }
    if gt(L12, 100) {
        set &L12, 95
    }
    if lt(L13, 0) {
        set &L13, 5
    }
    if gt(L13, 100) {
        set &L13, 95
    }
    op_40ad L11, L12, L13
}
function 16, 0x200F, 11 {
    set &L12, op_40ae(L11)
    set &L13, op_40af(L11)
    if lt(L12, 0) {
        set &L12, 5
    }
    if gt(L12, 100) {
        set &L12, 95
    }
    if lt(L13, 10) {
        set &L13, 15
    }
    if gt(L13, 100) {
        set &L13, 95
    }
    op_40ad L11, L12, L13
}
function 17, 0x2010 {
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
function 18, 0x2011 {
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
function 19, 0x2012 {
    op_3070 "■試合終了演出" &
    if or(lt(op_4006(2), op_4006(1)), and(eq(op_4085(), 5), op_406c())) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J04.SAD" &
        fade_in 1 &
        op_2004 0, "gmdn_v00", 0, 32, 16, 300
    }
    else 1
    if and(eq(op_4006(2), op_4006(1)), ne(op_4085(), 5)) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J05.SAD" &
        fade_in 1 &
        op_2004 0, "gmdn_v02", 0, 32, 16, 300
    }
    else 1
    if or(lt(op_4006(1), op_4006(2)), and(eq(op_4085(), 5), not(op_406c()))) {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J05.SAD" &
        fade_in 1 &
        op_2004 0, "gmdn_v01", 0, 32, 16, 300
    }
    else 1 {
        stop_bgm 0, 0, 100 &
        stop_bgm 1, 0, 100
        play_stream 0, "J05.SAD" &
        fade_in 1 &
        op_3070 "■■■試合結果が不正です■■■"
    }
}
function 20, 0x2013 {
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
function 21, 0x2014 {
    op_3070 "■MatchFieldSelect"
    override_match_settings map_field_id(current_map_name()), 0, 0
}
function 22, 0x2015 {
    play_previous_bgm 0
    op_307b
    fade_in 1
}
function 23, 0x2016 {
    stop_stream 0, 0, 500
    op_2013
}
function 24, 0x2017 {
    if eq(op_406c(), 1) {
        set_bgm 0, "J15", 500
        timeline 0 {
            at_frame 10 {
                call_2003 1, "mbdn_u02", 0, 0, 80, 200, 0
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
                call_2003 1, "mbdn_u02", 0, 0, 80, 200, 2
                set &G9, 3
            }
            at_frame 0 {
                play_bgm 0, 0
                wait 100
            }
        }
    }
}
function 25, 0x2018, 14 {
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
function 26, 0x2019, 16 {
    set &G21, op_406a(L16, rand(1, 11))
    if eq(G21, 0) {
        op_3070 "■フィールドに空きがあった"
        set &G21, op_406a(L16, 1)
    }
    set &F2, add(37000000, G21)
}
function 27, 0x201A {
    set &G12, 0
    set &G21, 0
}
function 28, 0x201C {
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
function 29, 0x201D {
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
function 30, 0x201E {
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
function 31, 0x201F {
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
function 32, 0x2020 {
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
function 33, 0x2021 {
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
function 34, 0x2022 {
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
function 35, 0x2023 {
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
function 36, 0x2024 {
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
function 37, 0x2025 {
    op_3070 "■延長ＰＫ終了"
    if not(and(F1, 16)) {
        op_2012
        op_201c
    }
    op_201a
}
function 38, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F1, 1)) {
    op_201d
}
function 39, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F1, 2)) {
    op_201e
}
function 40, 0x100C
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_201f
}
function 41, 0x100D
guard ne(op_400d(), 0), not(and(F1, 4)) {
    op_201f
}
function 42, 0x100C
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2020
}
function 43, 0x100D
guard eq(op_400d(), 0), not(and(F1, 8)) {
    op_2020
}
function 44, 0x1005
guard not(and(F1, 32)) {
    op_2021
}
function 45, 0x1006
guard not(and(F1, 64)) {
    op_2022
}
function 46, 0x1007
guard not(and(F1, 128)) {
    op_2023
}
function 47, 0x1008
guard not(and(F1, 256)) {
    op_2024
}
function 48, 0x1029
guard not(and(F1, 256)) {
    op_2025
}
function 49, 0x1003 {
}
function 50, 0x1004 {
    queue_game_mode 1
}
