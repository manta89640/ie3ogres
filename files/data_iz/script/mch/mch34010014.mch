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
    set_bgm 0, "E308"
    play_bgm 0, 0 &
    op_3006 1
    call_external 3, 143100, 0x1001
    op_3006 0
    stop_bgm 0, 0, 500
    set &F1, or(F1, 32)
    set &F3, 0
    op_403f add(2476, 32768), 2
    op_4120
    op_4067 0
}
function 51, 0x1026
guard eq(F3, 0) {
    stop_bgm 0, 0, 500 &
    fade_out 1
    op_2008 1, "edn_bg00", 0
    open_unit_message 1, 0, 0, 2
    show_message @"いよいよ　イタリア{代表|だいひょう}との\n{試合|しあい}が{始|はじ}まった。", "", "", ""
    open_unit_message 1, 0, 0, 1
    show_message @"でも　フィディオがとった{行動|こうどう}で\nこの{試合|しあい}は　{影山|かげやま}が{予想|よそう}もしない\n{展開|てんかい}になったんだ！", "", "", "", "", ""
    close_message
    fade_out 1
    call_2009 1, 0
    resume_bgm 0, 0, 500 &
    stop_bgm 0, 0, 500 &
    op_3006 2
    op_3010 "a3m35a", 1
    unlock_movie 47
    op_4060 add(3170, 32768)
    op_40fd 0
    op_3006 0
    resume_bgm 0, 0, 500 &
    load_se_bank 1, "2D_000"
    open_unit_message 2, 1806, 0, 2
    show_message @"このフィディオのプレーは\nまさしく　わたしの{父|ちち}が\n{日本|にっぽん}{代表|だいひょう}だった{頃|ころ}のもの…。", "", "", "", ""
    open_unit_message 2, 1806, 0, 1
    show_message @"わたしが{少年|しょうねん}の{頃|ころ}に\nあこがれていた　{父|ちち}のプレー\nそのものだ…！", "", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 1, 8, 2
    show_message @"なんだ　フィディオたちの{動|うご}きは？\nなんだか　いつもと\n{違|ちが}う{感|かん}じだな。", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"あの{動|うご}き…　まさかフィディオは\n{影山|かげやま}に{父|ちち}のプレーを{見|み}せ\nサッカーへの{愛|あい}を{取|と}り{戻|もど}させようと？", "", "", "", "", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"……フィディオ！\nオレも{協力|きょうりょく}しよう！", ""
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3170, 32768), 1, 2
    show_message @"キドウ？"
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 30, 0, 2
    show_message @"…{自分|じぶん}でも　おろかだと{思|おも}う。\nだが　やはりあの{人|ひと}はオレに\nサッカーの{楽|たの}しさを{教|おし}えてくれた{人|ひと}。", "", "", "", "", "", ""
    open_unit_message 1, 30, 0, 2
    show_message @"やはり　オレにとって{総帥|そうすい}は\n{総帥|そうすい}なんだ…。", "", ""
    play_stream 0, "V0802a01.SAD", 0, 1 &
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3170, 32768), 1, 2, 0, -1
    show_message @"ミスターＫ　{思|おも}い{出|だ}してください！\nサッカーへの{愛|あい}を！", "", "", ""
    play_stream 0, "V0802a02.SAD", 0, 1 &
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 30, 0, 2, 0, -1
    show_message @"{影山|かげやま}…\nあなたはサッカーを…！", ""
    play_stream 0, "V0802a03.SAD", 0, 1 &
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, 1806, 7, 2, 0, -1
    show_message @"…もう　やめろ！\nどういうつもりだ！"
    play_stream 0, "V0802a04.SAD", 0, 1 &
    open_unit_message 2, 1806, 7, 1, 0, -1
    show_message @"わたしは{言|い}ったはずだ…。\nどんなことをしても{勝|か}てと！\nわたしは…　{勝|か}ちたいのだ！", "", "", ""
    play_stream 0, "V0802a05.SAD", 0, 1 &
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 261, 0, 2, 0, -1
    show_message @"…{泣|な}いているのか？\nあの{影山|かげやま}が。", "", ""
    play_stream 0, "V0802a06.SAD", 0, 1 &
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, 1806, 7, 2, 0, -1
    show_message @"フィディオ！\nわたしの{父|ちち}のプレーはもういい。\nおまえは　おまえのプレーをしろ。", ""
    play_stream 0, "V0802a07.SAD", 0, 1 &
    open_unit_message 2, add(3170, 32768), 1, 1, 0, -1
    show_message @"えっ！　ミスターＫ…。"
    play_stream 0, "V0802a08.SAD", 0, 1 &
    open_unit_message 2, 1806, 0, 1, 0, -1
    show_message @"…わたしも　{久|ひさ}しぶりに「サッカー」を\nやってみたくなったのだ。\n{今|いま}から　{勝|か}つための{指示|しじ}を{出|だ}す。", "", "", "", "", ""
    play_stream 0, "V0802a09.SAD", 0, 1 &
    open_unit_message 2, add(3170, 32768), 0, 1, 0, -1
    show_message @"はい！"
    play_stream 0, "V0802a10.SAD", 0, 1 &
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 30, 2, 2, 0, -1
    show_message @"それが　{本当|ほんとう}のあなたなのですね。\n{影山|かげやま}{総帥|そうすい}。", "", "", ""
    play_stream 0, "V0802a11.SAD", 0, 1 &
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, 1806, 0, 2, 0, -1
    show_message @"ふふ…　それでも\nわたしは{勝|か}つぞ　{鬼道|きどう}…。\nただし　{今度|こんど}は{本当|ほんとう}のプレーでな。", "", "", "", ""
    stop_stream 0, 0, 0
    close_message
    op_40e7 0
    set &F3, 20
    op_4067 15
}
function 52, 0x1026
guard eq(F3, 20) {
    open_unit_message 2, 1806, 0, 2
    show_message @"まるで　{長|なが}い{眠|ねむ}りから{覚|さ}めたようだ…。\nわたしのために　{父|ちち}のプレーを\n{再現|さいげん}するとは…。", "", "", "", "", ""
    open_unit_message 2, 1806, 0, 1
    show_message @"{父|ちち}よ…　あなたが{絶望|ぜつぼう}したサッカーは\nまだ{捨|す}てたものでは\n{無|な}いのかも{知|し}れません。", "", "", "", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 261, 0, 2
    show_message @"{影山|かげやま}にかかった　{呪|のろ}いがとけ\nヤツはただ{勝利|しょうり}を{求|もと}める\n「{本当|ほんとう}の{戦士|せんし}」に{戻|もど}った。", "", "", "", "", "", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"これは{手強|てごわ}いぞ。\n{全力|ぜんりょく}でむかえ{撃|う}て　{円堂|えんどう}！　{鬼道|きどう}！", "", "", "", "", ""
    open_unit_message 1, 1, 2, 1
    show_message @"はい！"
    close_message
}
function 53, 0x1005 {
    op_2021
    stop_bgm 0, 0, 500
    fade_out 0
    op_40b3 0
    op_307d
}
function 54, 0x1004 {
    op_2013
}
