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
function 51, 0x1022 {
}
function 52, 0x1003 {
    op_2008 1, "mpd_m01", 0
    wait -1, 16384
    call_2009 1, 0
    op_2010 "tt00"
    op_2011 "tt91"
    op_2011 "tt92"
    for &F3, 1, 16, 1 {
        op_405b op_406a(1, F3), 1
        op_405b op_406a(2, F3), 1
    }
    if ne(and(G57, 8), 8) {
        op_405b 3002, 0
    }
    else 1 {
        op_405b add(3002, 32768), 0
    }
    op_4067 0
    set &F1, or(F1, 32)
    set &F4, 0
    set &F5, 0
}
function 53, 0x1026
guard or(and(ne(and(G57, 8), 8), eq(F4, 0)), and(eq(and(G57, 8), 8), eq(F4, 20))) {
    fade_out 1
    op_2008 1, "edn_bg00", 0
    set_text_speed 1
    if ne(and(G57, 8), 8) {
        open_message_window 5, 1, 0, 0, 0, 0
        show_message @"ついに{代表|だいひょう}{選考|せんこう}{試合|じあい}が{始|はじ}まった！\nみんな　{最初|さいしょ}っから{気合|きあ}いじゅうぶんで\nすっげえプレーの{連続|れんぞく}だったんだ！", "", "", "", "", "", "", ""
    }
    else 1 {
        open_message_window 5, 1, 0, 0, 0, 0
        show_message @"いよいよ{後半|こうはん}{戦|せん}に{突入|とつにゅう}した。\nみな　{日本|にっぽん}{代表|だいひょう}の{座|ざ}をめざし\nもてる{力|ちから}のすべてをぶつけてきたんだ。", "", "", "", "", "", "", ""
    }
    close_message
    fade_out 1
    call_2009 1, 0
    timeline 0 {
        at_frame 0 {
            fade_out 0
        }
        at_frame 0 {
            stop_bgm 0, 0, 500
            wait 30
        }
    }
    op_3006 2
    op_3010 "a3m10a", 1
    unlock_movie 18
    resume_bgm 0, 0, 500
    if ne(and(G57, 8), 8) {
        op_3006 1
        set &G22, 2338
        call_external 3, 905201, 0x1001
        set &G22, add(2381, 32768)
        call_external 3, 905301, 0x1001
        op_40ad add(2381, 32768), 50, 2
        op_40e6 add(2381, 32768), 5
        op_40ad 2338, 50, 20
        op_40e6 2338, 1
        op_4060 op_400f(1, 1)
        op_4060 add(2381, 32768)
    }
    else 1 {
        op_3006 1
        set &G22, add(2338, 32768)
        call_external 3, 905201, 0x1001
        set &G22, 2381
        call_external 3, 905301, 0x1001
        op_40ad 2381, 50, 95
        op_40e6 2381, 1
        op_40ad add(2338, 32768), 50, 80
        op_40e6 add(2338, 32768), 5
        op_4060 op_400f(1, 1)
        op_4060 2381
    }
    op_40e7 1
    op_3006 0
    fade_in 0
    if ne(and(G57, 8), 8) {
        open_unit_message 2, add(2381, 32768), 2, 2
        show_message @"さすが{吹雪|ふぶき}さんだ\nまだ　シュートを{止|と}めた{手|て}が\nビリビリしている…！", "", "", ""
        open_unit_message 2, 0, 0, 2
        open_unit_message 1, 2338, 0, 2
        show_message @"ふっ　{腕|うで}を{上|あ}げたね　{立|たち}{向居|むかい}くん。\nでも{次|つぎ}は{決|き}めるよ！", "", "", "", "", "", ""
        close_message
    }
    else 1 {
        open_unit_message 1, 2381, 2, 2
        show_message @"さすが{吹雪|ふぶき}さんだ\nまだ　シュートを{止|と}めた{手|て}が\nビリビリしている…！", "", "", ""
        open_unit_message 1, 0, 0, 2
        open_unit_message 2, add(2338, 32768), 0, 2
        show_message @"ふっ　{腕|うで}を{上|あ}げたね　{立|たち}{向居|むかい}くん。\nでも{次|つぎ}は{決|き}めるよ！", "", "", "", "", "", ""
        close_message
    }
    close_message
    op_40e7 0
    set &F4, 10
}
function 54, 0x1026
guard or(and(ne(and(G57, 8), 8), eq(F4, 20)), and(eq(and(G57, 8), 8), eq(F4, 0))) {
    fade_out 1
    op_2008 1, "edn_bg00", 0
    set_text_speed 1
    if ne(and(G57, 8), 8) {
        open_message_window 5, 1, 0, 0, 0, 0
        show_message @"いよいよ{後半|こうはん}{戦|せん}だ！\nみんな　{日本|にっぽん}{代表|だいひょう}の{座|ざ}をめざして\nもてる{力|ちから}のすべてをぶつけたんだ！", "", "", "", "", "", ""
    }
    else 1 {
        open_message_window 5, 1, 0, 0, 0, 0
        show_message @"ついに{代表|だいひょう}{選考|せんこう}{試合|じあい}が{始|はじ}まった。\n{最初|さいしょ}から　みなの{士気|しき}はじゅうぶんで\n{激戦|げきせん}がくり{広|ひろ}げられたんだ。", "", "", "", "", "", "", "", ""
    }
    close_message
    fade_out 1
    call_2009 1, 0
    timeline 0 {
        at_frame 0 {
            fade_out 0
        }
        at_frame 0 {
            stop_bgm 0, 0, 500
            wait 30
        }
    }
    op_3006 2
    op_3010 "a3m09a", 1
    unlock_movie 17
    resume_bgm 0, 0, 500
    if ne(and(G57, 8), 8) {
        op_40ad 1, 50, 95
        op_40e6 1, 1
        op_40ad 3002, 42, 93
        op_40e6 3002, 2
        op_40ad add(10, 32768), 48, 80
        op_40e6 add(10, 32768), 5
        op_40ad add(3005, 32768), 60, 78
        op_40e6 add(3005, 32768), 5
        op_40ad add(30, 32768), 50, 84
        op_40e6 add(30, 32768), 5
        op_4060 op_400f(1, 1)
        op_4060 add(30, 32768)
    }
    else 1 {
        op_40ad add(1, 32768), 50, 3
        op_40e6 add(1, 32768), 5
        op_40ad add(3002, 32768), 42, 7
        op_40e6 add(3002, 32768), 4
        op_40ad 10, 48, 20
        op_40e6 10, 1
        op_40ad 3005, 60, 22
        op_40e6 3005, 1
        op_40ad 30, 50, 16
        op_40e6 30, 1
        op_4060 op_400f(1, 1)
        op_4060 30
    }
    op_40e7 1
    op_3006 0
    if ne(and(G57, 8), 8) {
        op_40fd 1, op_4103(add(30, 32768)), op_4104(add(30, 32768))
        fade_in 0
        open_unit_message 2, add(30, 32768), 0, 2
        show_message @"{行|い}くぞ　{円堂|えんどう}！", "", ""
        open_unit_message 2, 0, 0, 2
        open_unit_message 1, 1, 2, 2
        show_message @"{来|こ}い！　おまえのシュート\n{絶対|ぜったい}に{止|と}めてみせる！", "", "", ""
        close_message
    }
    else 1 {
        op_40fd 1, op_4103(30), op_4104(30)
        fade_in 0
        open_unit_message 1, 30, 0, 2
        show_message @"{行|い}くぞ　{円堂|えんどう}！", "", ""
        open_unit_message 1, 0, 0, 2
        open_unit_message 2, add(1, 32768), 2, 2
        show_message @"{来|こ}い！　おまえのシュート\n{絶対|ぜったい}に{止|と}めてみせる！", "", "", ""
        close_message
    }
    timeline 0 {
        at_frame 0 {
            fade_out 0
        }
        at_frame 0 {
            stop_bgm 0, 0, 500
            wait 30
        }
    }
    if ne(and(G57, 8), 8) {
        op_40ad 1, 50, 98
        op_40e6 1, 1
        op_40ad 3002, 38, 93
        op_40e6 3002, 2
        op_40ad add(10, 32768), 48, 76
        op_40e6 add(10, 32768), 5
        op_40ad add(3005, 32768), 60, 74
        op_40e6 add(3005, 32768), 5
        op_40ad add(30, 32768), 50, 80
        op_40e6 add(30, 32768), 5
    }
    else 1 {
        op_40ad add(1, 32768), 50, 3
        op_40e6 add(1, 32768), 5
        op_40ad add(3002, 32768), 38, 7
        op_40e6 add(3002, 32768), 4
        op_40ad 10, 48, 24
        op_40e6 10, 1
        op_40ad 3005, 60, 26
        op_40e6 3005, 1
        op_40ad 30, 50, 20
        op_40e6 30, 1
    }
    op_3006 2
    op_3010 "a3m11a", 1
    unlock_movie 19
    resume_bgm 0, 0, 500
    if ne(and(G57, 8), 8) {
        op_4060 1
    }
    else 1 {
        op_4060 add(1, 32768)
    }
    op_3006 0
    fade_in 0
    if ne(and(G57, 8), 8) {
        open_unit_message 1, 1, 10, 2
        show_message @"な　なんだ{今|いま}の！", ""
        open_unit_message 1, 0, 0, 2
        open_unit_message 2, add(3005, 32768), 1, 2
        show_message @"ちっ　ミスったのか！"
        open_unit_message 2, add(30, 32768), 0, 1
        show_message @"シュートが…　{急|きゅう}に{失速|しっそく}した…。", "", ""
        open_unit_message 2, 0, 0, 2
        open_unit_message 1, 3002, 0, 2
        show_message @"{今|いま}ので…　{良|よ}かったのか？", "", ""
        close_message
    }
    else 1 {
        open_unit_message 2, add(1, 32768), 10, 2
        show_message @"な　なんだ{今|いま}の！", ""
        open_unit_message 2, 0, 0, 2
        open_unit_message 1, 3005, 1, 2
        show_message @"ちっ　ミスったのか！"
        open_unit_message 1, 30, 0, 1
        show_message @"シュートが…　{急|きゅう}に{失速|しっそく}した…。", "", ""
        open_unit_message 1, 0, 0, 2
        open_unit_message 2, add(3002, 32768), 0, 2
        show_message @"{今|いま}ので…　{良|よ}かったのか？", "", ""
        close_message
    }
    wait 30
    open_unit_message 1, 261, 0, 2
    show_message @"…。"
    open_unit_message 1, 1811, 0, 1
    open_message_with_speakers "？？？？", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"…。"
    close_message
    op_40fd 0
    op_40e7 0
    set &F4, 30
}
function 55, 0x1005
guard 1 {
    if ne(and(G57, 8), 8) {
        open_unit_message 2, add(3006, 32768), 0, 2
        show_message @"なんだ　あの{飛|とび}{鷹|たか}っていうヤツ\nてんでシロートだね。\nこれなら　オレたち{楽勝|らくしょう}かも。", "", "", ""
        open_unit_message 2, 0, 0, 2
        open_unit_message 1, 3002, 0, 2
        show_message @"…くそっ！\nうまくいかねえ。\nいったい　どうしたら。"
        open_unit_message 1, 1, 2, 1
        show_message @"ドンマイだ　{飛鷹|とびたか}！\n{次|つぎ}は{決|き}めていこうぜ！", "", "", ""
        open_unit_message 1, 1, 2, 1
        show_message @"みんなも　いいプレーしてるぞ！\n{最後|さいご}まで{全力|ぜんりょく}でがんばろうぜ！", "", ""
        open_unit_message 1, 2338, 0, 1
        show_message @"おーっ！"
        close_message
    }
    else 1 {
        open_unit_message 1, 30, 0, 2
        show_message @"{響|ひび}{木|き}{監督|かんとく}…。\n{監督|かんとく}がオレたちに{求|もと}めていたこと\nわかった{気|き}がします。", "", "", "", "", "", ""
        open_unit_message 1, 30, 0, 1
        show_message @"キャプテンとして　チームのみんなの\n{能力|のうりょく}を{最大限|さいだいげん}に{引|ひ}き{出|だ}すのが\nオレたちの{役目|やくめ}なんですね。", "", "", "", "", ""
        open_unit_message 1, 2381, 1, 1
        show_message @"なあ　さっきのシュートが\n{急|きゅう}に{失速|しっそく}した{現象|げんしょう}をどう{思|おも}う？\nあれって{飛|とび}{鷹|たか}さんがやったのかな。", "", "", "", "", "", ""
        open_unit_message 1, 2352, 0, 1
        show_message @"まさかあ！\nあいつ　どう{見|み}てもシロートだよ。\nこれなら　オレたち{楽勝|らくしょう}かも。", "", ""
        open_unit_message 1, 3005, 0, 1
        show_message @"どっちだって{関係|かんけい}ねえよ。\nこれは{勝|か}つための{試合|しあい}じゃねえ。\nハデなプレーで{目立|めだ}てばいいのさ。", "", "", "", ""
        open_unit_message 1, 2, 0, 1
        show_message @"おまえは　まだそんなことを！"
        open_unit_message 1, 30, 0, 1
        show_message @"…さあ　{後半戦|こうはんせん}も{気|き}を{抜|ぬ}くなよ。\nオレたちのチームに{負|ま}けは{無|な}い！", "", "", "", "", ""
        open_unit_message 1, 3001, 0, 1
        show_message @"おーっ！"
        close_message
    }
    wait 30
    open_unit_message 1, 1810, 2, 2
    show_message @"みんな　{楽|たの}しそうね。", ""
    open_unit_message 1, 1811, 0, 1
    open_message_with_speakers "？？？？", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    show_message @"……。\n…これが{日本|にっぽん}{代表|だいひょう}{候補|こうほ}とはな…。", "", "", ""
    close_message
    fade_out 0
    op_4067 0
    set &F4, 20
}
function 56, 0x100E
guard or(or(eq(op_4011(1, 0), 3002), eq(op_4011(2, 0), 3002)), or(eq(op_4011(1, 0), add(3002, 32768)), eq(op_4011(2, 0), add(3002, 32768)))), eq(F5, 0) {
    op_2000
    op_3006 0
    fade_in 0
    if ne(and(G57, 8), 8) {
        open_unit_message 2, add(3005, 32768), 0, 2
        show_message @"なんだ　アイツ。\nまるでシロートじゃねえか。"
        close_message
    }
    else 1 {
        open_unit_message 1, 3005, 0, 2
        show_message @"なんだ　アイツ。\nまるでシロートじゃねえか。"
        close_message
    }
    set &F5, 1
}
function 57, 0x1010
guard or(eq(3001, op_4009()), eq(add(3001, 32768), op_4009())), ne(op_400b(), 501), eq(op_40eb(), 0) {
    if ne(and(G57, 8), 8) {
        open_unit_message 2, add(3001, 32768), 1, 2
        show_message @"…！！"
        open_unit_message 2, add(3001, 32768), 0, 1
        show_message @"ご　{豪|ごう}{炎寺|えんじ}さん　パス！\nお{願|ねが}いします！", "", "", ""
        open_unit_message 2, add(10, 32768), 0, 1
        show_message @"{何|なに}！？　…くっ！", ""
        open_unit_message 2, 0, 0, 2
        open_unit_message 1, 1, 10, 2
        show_message @"そうはさせないぞ！\nそのパスは　オレが{止|と}める！", ""
        close_message
        fade_out 1
        op_3006 1
        op_40ad 1, 50, 98
        op_4060 1
    }
    else 1 {
        open_unit_message 1, 3001, 1, 2
        show_message @"…！！"
        open_unit_message 1, 3001, 0, 1
        show_message @"ご　{豪|ごう}{炎寺|えんじ}さん　パス！\nお{願|ねが}いします！", "", "", ""
        open_unit_message 1, 10, 0, 1
        show_message @"{何|なに}！？　…くっ！", ""
        open_unit_message 1, 0, 0, 2
        open_unit_message 2, add(1, 32768), 10, 2
        show_message @"そうはさせないぞ！\nそのパスは　オレが{止|と}める！", ""
        close_message
        fade_out 1
        op_3006 1
        op_4060 add(1, 32768)
    }
    op_3006 0
    fade_in 1
}
function 58, 0x1004 {
    for &F3, 1, 16, 1 {
        op_405b op_406a(1, F3), 0
        op_405b op_406a(2, F3), 0
    }
    op_2012 64
    op_2014
}
