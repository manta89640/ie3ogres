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
    op_2010 "tt00"
    op_2011 "tt56"
    fade_out 1
    wait 10
    for &F4, 1, 16, 1 {
        if and(and(ne(op_406a(1, F4), 1), ne(op_406a(1, F4), 30)), and(ne(op_406a(1, F4), 3005), and(ne(op_406a(1, F4), 31), ne(op_406a(1, F4), 0)))) {
            op_3070 "★脱退→%d", op_406a(1, F4)
            op_403f op_406a(1, F4)
        }
    }
    op_403e 3162, 20, 5, 0, 1, 1
    op_403e 3163, 20, 6, 0, 1, 1
    op_403e 3164, 20, 7, 0, 1, 1
    op_403e 3165, 20, 8, 0, 1, 1
    op_403e 3166, 20, 9, 0, 1, 1
    op_403e 3169, 20, 10, 0, 1, 1
    op_403e 3170, 22, 11, 0, 1, 1
    op_4120
    op_40f4 3170
    wait 10
    op_307b
    wait 10
    op_412d 3162, 1
    op_412d 3163, 1
    op_412d 3164, 1
    op_412d 3165, 1
    op_412d 3166, 1
    op_412d 3169, 1
    op_412d 3170, 1
    wait 10
    fade_in 1
    open_unit_message 1, 30, 0, 2
    show_message @"{円堂|えんどう}　フォーメーションは\n{今|いま}のままで　{大丈夫|だいじょうぶ}か？", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"{試合|しあい}に{入|はい}る{前|まえ}に\n{一度|いちど}　{確認|かくにん}しておいた{方|ほう}が\nいいかもしれないぞ。", "", "", "", "", "", ""
    close_message
    fade_out 1
    op_307e 25
    set_bgm 0, "E308"
    play_bgm 0, 0 &
    op_3006 1
    call_external 3, 142800, 0x1001
    op_3006 0
    stop_bgm 0, 0, 500
    set &F3, 10
    set &F4, 0
    set &F7, 0
    set &F1, or(F1, 4128)
    op_4067 0
}
function 51, 0x1026
guard eq(F3, 10) {
    fade_out 1
    op_40e7 1
    op_40fc 1
    set &F5, op_400e(op_401c(), 0, 1)
    set &F6, op_401c()
    op_4060 F5
    op_4060 F6
    op_40f7 add(3110, 32768), 500
    op_40f6 0
    fade_in 1
    op_310e add(3110, 32768), 1, -1 &
    op_3101 add(3110, 32768), op_40f8(2), op_40f9(2), 2
    op_310e add(3110, 32768), 0, 0
    play_se 1, 103
    op_4060 add(3110, 32768)
    open_unit_message 1, 3165, 0, 2, 509
    show_message @"おいおい！　いきなり\nボールをうばわれちまったぞ！？"
    open_unit_message 1, 3162, 0, 1, 509
    show_message @"くっ！　やっぱり\nいつものメンバーじゃ{無|な}いから\nバランスが{良|よ}くないんだ…！", "", ""
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3110, 32768), 0, 2
    show_message @"ククッ…　オレたちチームＫこそ\n{総帥|そうすい}の{理想|りそう}！　{究極|きゅうきょく}のチーム！", "", "", ""
    open_unit_message 2, add(3110, 32768), 0, 1
    show_message @"そしてこれが…　{究極|きゅうきょく}のシュートだ！！\nうおおおお！", ""
    close_message
    fade_out 1
    op_4114 add(3110, 32768), 50.0, 0
    op_4114 add(3110, 32768), 50.0, -1
    op_40fa 50, 100, 0, 2
    op_40ad op_406a(1, 1), 50, 98
    op_310d op_406a(1, 1), 270, 30, 0
    op_40e7 0
    set &G22, add(3110, 32768)
    op_3006 1
    call_external 3, 905209, 0x1001
    set &G22, op_406a(1, 1)
    call_external 3, 905105, 0x1001
    call_external 3, 905101, 0x1001
    op_40e4 2
    op_404e 2, add(op_4006(2), 1)
    op_40c8 add(3110, 32768), 1, 3
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40e7 1
    op_40fd 1, op_4103(add(3110, 32768)), op_4104(add(3110, 32768))
    op_40e7 0
    op_40e5 0
    op_3006 0
    open_unit_message 2, add(3110, 32768), 0, 2
    show_message @"どうだ！　{究極|きゅうきょく}のペンギン…\nそれが{皇帝|こうてい}ペンギンＸ！\nそしてオレが…　{究極|きゅうきょく}だ！！", "", "", ""
    open_unit_message 2, 1806, 0, 1
    show_message @"{鬼道|きどう}よ　これでわかっただろう。\nわたしという{過去|かこ}からは\n{逃|のが}れることはできないのだ。", "", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 30, 0, 2
    show_message @"もうそんな{言葉|ことば}にはまどわされん！\n{過去|かこ}を{背負|せお}っても\n{前|まえ}へ{進|すす}むことはできる！", "", "", "", "", ""
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, 1806, 0, 2
    show_message @"{今|いま}のおまえを{作|つく}ったのはわたしだ。\n{帰|かえ}って{来|こ}い　{鬼道|きどう}。\nわたしの{元|もと}にしかおまえの{未来|みらい}はない。", "", "", "", "", "", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 30, 0, 2
    show_message @"ならば　これからの{道|みち}はオレが{作|つく}る！\nオレは　{円堂|えんどう}と…\nイナズマジャパンと{共|とも}に{進|すす}む！", "", "", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"{行|い}くぞ！\nついてこい{不動|ふどう}！　{佐久間|さくま}！", "", "", ""
    open_unit_message 1, 3005, 0, 1
    show_message @"へっ　{仕切|しき}ってんじゃねえよ。", ""
    open_unit_message 1, 31, 0, 1
    show_message @"{見|み}せてやる！\nこれが　オレたちが{作|つく}り{上|あ}げた\nオレたちだけの{技|わざ}！", "", "", "", ""
    open_unit_message 1, 3005, 0, 1
    show_message @"{皇帝|こうてい}ペンギンの{最終|さいしゅう}{進化|しんか}{形|けい}！\n「{皇帝|こうてい}ペンギン３{号|ごう}」！！", "", "", "", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"{影山|かげやま}…！\nこの{技|わざ}こそが　オレたちの{答|こた}えだ！", "", "", ""
    close_message
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{鬼道|きどう}が{必殺技|ひっさつわざ}\n「{皇帝|こうてい}ペンギン３{号|ごう}」を\n{使|つか}えるようになった！", "", "", "", "", ""
    close_message
    fade_out 1
    load_se_bank 1, "2D_000"
    op_4059 30, 241
    op_409a 30, 241, 3005, 31
    op_40e7 1
    op_40fd 0
    op_40e7 0
    set &F3, 20
    op_40c3 1, 1
}
function 52, 0x1010
guard eq(F7, 0), eq(op_400b(), 241) {
    open_unit_message 1, 30, 0, 2
    show_message @"{行|い}くぞ！　これがオレたちの{必殺技|ひっさつわざ}…\n「{皇帝|こうてい}ペンギン３{号|ごう}」だ！", "", "", "", ""
    close_message
    set &F3, 30
    set &F7, 1
    op_2001
}
function 53, 0x1005
guard 1 {
    open_unit_message 1, 31, 0, 2
    show_message @"くっ！　あの{鬼|き}{道|どう}のニセモノ　{強|つよ}いな。\n{鬼道|きどう}の{技|わざ}やテクニックを\nそのままコピーしているだけある。", "", "", "", "", ""
    open_unit_message 1, 1, 10, 1
    show_message @"おまえ！　おまえは\n{鬼道|きどう}のコピーで{満足|まんぞく}なのか！？", "", ""
    open_unit_message 1, 1, 10, 1
    show_message @"{自分|じぶん}{自身|じしん}のサッカーはどこにあるんだ！\nそんなふうにサッカーやって\n{楽|たの}しいのかよ！？", "", "", ""
    open_unit_message 1, 3170, 1, 1
    show_message @"そうだ！　ミスターＫは\nおまえたちを{利用|りよう}しているだけだ！\n{目|め}を{覚|さ}ませ！", "", "", ""
    open_unit_message 1, 0, 0, 2
    open_unit_message 2, add(3110, 32768), 0, 2
    show_message @"…オレはおまえにあこがれていたよ。\nイタリアの{白|しろ}い{流星|りゅうせい}\nフィディオ・アルデナ。", "", ""
    open_unit_message 2, add(3111, 32768), 0, 1
    show_message @"サッカーをするものなら\n{誰|だれ}でもあこがれる{夢|ゆめ}…。\n{代表|だいひょう}として{世界|せかい}{大会|たいかい}に{出場|しゅつじょう}する…。", "", "", "", "", "", ""
    open_unit_message 2, add(3111, 32768), 0, 1
    show_message @"だが　それは{選|えら}ばれた{人間|にんげん}だけ。\nオレにはとうてい{届|とど}かない{夢|ゆめ}だった。\nそんな{時|とき}　{総帥|そうすい}が{現|あらわ}れた…。", "", "", "", "", "", "", ""
    open_unit_message 2, add(3110, 32768), 0, 1
    show_message @"{総帥|そうすい}はオレたちに{力|ちから}をくれたんだ！\nオレは{究極|きゅうきょく}！　{誰|だれ}もオレに\n{勝|か}つことなどできない！", "", "", "", "", ""
    open_unit_message 2, 0, 0, 2
    open_unit_message 1, 3170, 1, 2
    show_message @"{究極|きゅうきょく}のものなど{存在|そんざい}しない！\nみんな{究極|きゅうきょく}のプレーをめざし{努力|どりょく}する。\n{努力|どりょく}するから{進化|しんか}するんだ！", "", "", "", "", "", ""
    open_unit_message 1, 3170, 1, 1
    show_message @"{自分|じぶん}を{究極|きゅうきょく}だと{認|みと}めたら\n{進化|しんか}はそこで{終|お}わるぞ！", "", "", "", "", ""
    open_unit_message 1, 0, 0, 2
    open_unit_message 2, add(3110, 32768), 0, 2
    show_message @"…！　{黙|だま}れ！！\n{後半|こうはん}からは　そんな{口|くち}を\nたたけないようにしてやる！", "", "", ""
    close_message
    wait 30
    load_se_bank 1, "2D_422"
    play_se 1, 1
    open_unit_message 2, add(3110, 32768), 9, 2
    show_message @"…うっ！\nくっ　なんだ…　これは…？"
    open_unit_message 2, add(3111, 32768), 0, 1
    show_message @"デモーニオ？\n{急|きゅう}に{立|た}ち{止|ど}まって　どうかしたのか。", "", "", ""
    open_unit_message 2, add(3110, 32768), 0, 1
    show_message @"い　いや…　なんでもない。\n{行|い}こう！", ""
    open_unit_message 2, 1806, 0, 2
    show_message @"…フン　やはりヤツでは\nあの{力|ちから}に　たえられないか…。", ""
    close_message
    load_se_bank 1, "2D_000"
    set &F3, 30
}
function 54, 0x1004 {
    fade_out 1
    op_403f 3162, 1, 1
    op_403f 3163, 1, 1
    op_403f 3164, 1, 1
    op_403f 3165, 1, 1
    op_403f 3166, 1, 1
    op_403f 3169, 1, 1
    op_403f 3170, 1, 1
    op_412d 3162, 0
    op_412d 3163, 0
    op_412d 3164, 0
    op_412d 3165, 0
    op_412d 3166, 0
    op_412d 3169, 0
    op_412d 3170, 0
    op_4120 1
    op_2013
}
function 55, 0x201B {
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
    show_message @"こうして　オレたちは\nミスターＫ…　{影山|かげやま}が{率|ひき}いるチームに\n{負|ま}けてしまったんだ…。", "", "", ""
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"フィディオたち　イタリア{代表|だいひょう}の{座|ざ}も\nチームＫに　うばわれてしまった。\nオレたちには　{何|なに}もできないのか…。", "", "", ""
    close_message
    wait 30
    open_unit_message 1, 1, 9, 2
    show_message @"ダメだ　ダメだ！\nこんなところで\nあきらめちゃいけないっ！！"
    open_unit_message 1, 30, 0, 2
    show_message @"ああ　{円堂|えんどう}！\n{影山|かげやま}の{野望|やぼう}は　{必|かなら}ず{止|と}めてみせる！\nこんなところで　{終|お}わってはいけない！", "", "", "", "", "", ""
    open_unit_message 1, 1, 2, 2
    show_message @"そうだよな！　よーっし！\n{次|つぎ}こそは　ゼッタイに{勝|か}つぞー！", "", ""
    open_unit_message 1, 3005, 0, 2
    show_message @"へっ　{仕切|しき}ってんじゃねえよ。\nこの{試合|しあい}　カギをにぎるのは\nオレたちの「{皇帝|こうてい}ペンギン３{号|ごう}」だ！", "", "", "", ""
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
