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
    set &F5, 0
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
    set &F6, add(37000000, G21)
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
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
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
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    op_201a
    if and(eq(and(F5, 4096), 4096), not(op_406c())) {
        op_201b
    }
}
function 30, 0x201D {
    op_3070 "■ゴールした"
    set &G12, 1
    set &F6, add(37000000, op_4008())
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    set &G12, 2
    if eq(op_4025(), 1) {
        set &F6, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(1, 1))
    }
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    op_201a
}
function 31, 0x201E {
    op_3070 "■オウンゴール"
    set &G12, 3
    set &F6, add(37000000, op_4008())
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    set &G12, 4
    if eq(op_4025(), 1) {
        set &F6, add(37000000, op_406a(1, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(2, 1))
    }
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    op_201a
}
function 32, 0x201F {
    op_3070 "■シュートキーパーにとられる"
    set &G12, 5
    set &F6, add(37000000, op_4009())
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    set &G12, 6
    if eq(op_4003(op_4009()), 1) {
        set &F6, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(1, 1))
    }
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    op_201a
}
function 33, 0x2020 {
    op_3070 "■シュート枠外へ"
    set &G12, 7
    set &F6, add(37000000, op_4009())
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    set &G12, 8
    if eq(op_4003(op_4009()), 1) {
        set &F6, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F6, add(37000000, op_406a(1, 1))
    }
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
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
        set &F6, op_2018(F6)
        call_external 1, F6, 0x2000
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
        set &F6, op_2018(F6)
        call_external 1, F6, 0x2000
    }
    else 1 {
        if not(and(F5, 16)) {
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
            set &F6, op_2018(F6)
            call_external 1, F6, 0x2000
            set &G12, 24
            op_2019 2
            set &F6, op_2018(F6)
            call_external 1, F6, 0x2000
        }
        else 2 {
            set &G12, 17
            op_2019 1
            set &F6, op_2018(F6)
            call_external 1, F6, 0x2000
            set &G12, 18
            op_2019 2
            set &F6, op_2018(F6)
            call_external 1, F6, 0x2000
        }
    }
    else 1 {
        if not(and(F5, 16)) {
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
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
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
    set &F6, op_2018(F6)
    call_external 1, F6, 0x2000
    op_201a
}
function 37, 0x2024 {
    op_3070 "■延長後半終了"
    if and(eq(op_4006(2), op_4006(1)), or(eq(match_end_rule(), 3), eq(match_end_rule(), 4), eq(match_end_rule(), 8))) {
        set &G12, 23
        op_2019 1
        set &F6, op_2018(F6)
        call_external 1, F6, 0x2000
        set &G12, 24
        op_2019 2
        set &F6, op_2018(F6)
        call_external 1, F6, 0x2000
    }
    else 1 {
        if not(and(F5, 16)) {
            op_2012
            op_201c
        }
    }
    op_201a
}
function 38, 0x2025 {
    op_3070 "■延長ＰＫ終了"
    if not(and(F5, 16)) {
        op_2012
        op_201c
    }
    op_201a
}
function 39, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F5, 1)) {
    op_201d
}
function 40, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F5, 2)) {
    op_201e
}
function 41, 0x100C
guard ne(op_400d(), 0), not(and(F5, 4)) {
    op_201f
}
function 42, 0x100D
guard ne(op_400d(), 0), not(and(F5, 4)) {
    op_201f
}
function 43, 0x100C
guard eq(op_400d(), 0), not(and(F5, 8)) {
    op_2020
}
function 44, 0x100D
guard eq(op_400d(), 0), not(and(F5, 8)) {
    op_2020
}
function 45, 0x1005
guard not(and(F5, 32)) {
    op_2021
}
function 46, 0x1006
guard not(and(F5, 64)) {
    op_2022
}
function 47, 0x1007
guard not(and(F5, 128)) {
    op_2023
}
function 48, 0x1008
guard not(and(F5, 256)) {
    op_2024
}
function 49, 0x1029
guard not(and(F5, 256)) {
    op_2025
}
function 50, 0x2026 {
    play_stream 0, "V0302a01.SAD", 0, 1 &
    open_unit_message 1, 3001, 0, 2, 0, -1
    show_message @"{豪炎寺|ごうえんじ}さん…　キャプテン…。\nオレ　{本気|ほんき}のプレー\nやってみます！", "", ""
    play_stream 0, "V0302a02.SAD", 0, 1 &
    open_unit_message 1, 3001, 0, 1, 0, -1
    show_message @"オレといっしょに{走|はし}ってくれる…。\nオレといっしょに{戦|たたか}ってくれる{人|ひと}たちが\nここにいるんだ！", "", "", ""
    play_stream 0, "V0302a03.SAD", 0, 1 &
    open_unit_message 1, 10, 2, 1, 0, -1
    show_message @"{決|き}めろ！　{虎丸|とらまる}！！", "", ""
    stop_stream 0, 0, 0
    close_message
}
function 51, 0x2027 {
    stop_bgm 0, 0, 500
    op_3006 2
    op_3010 "a3m15a", 1
    unlock_movie 23
    op_3006 1
    set &G22, op_401b(2)
    call_external 3, 905106, 0x1001
    call_external 3, 905101, 0x1001
    op_3006 0
    resume_bgm 0, 0, 500 &
    op_40e4 1
    op_404e 1, add(op_4006(1), 1)
    op_40c8 3001
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40e7 1
    op_40fa 50, 0, 0, 2
    op_40e7 0
    fade_in 0
    play_stream 0, "V0302a04.SAD", 0, 1 &
    open_unit_message 1, 30, 2, 2, 0, -1
    show_message @"あれが　{宇都宮|うつのみや}　{虎丸|とらまる}の\n{本当|ほんとう}の{力|ちから}か！", "", "", "", ""
    play_stream 0, "V0302a05.SAD", 0, 1 &
    open_unit_message 1, 1, 2, 1, 0, -1
    show_message @"すげぇ…　すげえぜ　{虎丸|とらまる}！", ""
    play_stream 0, "V0302a06.SAD", 0, 1 &
    open_unit_message 1, 10, 2, 1, 0, -1
    show_message @"フッ…。"
    stop_stream 0, 0, 0 &
    open_unit_message 1, 3005, 1, 1
    show_message @"{監督|かんとく}サン…　あんた\nあいつの{実力|じつりょく}を{見|み}ぬいて\nこのタイミングで{投入|とうにゅう}したのか…？", "", "", "", ""
    open_unit_message 1, 12, 0, 1
    show_message @"たしかに　カタールの{体力|たいりょく}はすごい。\nでも　{彼|かれ}らだって{人間|にんげん}です。\n{後半|こうはん}になれば{少|すこ}しは{疲|つか}れが{出|で}てきます。", "", "", "", "", "", "", ""
    open_unit_message 1, 14, 2, 1
    show_message @"そうか！　だから{監督|かんとく}はみんなの\n{体力|たいりょく}を{強化|きょうか}させ　{前半|ぜんはん}でできる{限|かぎ}り\nカタールの{体力|たいりょく}を{消耗|しょうもう}させた。", "", "", "", "", "", "", ""
    open_unit_message 1, 14, 2, 1
    show_message @"そして　{後半|こうはん}から{虎丸|とらまる}くんが\nぞんぶんに{動|うご}けるようにした…。\nそういうことですね。", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"…{選手|せんしゅ}には　{活|かつ}やくすべき{場面|ばめん}があり\nチームには{勝|か}つべき{状態|じょうたい}がある。", "", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"{選手|せんしゅ}たちの{能力|のうりょく}を{結集|けっしゅう}し\n{出|だ}し{切|き}らない{限|かぎ}り\n{勝|か}ちつづけることは{不可能|ふかのう}…。", "", "", "", "", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"{力|ちから}を{出|だ}し{惜|お}しんで\n{行|い}ける「{世界|せかい}」など{無|な}い！", "", "", "", "", "", ""
    open_unit_message 1, 3005, 1, 1
    show_message @"…！\n……ふん。"
    close_message
    op_40e7 0
}
function 52, 0x2028 {
    op_2012
    if lt(op_4006(2), op_4006(1)) {
        open_unit_message 1, 3001, 0, 2
        show_message @"{勝|か}ったんですね　オレたちが…！", ""
        open_unit_message 2, add(3043, 32768), 0, 2
        show_message @"バ　バカな！\nわれら　デザートライオンが\nこんなところで{敗|やぶ}れただと！？", ""
        open_unit_message 1, 1, 2, 2
        show_message @"そっちがライオンなら\nこっちには　タイガーがいるんだ！\nしかも　とびっきり{強|つよ}いヤツがさ。", ""
        open_unit_message 2, add(3043, 32768), 0, 2
        show_message @"…！　フフ…　われらの{完敗|かんぱい}ですね。\nあなたたちの{活|かつ}やくをお{祈|いの}りします。\nイナズマジャパン！", "", "", ""
        close_message
    }
    else 1 {
        op_201c
    }
}
function 53, 0x1003 {
    op_2008 1, "mpd_m01", 0
    wait -1, 16384
    call_2009 1, 0
    set &F1, 0
    set &F5, or(F5, 4592)
    op_4113 -1
    op_4067 0
}
function 54, 0x1026
guard eq(F1, 0) {
    open_unit_message 2, add(3051, 32768), 0, 2
    show_message @"ジャマするヤツは　{吹|ふ}き{飛|と}ばす！\nうおおおおお！", "", ""
    close_message
    fade_out 1
    op_40e7 1
    op_40fc 1
    set &F3, op_400e(op_401c(), 0, 1)
    set &F4, op_401c()
    op_4060 F3
    op_4060 F4
    op_40f7 add(3051, 32768), 500
    op_40f6 0
    fade_in 1
    op_310e add(3051, 32768), 1, -1 &
    op_3101 add(3051, 32768), op_40f8(2), op_40f9(2), 2
    op_310e add(3051, 32768), 0, 0
    play_se 1, 103
    op_4060 add(3051, 32768)
    fade_out 1
    op_406b F4, 60, 1
    op_40e7 0
    fade_in 1
    open_unit_message 1, 12, 0, 2
    show_message @"うわっ！\nカタールのプレーは\nずいぶんとラフですねえ。"
    close_message
    set &F1, 10
    op_4067 20
}
function 55, 0x1026
guard eq(F1, 10) {
    open_unit_message 1, 1810, 5, 2
    show_message @"…なんだか　みなさん\n{疲|つか}れてきているみたい。\nスピードも{落|お}ちてきたような。", "", ""
    open_unit_message 1, 12, 0, 1
    show_message @"それは　{気|き}のせいでしょ。\nまあ　{確|たし}かにデザートライオンは\nよく{走|はし}りますがね。", "", "", ""
    close_message
    for &F2, 1, 11, 1 {
        adjust_stamina_percent op_406a(1, F2), -25, 0
    }
    set &F1, 20
    set_text_speed 4
    play_se 1, 129
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{試合|しあい}に{出場|しゅつじょう}している\nイナズマジャパンたちの\nＧＰが　{少|すこ}し{減|へ}ってしまった。", "", "", "", ""
    close_message
}
function 56, 0x1005
guard 1 {
    op_30a0
    open_unit_message 1, 1810, 5, 2
    show_message @"みんなの{動|うご}きがにぶくなっている…。\nこの{暑|あつ}さのせいでしょうか。", "", ""
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3043, 32768), 0, 2
    show_message @"フフ…　{砂漠|さばく}でサッカーをしてきた\nオレたちにとって\nこれくらいの{暑|あつ}さは{当|あ}たり{前|まえ}。", "", "", "", ""
    open_unit_message 2, add(3043, 32768), 0, 1
    show_message @"いわば　この{暑|あつ}さこそ\nオレたちの{本当|ほんとう}の{力|ちから}を\n{発揮|はっき}できるステージなのだ！", "", "", "", ""
    open_unit_message 2, add(3049, 32768), 0, 1
    show_message @"きたえ{上|あ}げられた{身体|からだ}と\n{無限|むげん}の{体力|たいりょく}。\nそれがオレたち{最大|さいだい}の{武器|ぶき}！", "", "", "", "", "", ""
    open_unit_message 2, add(3051, 32768), 0, 1
    show_message @"さあ　もっと{暑|あつ}くなれ！\nそして　{砂漠|さばく}に{迷|まよ}いこんだ\nあわれな{旅人|たびびと}に{敗北|はいぼく}を…！", "", "", "", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 15, 5, 2
    show_message @"{前半|ぜんはん}のラフプレーはそのために？\nイナズマジャパンの{体力|たいりょく}を\n{削|そ}ぐことが{目的|もくてき}だったのね！", "", "", "", ""
    open_unit_message 1, 1811, 0, 2
    show_message @"…{選手|せんしゅ}{交代|こうたい}。", "", ""
    open_unit_message 1, 1811, 0, 2
    show_message @"{虎丸|とらまる}　{行|い}けるな。", "", ""
    open_unit_message 1, 3001, 1, 1
    show_message @"……えっ？　は　はい！"
    open_unit_message 1, 3005, 1, 1
    show_message @"チッ　{出番|でばん}はまだかよ。", ""
    open_unit_message 1, 1, 2, 1
    show_message @"{頼|たの}んだぞ　{虎丸|とらまる}！", "", ""
    open_unit_message 1, 3001, 0, 1
    show_message @"はい！"
    open_unit_message 1, 10, 0, 1
    show_message @"…。"
    close_message
    fade_out 0
    op_40d7 3001, 0
    op_412c 1
    if or(and(ne(party_status(10), 1), ne(party_status(10), 0)), and(ne(party_status(3001), 1), ne(party_status(3001), 0))) {
        op_3070 "■ポジション強制コマンド 2009/7/14版"
        while 1 {
            fade_out 1
            wait 90
            op_2008 1, "edn_bg00", 0
            set_text_speed 4
            open_message_window 5, 1, 0, 0, 0, 0
            show_message @"{虎丸|とらまる}と{豪炎寺|ごうえんじ}を\nフィールドプレイヤーにしてください。", "", ""
            close_message
            fade_out 0
            call_2009 1, 0
            op_307e 25
            fade_out 0
            if and(eq(party_status(10), 1), eq(party_status(3001), 1)) {
                break 4
            }
        }
    }
    op_40cd 3001, 1
    op_40cd 10, 1
    fade_out 1
    op_2008 1, "edn_bg00", 1
    fade_in 1, 15
    op_412c 0
    op_2010 "tt00"
    op_2011 "tt57"
    fade_out 2, 20 &
    wait 45
    fade_out 1, 20
    free_sprite 1
    op_4067 0
    set &F1, 30
}
function 57, 0x1026
guard eq(F1, 30) {
    open_unit_message 1, 3001, 0, 2
    show_message @"もらったーっ！"
    close_message
    fade_out 1
    op_40e7 1
    op_40fc 1
    set &F4, op_406a(2, 10)
    set &F3, op_406a(2, 11)
    op_3070 "★nearUnit = %d", F3
    op_3070 "★dribbleUnit = %d", F4
    op_4060 F3
    op_4060 F4
    op_40f7 3001, 500
    op_4116 3001, 10
    op_4116 10, 10
    op_40f6 0
    fade_in 1
    op_310e 3001, 1, -1 &
    op_3101 3001, op_40f8(2), op_40f9(2), 2
    op_310e 3001, 0, 0
    play_se 1, 103
    op_4060 3001
    timeline 0 {
        at_frame 0 {
            op_310e 3001, 1, -1 &
            op_3101 3001, 55, 17, 2
            op_310e 3001, 0, 1
        }
        at_frame 0 {
            op_310e 10, 1, -1 &
            op_3101 10, 70, 17, 2
            op_310e 10, 0, 1
            op_310d 10, 180, 10, 0
        }
        at_frame 0 {
            op_40f7 3001, 100
            op_40f7 10, 100
            wait 20
            op_40f7 3001, 150
            op_40f7 10, 150
            wait 20
            op_40f7 3001, 200
            op_40f7 10, 200
            wait 20
            op_40f7 3001, 250
            op_40f7 10, 250
            wait 20
        }
        at_frame 60 {
            open_unit_message 1, 14, 2, 2
            show_message @"{虎丸|とらまる}くん　やっぱりすごい！\nこの{前|まえ}の{試合|しあい}と{同|おな}じみたいに\nあっという{間|ま}に　ゴール{前|まえ}ですよ！", "", "", "", "", "", ""
            close_message
        }
    }
    open_unit_message 1, 10, 0, 2
    show_message @"{今|いま}だ！　{打|う}て　{虎丸|とらまる}！", "", "", ""
    close_message
    op_310d 3001, 90, 10, 1
    wait 30
    open_unit_message 1, 3001, 5, 2
    show_message @"…！\nお{願|ねが}いします！", ""
    open_unit_message 1, 14, 1, 1
    show_message @"ええっ！　バックパス！？\nせっかくのシュートチャンスなのに！"
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3045, 32768), 0, 2
    show_message @"フッ　いただきだ！"
    close_message
    fade_out 1
    op_40ad add(3045, 32768), 60, 28
    op_4116 add(3045, 32768), 20
    fade_in 1
    op_40f7 add(3045, 32768), 280
    timeline 0 {
        at_frame 0 {
            op_3103 3001, 65, 17, 1, 2
        }
        at_frame 0 {
            op_310e add(3045, 32768), 1, -1 &
            play_se 1, 103
            op_3101 add(3045, 32768), 65, 17, 2
            op_310e add(3045, 32768), 0, 1
            op_4060 add(3045, 32768)
        }
    }
    open_unit_message 1, 14, 1, 2
    show_message @"ああっ！\nデザートライオンにボールが！"
    open_unit_message 1, 10, 0, 1
    show_message @"{虎丸|とらまる}！　{決定的|けっていてき}なチャンスだぞ！？\nどうして{自分|じぶん}で{打|う}たなかったんだ！", "", "", "", ""
    open_unit_message 1, 3001, 5, 1
    show_message @"…だって　{豪炎寺|ごうえんじ}さんの{方|ほう}が\n{確実|かくじつ}だと{思|おも}って。", "", "", "", ""
    open_unit_message 1, 3001, 5, 1
    show_message @"それに…\n…オレが{決|き}めたら　ダメなんです。", ""
    open_unit_message 1, 10, 0, 1
    show_message @"どういう{意味|いみ}だ　{虎丸|とらまる}！", "", ""
    close_message
    fade_out 0
    set_bgm_gain 500
    op_2008 1, "c3t0302", 0
    wait 30
    open_unit_message 2, 1114, 0, 1
    set_text_speed 2
    open_message_with_speakers "たえ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{虎丸|とらまる}…。\nまさかあの{子|こ}　まだあの{頃|ころ}のことを\n{気|き}にしているんじゃ…？", "", "", "", ""
    open_unit_message 1, 1114, 0, 1
    set_text_speed 1
    open_message_with_speakers "ひびき", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"…「{非凡|ひぼん}なサッカーセンスをもつ\nストライカーがいる。」\n{彼|かれ}の{存在|そんざい}は　うわさになっていました。", "", "", ""
    open_message_with_speakers "ひびき", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{彼|かれ}が{出|で}た{試合|しあい}は\nいつも{大差|たいさ}で{勝|か}つのがあたりまえ。\n…そうでしたね。", "", "", "", "", ""
    open_unit_message 2, 1114, 0, 1
    set_text_speed 2
    open_message_with_speakers "たえ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"はい。　ドリブルからシュートまで\n{全部|ぜんぶ}{１人|ひとり}で{決|き}めてしまって…。", "", "", ""
    open_unit_message 1, 1114, 0, 1
    set_text_speed 1
    open_message_with_speakers "ひびき", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"だが　それは…\nチームメイトの{活|かつ}やくの{場|ば}を\nうばうということでもあった。", "", ""
    close_message
    stop_bgm 0, 0, 500
    fade_out 1
    call_2009 1, 0
    op_2008 1, "c3t0301", 0
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"…おまえがいると\nサッカー　つまんないんだよ。"
    close_message
    fade_out 1
    op_2008 1, "c3t0302", 0
    resume_bgm 0, 0, 500 &
    open_unit_message 1, 1114, 0, 1
    set_text_speed 1
    open_message_with_speakers "ひびき", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"そして　チームメイトは\n{虎丸|とらまる}を{試合|しあい}から{外|はず}すようになった。", "", "", ""
    open_unit_message 2, 1114, 0, 1
    set_text_speed 2
    open_message_with_speakers "たえ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"いつの{頃|ころ}からでしょう…。\nあの{子|こ}がシュートを\n{打|う}たなくなったのは。", "", "", ""
    open_message_with_speakers "たえ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{絶好|ぜっこう}のシュートチャンスでも\n{自|みずか}らは{打|う}たず　チームメイトに\nボールを{回|まわ}すようになった…。", "", "", "", ""
    open_message_with_speakers "たえ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{自分|じぶん}を{抑|おさ}えて…。\nあの{子|こ}　{本当|ほんとう}はもっと\nのびのびとプレーしたいはずなのに…。", "", "", "", ""
    open_unit_message 1, 1114, 0, 1
    set_text_speed 1
    open_message_with_speakers "ひびき", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{自分|じぶん}のプレーを\nできなくしているのは…\n{虎丸|とらまる}{自身|じしん}なのです。", "", "", ""
    open_unit_message 2, 1114, 0, 1
    set_text_speed 2
    open_message_with_speakers "たえ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"えっ？"
    open_unit_message 1, 1114, 0, 1
    set_text_speed 1
    open_message_with_speakers "ひびき", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{確|たし}かに　{彼|かれ}のずば{抜|ぬ}けた\nサッカーセンスを{活|い}かすためには\n{優|すぐ}れた{選手|せんしゅ}たちが{必要|ひつよう}…。", "", "", "", "", "", "", ""
    open_message_with_speakers "ひびき", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"{虎丸|とらまる}は{気|き}づいていないのです。\n{彼|かれ}の{本気|ほんき}のプレーに{応|こた}えてくれる\nチームメイトに…。", "", "", "", "", ""
    close_message
    fade_out 0
    call_2009 1, 0
    set_bgm_gain 1000
    op_40ad add(3045, 32768), 60, 35
    op_40fc -1
    op_40fd 1, 32, -236, 0
    fade_in 0, 15
    play_stream 0, "V0301a01.SAD", 0, 1 &
    open_unit_message 1, 10, 0, 2, 0, -1
    show_message @"{虎丸|とらまる}！　さっきからなんだ\nおまえのプレーは！", ""
    play_stream 0, "V0301a03.SAD", 0, 1 &
    open_unit_message 1, 3001, 5, 1, 0, -1
    show_message @"これが　オレのベストです！\nオレのアシストでみんなが{点|てん}を{取|と}る！\nそれが{一番|いちばん}なんですよ！", "", "", ""
    play_stream 0, "V0301a04.SAD", 0, 1 &
    open_unit_message 1, 3001, 5, 1, 0, -1
    show_message @"そうすれば　オレがみんなの\n{活|かつ}やくの{場|ば}を　うばうことも{無|な}い…。\n{楽|たの}しくサッカーができるんです！", "", "", "", ""
    timeline 0 {
        at_frame 0 {
            op_310e 10, 1, -1 &
            op_3101 10, 65, 17, 2
            op_310e 10, 0, 1
        }
        at_frame 0 {
            play_stream 0, "V0301a05.SAD", 0, 1 &
            open_unit_message 1, 10, 0, 1, 0, -1
            show_message @"ふざけるな！"
            play_stream 0, "V0301a06.SAD", 0, 1 &
            open_unit_message 1, 3001, 5, 1, 0, -1
            show_message @"…っ！！"
            play_stream 0, "V0301a07.SAD", 0, 1 &
            open_unit_message 1, 10, 0, 1, 0, -1
            show_message @"サッカーは{人|ひと}の{顔色|かおいろ}をうかがって\nやるようなものじゃない…。\n{見|み}ろ！", "", "", ""
            play_stream 0, "V0301a08.SAD", 0, 1 &
            open_unit_message 1, 10, 0, 1, 0, -1
            show_message @"ここにいるのは{日本中|にっぽんじゅう}から\n{集|あつ}められた　{最強|さいきょう}のプレーヤー。\nそして　{敵|てき}は「{世界|せかい}」だ。", "", "", "", "", ""
            play_stream 0, "V0301a09.SAD", 0, 1 &
            open_unit_message 1, 10, 0, 1, 0, -1
            show_message @"オレたちは{世界|せかい}と{戦|たたか}い\n{勝|か}つためにここにいるんだ。\n{忘|わす}れるな！", "", "", "", ""
            play_stream 0, "V0301a10.SAD", 0, 1 &
            open_unit_message 1, 1, 2, 1, 0, -1
            show_message @"そうだぜ　{虎丸|とらまる}！", ""
            play_stream 0, "V0301a11.SAD", 0, 1 &
            open_unit_message 1, 1, 2, 1, 0, -1
            show_message @"「{全員|ぜんいん}」が「{全力|ぜんりょく}」でゴールを\n{目指|めざ}さなくちゃ　{勝|か}てないぜ？\nもっと　チームメイトを{信|しん}じろって！", "", "", "", "", ""
            play_stream 0, "V0301a12.SAD", 0, 1 &
            open_unit_message 1, 3001, 5, 1, 0, -1
            show_message @"チーム…　メイト…。"
            play_stream 0, "V0301a13.SAD", 0, 1 &
            open_unit_message 1, 3002, 0, 1, 0, -1
            show_message @"…。"
            play_stream 0, "V0301a14.SAD", 0, 1 &
            open_unit_message 1, 1, 2, 1, 0, -1
            show_message @"{今|いま}の{想|おも}いを　サッカーにぶつけろ！\nオレたちが{全部|ぜんぶ}{受|う}け{止|と}めてやる！", "", "", "", "", ""
            play_stream 0, "V0301a15.SAD", 0, 1 &
            open_unit_message 1, 3001, 5, 1, 0, -1
            show_message @"キャプテン…。"
            play_stream 0, "V0301a16.SAD", 0, 1 &
            open_unit_message 1, 30, 2, 1, 0, -1
            show_message @"ここには　おまえのプレーをひがんだり\nジャマだと{感|かん}じるようなヤワなヤツは\n{１人|ひとり}もいない。", "", ""
            play_stream 0, "V0301a17.SAD", 0, 1 &
            open_unit_message 1, 1, 2, 1, 0, -1
            show_message @"やろうぜ　{虎丸|とらまる}！", ""
            play_stream 0, "V0301a18.SAD", 0, 1 &
            open_unit_message 1, 3001, 0, 1, 0, -1
            show_message @"いいんですか？\n…オレ　{思|おも}いっきりやっちゃっても？", ""
            play_stream 0, "V0301a19.SAD", 0, 1 &
            open_unit_message 1, 10, 2, 1, 0, -1
            show_message @"フフッ。\nオレを{驚|おどろ}かせてみろ　{虎丸|とらまる}。", "", ""
            play_stream 0, "V0301a20.SAD", 0, 1 &
            open_unit_message 1, 3001, 0, 1, 0, -1
            show_message @"…！\nはい！！"
            play_stream 0, "V0301a21.SAD", 0, 1 &
            open_unit_message 1, 1, 2, 1, 0, -1
            show_message @"よーし！　みんな\n{虎丸|とらまる}にボールを{回|まわ}すんだ！\n{最後|さいご}まで{気|き}を{抜|ぬ}くなよ！", "", "", "", "", ""
            stop_stream 0, 0, 0
            close_message
        }
    }
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{虎丸|とらまる}のＴＰが{全|ぜん}{回復|かいふく}！\n{虎丸|とらまる}にボールを{回|まわ}して\nシュートを{打|う}たせよう！", "", "", "", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
    adjust_tp_percent 3001, 100, 1
    op_4059 3001, 160
    op_40fd 0
    op_40fc 1
    op_40e7 0
    set &F1, 40
}
function 58, 0x101B
guard eq(F1, 40), eq(op_4009(), 3001), eq(op_40eb(), 0) {
    op_2026
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{虎丸|とらまる}の{力|ちから}がみなぎる…。\n{虎丸|とらまる}のＴＰが{全|ぜん}{回復|かいふく}！", "", "", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
    adjust_tp_percent 3001, 100, 1
    set &F1, 50
    op_406f 1, 3001, 160
    set &F5, or(F5, 15)
    op_40e7 0
}
function 59, 0x1010
guard eq(F1, 50), eq(op_400b(), 160) {
    fade_out 0
    op_2027
    fade_out 1
    set &F1, 60
    op_406f 0, 3001, 160
    set &F5, and(F5, 65520)
    op_40c3 2, 1
    op_40e7 0
}
function 60, 0x1006
guard 1 {
    if lt(op_4006(2), op_4006(1)) {
        if le(60, F1) {
            op_30a0
            op_2028
        }
        else 2 {
            op_2026
            op_2027
            op_3070 "■ホイッスル等の処理"
            op_30a0
            op_2028
        }
    }
    else 1
    if lt(op_4006(1), op_4006(2)) {
        op_30a0
        op_201c
    }
    else 1 {
        op_30a0
        op_2022
    }
}
function 61, 0x1007
guard 1 {
    op_30a0
    op_2023
}
function 62, 0x1008
guard 1 {
    if le(op_4006(2), op_4006(1)) {
        if le(60, F1) {
            op_30a0
            if eq(op_4006(2), op_4006(1)) {
                op_2024
            }
            else 3 {
                op_2028
            }
        }
        else 2 {
            op_2026
            op_2027
            op_3070 "■ホイッスル等の処理"
            op_30a0
            op_2028
        }
    }
    else 1 {
        op_30a0
        op_201c
    }
}
function 63, 0x1029
guard 1 {
    op_30a0
    op_2028
}
function 64, 0x1004 {
    op_40cd 3001, 0
    op_40cd 10, 0
    op_2013
}
function 65, 0x201B {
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
    open_unit_message 1, 3001, 0, 2
    show_message @"{円堂|えんどう}さん！\nここで　とっておきの{情報|じょうほう}です。", "", ""
    open_unit_message 1, 3001, 0, 1
    show_message @"この{試合|しあい}は　ボクにシュートを\n{打|う}たせてください！\nきっと　かつやくしてみせますよ！", "", ""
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
