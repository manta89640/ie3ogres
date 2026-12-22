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
    set &F3, 0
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
    set &F4, add(37000000, G21)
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
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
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
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    op_201b
    if and(eq(and(F3, 4096), 4096), not(op_406c())) {
        op_201c
    }
}
function 31, 0x201E {
    op_3070 "■ゴールした"
    set &G12, 1
    set &F4, add(37000000, op_4008())
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    set &G12, 2
    if eq(op_4025(), 1) {
        set &F4, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F4, add(37000000, op_406a(1, 1))
    }
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    op_201b
}
function 32, 0x201F {
    op_3070 "■オウンゴール"
    set &G12, 3
    set &F4, add(37000000, op_4008())
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    set &G12, 4
    if eq(op_4025(), 1) {
        set &F4, add(37000000, op_406a(1, 1))
    }
    else 1 {
        set &F4, add(37000000, op_406a(2, 1))
    }
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    op_201b
}
function 33, 0x2020 {
    op_3070 "■シュートキーパーにとられる"
    set &G12, 5
    set &F4, add(37000000, op_4009())
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    set &G12, 6
    if eq(op_4003(op_4009()), 1) {
        set &F4, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F4, add(37000000, op_406a(1, 1))
    }
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    op_201b
}
function 34, 0x2021 {
    op_3070 "■シュート枠外へ"
    set &G12, 7
    set &F4, add(37000000, op_4009())
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    set &G12, 8
    if eq(op_4003(op_4009()), 1) {
        set &F4, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F4, add(37000000, op_406a(1, 1))
    }
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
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
        set &F4, op_2019(F4)
        call_external 1, F4, 0x2000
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
        set &F4, op_2019(F4)
        call_external 1, F4, 0x2000
    }
    else 1 {
        if not(and(F3, 16)) {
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
            set &F4, op_2019(F4)
            call_external 1, F4, 0x2000
            set &G12, 24
            op_201a 2
            set &F4, op_2019(F4)
            call_external 1, F4, 0x2000
        }
        else 2 {
            set &G12, 17
            op_201a 1
            set &F4, op_2019(F4)
            call_external 1, F4, 0x2000
            set &G12, 18
            op_201a 2
            set &F4, op_2019(F4)
            call_external 1, F4, 0x2000
        }
    }
    else 1 {
        if not(and(F3, 16)) {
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
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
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
    set &F4, op_2019(F4)
    call_external 1, F4, 0x2000
    op_201b
}
function 38, 0x2025 {
    op_3070 "■延長後半終了"
    if and(eq(op_4006(2), op_4006(1)), or(eq(match_end_rule(), 3), eq(match_end_rule(), 4), eq(match_end_rule(), 8))) {
        set &G12, 23
        op_201a 1
        set &F4, op_2019(F4)
        call_external 1, F4, 0x2000
        set &G12, 24
        op_201a 2
        set &F4, op_2019(F4)
        call_external 1, F4, 0x2000
    }
    else 1 {
        if not(and(F3, 16)) {
            op_2013
            op_201d
        }
    }
    op_201b
}
function 39, 0x2026 {
    op_3070 "■延長ＰＫ終了"
    if not(and(F3, 16)) {
        op_2013
        op_201d
    }
    op_201b
}
function 40, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F3, 1)) {
    op_201e
}
function 41, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F3, 2)) {
    op_201f
}
function 42, 0x100C
guard ne(op_400d(), 0), not(and(F3, 4)) {
    op_2020
}
function 43, 0x100D
guard ne(op_400d(), 0), not(and(F3, 4)) {
    op_2020
}
function 44, 0x100C
guard eq(op_400d(), 0), not(and(F3, 8)) {
    op_2021
}
function 45, 0x100D
guard eq(op_400d(), 0), not(and(F3, 8)) {
    op_2021
}
function 46, 0x1005
guard not(and(F3, 32)) {
    op_2022
}
function 47, 0x1006
guard not(and(F3, 64)) {
    op_2023
}
function 48, 0x1007
guard not(and(F3, 128)) {
    op_2024
}
function 49, 0x1008
guard not(and(F3, 256)) {
    op_2025
}
function 50, 0x1029
guard not(and(F3, 256)) {
    op_2026
}
function 51, 0x2027 {
    op_2013
    if not(op_406c()) {
        open_unit_message 1, 1, 9, 2 &
        open_unit_message 2, add(3007, 32768), 0, 2
        show_message @"フハハッ！\n{見|み}たか　われらの{実力|じつりょく}を！\n{日本|にっぽん}{代表|だいひょう}の{座|ざ}は　われらのものだ！", "", "", "", "", ""
        open_unit_message 1, 1, 9, 2
        show_message @"く　くそおっ…！\nこんなところであきらめてたまるか！\nもう{一度|いちど}　チャレンジだ！", ""
        close_message
    }
    else 1 {
        op_201d
    }
}
function 52, 0x1003 {
    op_2008 1, "mpd_m01", 0
    wait -1, 16384
    call_2009 1, 0
    op_307b
    fade_in 1
    open_unit_message 2, add(3007, 32768), 0, 2 &
    open_unit_message 1, 1, 10, 2
    show_message @"{砂木沼|さぎぬま}がミッドフィルダーに？\nあいつ　キーパーか\nフォワードじゃ{無|な}かったのか！", "", ""
    open_unit_message 2, add(3007, 32768), 0, 2
    show_message @"{日本|にっぽん}{代表|だいひょう}の{座|ざ}は{必|かなら}ず{勝|か}ち{取|と}る！\n{行|い}くぞ！", "", "", "", "", "", "", ""
    close_message
    fade_out 1
    wait 10
    set &F3, or(F3, 336)
    set &F1, 10
    op_4067 0
}
function 53, 0x1026
guard eq(F1, 10) {
    op_40e7 1
    op_40fc 1
    wait 20
    op_40fc -1
    open_unit_message 2, add(91, 32768), 0, 2
    show_message @"フッ　もらったぞ！"
    close_message
    op_310e add(91, 32768), 1, -1 &
    op_4116 add(91, 32768), 10
    op_40f7 add(91, 32768), 500
    op_3101 add(91, 32768), op_40f8(2), op_40f9(2), 2
    op_310e add(91, 32768), 0, 0
    play_se 1, 103
    op_4060 add(91, 32768)
    op_40fc 1
    timeline 0 {
        at_frame 0 {
            open_unit_message 1, 1810, 0, 2
            show_message @"…！　{速|はや}い。", ""
            open_unit_message 1, 15, 5, 1
            show_message @"ああっ！　あっという{間|ま}に\nボールをうばわれた！", ""
            open_unit_message 1, 0, 0, 2 &
            open_unit_message 2, add(3007, 32768), 0, 2
            show_message @"{改|あらた}！　そのまま{上|あ}がれ！\n{見|み}せてやるのだ\nわれらの{特訓|とっくん}の{成果|せいか}を！", "", "", "", "", ""
            close_message
        }
        at_frame 0 {
            op_40f6 0
            op_310e add(91, 32768), 1, -1 &
            op_40f7 add(91, 32768), 250
            op_3101 add(91, 32768), 45, 83, 2
            op_310e add(91, 32768), 1, 0
            op_310e add(91, 32768), 0, -1
            op_310d add(91, 32768), 90, 30, 0
        }
        at_frame 0 {
            set &F2, op_401b(1)
            op_4116 F2, 10
            op_310e F2, 1, -1 &
            op_3101 F2, 50, 98, 2
            op_310e F2, 1, 0
            op_310e F2, 1, -1
            op_310d F2, -90, 30, 0
        }
        at_frame 0 {
            op_40fd 0
        }
    }
    fade_out 1
    op_40e7 0
    set &G22, add(91, 32768)
    op_3006 1
    call_external 3, 905206, 0x1001
    set &G22, op_401b(1)
    call_external 3, 905103, 0x1001
    call_external 3, 905101, 0x1001
    op_40e4 2
    op_404e 2, add(op_4006(2), 1)
    op_40c8 add(91, 32768)
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40fa 50, 100, 0, 2
    op_3006 0
    op_40e7 0
    fade_in 1
    open_unit_message 1, 14, 5, 2
    show_message @"そんな！　{今|いま}の{技|わざ}は\nエイリア{学園|がくえん}だったころの\n{砂木沼|さぎぬま}のシュート{技|わざ}ですよ！", "", "", "", "", ""
    open_unit_message 1, 15, 5, 1
    show_message @"しかも{格段|かくだん}にパワーアップしてる…。\nもしかして　{他|ほか}の{選手|せんしゅ}の\n{必殺技|ひっさつわざ}をマスターしているの？", "", "", "", ""
    open_unit_message 1, 1810, 5, 1
    show_message @"マモルくん…。"
    open_unit_message 1, 0, 0, 2 &
    open_unit_message 2, add(3007, 32768), 0, 2
    show_message @"どうだ　イナズマジャパンよ！\n{日本|にっぽん}{代表|だいひょう}の{座|ざ}は　われらが{勝|か}ち{取|と}る！\n{行|い}くぞ！", "", "", "", "", "", ""
    close_message
    fade_in 0
    op_40c3 1, 1
    op_40e5 0
}
function 54, 0x1006
guard 1 {
    if ne(op_4006(1), op_4006(2)) {
        op_2027
    }
    else 1 {
        op_2023
    }
}
function 55, 0x1008
guard 1 {
    if ne(op_4006(1), op_4006(2)) {
        op_2027
    }
    else 1 {
        op_2025
    }
}
function 56, 0x1029
guard 1 {
    op_2027
}
function 57, 0x1004 {
    op_2014
}
