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
    set &F6, 0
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
    set &F7, add(37000000, G21)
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
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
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
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    op_201a
    if and(eq(and(F6, 4096), 4096), not(op_406c())) {
        op_201b
    }
}
function 30, 0x201D {
    op_3070 "■ゴールした"
    set &G12, 1
    set &F7, add(37000000, op_4008())
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    set &G12, 2
    if eq(op_4025(), 1) {
        set &F7, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F7, add(37000000, op_406a(1, 1))
    }
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    op_201a
}
function 31, 0x201E {
    op_3070 "■オウンゴール"
    set &G12, 3
    set &F7, add(37000000, op_4008())
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    set &G12, 4
    if eq(op_4025(), 1) {
        set &F7, add(37000000, op_406a(1, 1))
    }
    else 1 {
        set &F7, add(37000000, op_406a(2, 1))
    }
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    op_201a
}
function 32, 0x201F {
    op_3070 "■シュートキーパーにとられる"
    set &G12, 5
    set &F7, add(37000000, op_4009())
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    set &G12, 6
    if eq(op_4003(op_4009()), 1) {
        set &F7, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F7, add(37000000, op_406a(1, 1))
    }
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    op_201a
}
function 33, 0x2020 {
    op_3070 "■シュート枠外へ"
    set &G12, 7
    set &F7, add(37000000, op_4009())
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    set &G12, 8
    if eq(op_4003(op_4009()), 1) {
        set &F7, add(37000000, op_406a(2, 1))
    }
    else 1 {
        set &F7, add(37000000, op_406a(1, 1))
    }
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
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
        set &F7, op_2018(F7)
        call_external 1, F7, 0x2000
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
        set &F7, op_2018(F7)
        call_external 1, F7, 0x2000
    }
    else 1 {
        if not(and(F6, 16)) {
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
            set &F7, op_2018(F7)
            call_external 1, F7, 0x2000
            set &G12, 24
            op_2019 2
            set &F7, op_2018(F7)
            call_external 1, F7, 0x2000
        }
        else 2 {
            set &G12, 17
            op_2019 1
            set &F7, op_2018(F7)
            call_external 1, F7, 0x2000
            set &G12, 18
            op_2019 2
            set &F7, op_2018(F7)
            call_external 1, F7, 0x2000
        }
    }
    else 1 {
        if not(and(F6, 16)) {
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
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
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
    set &F7, op_2018(F7)
    call_external 1, F7, 0x2000
    op_201a
}
function 37, 0x2024 {
    op_3070 "■延長後半終了"
    if and(eq(op_4006(2), op_4006(1)), or(eq(match_end_rule(), 3), eq(match_end_rule(), 4), eq(match_end_rule(), 8))) {
        set &G12, 23
        op_2019 1
        set &F7, op_2018(F7)
        call_external 1, F7, 0x2000
        set &G12, 24
        op_2019 2
        set &F7, op_2018(F7)
        call_external 1, F7, 0x2000
    }
    else 1 {
        if not(and(F6, 16)) {
            op_2012
            op_201c
        }
    }
    op_201a
}
function 38, 0x2025 {
    op_3070 "■延長ＰＫ終了"
    if not(and(F6, 16)) {
        op_2012
        op_201c
    }
    op_201a
}
function 39, 0x100B
guard eq(op_4003(op_4008()), op_4025()), not(and(F6, 1)) {
    op_201d
}
function 40, 0x100B
guard ne(op_4003(op_4008()), op_4025()), not(and(F6, 2)) {
    op_201e
}
function 41, 0x100C
guard ne(op_400d(), 0), not(and(F6, 4)) {
    op_201f
}
function 42, 0x100D
guard ne(op_400d(), 0), not(and(F6, 4)) {
    op_201f
}
function 43, 0x100C
guard eq(op_400d(), 0), not(and(F6, 8)) {
    op_2020
}
function 44, 0x100D
guard eq(op_400d(), 0), not(and(F6, 8)) {
    op_2020
}
function 45, 0x1005
guard not(and(F6, 32)) {
    op_2021
}
function 46, 0x1006
guard not(and(F6, 64)) {
    op_2022
}
function 47, 0x1007
guard not(and(F6, 128)) {
    op_2023
}
function 48, 0x1008
guard not(and(F6, 256)) {
    op_2024
}
function 49, 0x1029
guard not(and(F6, 256)) {
    op_2025
}
function 50, 0x2026 {
    open_unit_message 1, 3001, 0, 2
    show_message @"うおおおぉーー！"
    close_message
    adjust_tp_percent 3001, 100, 1
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{虎丸|とらまる}の{力|ちから}がみなぎる…！\nＴＰが{全|ぜん}{回復|かいふく}した！", "", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
}
function 51, 0x2027 {
    stop_bgm 0, 0, 500
    op_3006 2
    op_3010 "a3m18a", 1
    unlock_movie 28
    op_3006 1
    set &G22, op_401b(2)
    call_external 3, 905105, 0x1001
    call_external 3, 905101, 0x1001
    op_3006 0
    resume_bgm 0, 0, 500 &
    op_40e4 1
    op_404e 1, add(op_4006(1), 1)
    if eq(F5, 1) {
        op_40c8 3001, 2, 30
    }
    else 1
    if eq(F5, 2) {
        op_40c8 3001, 4, 15
    }
    else 1 {
        op_40c8 3001
    }
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40e7 1
    op_40fa 50, 0, 0, 2
    op_40e7 0
    fade_in 0
    open_unit_message 1, 3001, 0, 2
    show_message @"やったあ！！\nついに{決|き}まりましたよ！\n{豪炎寺|ごうえんじ}さん！", "", ""
    open_unit_message 1, 10, 2, 1
    show_message @"{油断|ゆだん}するな　{虎丸|とらまる}！\n{試合|しあい}はまだ{終|お}わっていない！", "", "", "", ""
    open_unit_message 1, 3001, 0, 1
    show_message @"はい！"
    close_message
    set_bgm_gain 500
    fade_out 1
    op_40fd 1, op_4103(10), op_4104(10)
    op_40e7 0
    load_sprite 1, "edn_bg00"
    sprite_fullscreen 1
    op_300d 1, 60
    show_sprite 1, 1
    op_306a 1, 1.0, 0.39990234375, 1
    fade_in 1
    open_unit_message 1, 1815, 0, 2
    show_message @"{母|かあ}さん　…{修也|しゅうや}がうらやましいよ。\nあの{子|こ}は　あの{子|こ}のフィールドで\n{生|い}きている。", "", "", "", "", ""
    open_unit_message 1, 1815, 0, 1
    show_message @"わたしは３０{年間|ねんかん}\n{医者|いしゃ}をやってきたが　{本当|ほんとう}に\n「{生|い}きて」いたと{言|い}えるのだろうか？", "", "", "", "", ""
    open_unit_message 1, 1815, 0, 1
    show_message @"キミは　よく{言|い}ってたな。\nあの{子|こ}をいつか　わたしのような\n{立派|りっぱ}な{医者|いしゃ}にしたいと。", "", "", "", ""
    open_unit_message 1, 1815, 0, 1
    show_message @"しかしな　いくらキミの{望|のぞ}みとはいえ\nわたしにはあいつから「{生|い}きる{場所|ばしょ}」を\nうばうことなど　できないよ。", "", "", ""
    open_unit_message 1, 1815, 0, 1
    show_message @"あいつの{道|みち}は\nあいつ{自身|じしん}が{決|き}めるべきだ。", "", "", ""
    open_unit_message 1, 1815, 0, 1
    show_message @"いいだろう　{母|かあ}さん…。\nもう　あいつの{好|す}きにさせてやろう。", "", ""
    close_message
    fade_out 1
    op_40fd 0
    op_306a 1, 0.39990234375, 1.0, 30
    free_sprite 1
    set_bgm_gain 1000
}
function 52, 0x2028 {
    if op_406c() {
        stop_bgm 0, 0, 500
    }
    else 1 {
        op_201c
    }
}
function 53, 0x1003 {
    op_2008 1, "mpd_m01", 0
    wait -1, 16384
    call_2009 1, 0
    op_307b
    fade_in 1
    open_unit_message 2, add(3069, 32768), 0, 2
    show_message @"おいおい！　なんで{円堂|えんどう}が\nベンチにいるんだよ！？", ""
    open_unit_message 2, add(3067, 32768), 0, 1
    show_message @"この{大切|たいせつ}な{試合|しあい}に　キャプテンの\n{円堂|えんどう}くんを{出|だ}さないなんて…。\n{何|なに}を{考|かんが}えているんだ。", "", "", "", "", "", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 1, 8, 2
    show_message @"…{今|いま}のままではイナズマジャパンは\n{絶対|ぜったい}に{勝|か}てない…？", "", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"それに　オレがキャプテン{失格|しっかく}って\nどういうことなんだ…！？", ""
    close_message
    fade_out 1
    op_409a add(3067, 32768), 314, add(3069, 32768), add(3071, 32768)
    set &F6, or(F6, 4592)
    set &F1, 0
    set &F2, 0
    op_4113 -1
    op_4067 0
}
function 54, 0x1026
guard eq(F1, 0) {
    open_unit_message 2, add(3067, 32768), 0, 2
    show_message @"フフ　それじゃ{行|い}くよ！", ""
    close_message
    fade_out 1
    op_40e7 1
    op_40fc 1
    set &F3, op_400e(op_401c(), 0, 1)
    set &F4, op_401c()
    op_3070 "★nearUnit = %d", F3
    op_3070 "★dribbleUnit = %d", F4
    op_4060 F3
    op_4060 F4
    op_40f7 add(3067, 32768), 500
    op_40f6 0
    op_40fd 0
    fade_in 1
    op_310e add(3067, 32768), 1, -1 &
    op_3101 add(3067, 32768), op_40f8(2), op_40f9(2), 2
    op_310e add(3067, 32768), 0, 1
    play_se 1, 103
    op_4060 add(3067, 32768)
    wait 20
    timeline 0 {
        at_frame 0 {
            op_3102 add(3067, 32768), add(3070, 32768), 1
        }
        at_frame 0 {
            op_40fd 0
        }
    }
    wait 20
    open_unit_message 1, 12, 0, 2
    show_message @"さすがはファイアードラゴンです。\nまったくスキがありません！"
    close_message
    fade_out 1
    op_40ad 2338, 50, 50
    op_40ad add(3067, 32768), 60, 60
    op_310d 2338, 270, 30
    fade_in 1
    timeline 0 {
        at_frame 0 {
            op_310e add(3070, 32768), 1, -1 &
            op_3101 add(3070, 32768), 50, 35, 2
            op_310e add(3070, 32768), 0, 1
            op_310d add(3070, 32768), 90, 30
        }
        at_frame 0 {
            op_310e 2338, 1, -1 &
            op_3101 2338, 50, 40, 2
            op_310e 2338, 0, 1
            op_310d 2338, 270, 30
        }
    }
    open_unit_message 1, 2338, 0, 2
    show_message @"ここはボクが！\nこれ{以上|いじょう}は　{行|い}かせないよ！！", "", ""
    close_message
    fade_out 0
    op_40e7 0
    op_40fc -1
    stop_bgm 0, 0, 500 &
    op_3006 2
    op_3010 "a3m20a", 1
    unlock_movie 26
    op_3006 1
    op_40e7 1
    op_40fc 1
    op_4060 2338
    op_40ad add(3069, 32768), 60, 35
    op_310d add(3069, 32768), 125, 30
    op_40fd 0, 0, 0, 1
    op_3006 0
    resume_bgm 0, 0, 500 &
    fade_in 0
    open_unit_message 2, add(3069, 32768), 0, 2
    show_message @"なにぃぃぃっ！？"
    open_unit_message 1, 1, 2, 2
    show_message @"すげえぜ　{吹雪|ふぶき}！！\nいつの{間|ま}に　あんな{技|わざ}を\n{完成|かんせい}させていたんだ！？", "", "", "", ""
    close_message
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{吹雪|ふぶき}が{必殺技|ひっさつわざ}\n「スノーエンジェル」を\n{使|つか}えるようになった！", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
    fade_out 1
    op_40ad 2338, 50, 45
    op_40ad add(3067, 32768), 40, 40
    op_40ad add(3069, 32768), 60, 40
    op_40ad add(3070, 32768), 50, 35
    timeline 0 {
        at_frame 0 {
            op_310d 2338, 270, 30
        }
        at_frame 0 {
            op_310d add(3067, 32768), 45, 30
        }
        at_frame 0 {
            op_310d add(3069, 32768), 135, 30
        }
        at_frame 0 {
            op_310d add(3070, 32768), 90, 30
        }
    }
    op_40fd 1, 0, -50, 1
    op_411d 1, 0
    fade_in 1
    open_unit_message 2, add(3070, 32768), 0, 2
    show_message @"なるほど　よくわかりました。\nイナズマジャパンの{実力|じつりょく}は。\n…では　{始|はじ}めましょうか。", "", ""
    open_unit_message 2, add(3067, 32768), 0, 1
    show_message @"やるんだね「{完全|かんぜん}なる{戦術|せんじゅつ}」を。", "", ""
    open_unit_message 2, add(3070, 32768), 0, 1
    show_message @"{龍|りゅう}の{雄|お}たけびを{聞|き}け！\n「パーフェクトゾーンプレス」！", "", "", ""
    close_message
    fade_out 1
    op_309e 2, 5
    call_external 3, op_40ef(5), 0x1001
    op_309f
    op_40e7 1
    op_40fc 1
    op_310f -2, 20.0, 30 &
    op_310d -2, 810, 30
    wait 30
    op_40fd 1, op_4103(2338), op_4104(2338)
    fade_in 1
    open_unit_message 1, 2338, 9, 2
    show_message @"…！\nうわああっ！"
    open_unit_message 1, 1, 10, 1
    show_message @"{吹雪|ふぶき}！　{大丈夫|だいじょうぶ}か！！", "", ""
    open_unit_message 1, 2338, 9, 1
    show_message @"う…　うう…。"
    open_unit_message 1, 30, 0, 2
    show_message @"なんだこれは！？"
    open_unit_message 2, add(3071, 32768), 0, 2
    show_message @"あわれだな…。\nだが　{正常|せいじょう}な{思考|しこう}ができなくても\nムリは{無|な}い。", "", "", ""
    open_unit_message 2, add(3069, 32768), 0, 1
    show_message @"{徹底|てってい}したプレッシングによって\n{相手|あいて}の{動|うご}きを{封|ふう}じ\n{恐怖|きょうふ}によって{精神|せいしん}を{支配|しはい}する…。", "", "", "", "", "", "", ""
    open_unit_message 2, add(3070, 32768), 0, 2
    show_message @"これこそが　ファイアードラゴンの\n「{必殺|ひっさつ}タクティクス」！\n「パーフェクトゾーンプレス」です！", ""
    close_message
    wait 30
    load_se_bank 1, "2D_000"
    play_se 1, 129
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{吹雪|ふぶき}のＧＰが\n{少|すこ}し{減|へ}ってしまった。", "", "", ""
    close_message
    fade_out 1
    op_406b -1, 0
    op_406b -2, 0
    op_4116 add(3067, 32768), 10
    op_4116 add(3069, 32768), 10
    op_4116 add(3071, 32768), 10
    op_4116 add(3070, 32768), 10
    op_40ad add(3067, 32768), 50, 40
    op_40ad add(3069, 32768), 60, 40
    op_40ad add(3071, 32768), 40, 40
    op_40ad add(3070, 32768), 50, 30
    op_40ad 2338, 65, 60
    op_40ad op_406a(1, 1), 50, 98
    op_310d op_406a(1, 1), 270, 30, 0
    timeline 0 {
        at_frame 0 {
            op_310d add(3067, 32768), 90, 30
        }
        at_frame 0 {
            op_310d add(3069, 32768), 90, 30
        }
        at_frame 0 {
            op_310d add(3071, 32768), 90, 30
        }
        at_frame 0 {
            op_310d add(3070, 32768), 90, 30
        }
    }
    op_4060 add(3067, 32768)
    op_40fd 0
    fade_in 1
    open_unit_message 2, add(3070, 32768), 0, 2
    show_message @"{龍|りゅう}は{今|いま}　{牙|きば}をむいて{飛|と}び{立|た}つ！\nさらなる{戦術|せんじゅつ}を\n{見|み}せてあげましょう！", "", "", "", "", "", "", ""
    close_message
    op_40f7 add(3067, 32768), 400
    op_40f7 add(3069, 32768), 400
    op_40f7 add(3071, 32768), 400
    timeline 0 {
        at_frame 0 {
            op_310e add(3067, 32768), 1, -1 &
            op_3101 add(3067, 32768), 50, 83, 2
            op_310e add(3067, 32768), 0, 1
        }
        at_frame 0 {
            op_310e add(3069, 32768), 1, -1 &
            op_3101 add(3069, 32768), 60, 80, 2
            op_310e add(3069, 32768), 0, 1
        }
        at_frame 0 {
            op_310e add(3071, 32768), 1, -1 &
            op_3101 add(3071, 32768), 40, 80, 2
            op_310e add(3071, 32768), 0, 1
        }
        at_frame 0 {
            op_40fd 0
        }
    }
    open_unit_message 2, add(3069, 32768), 0, 2
    show_message @"{見|み}せてやるぜ！\n{龍|りゅう}の{怒|いか}りを…　{灼熱|しゃくねつ}の{炎|ほのお}を！！", "", "", "", "", ""
    open_unit_message 2, add(3071, 32768), 0, 1
    show_message @"キミたちに{絶望|ぜつぼう}を{与|あた}えよう！\n「カオスブレイク」ッ！！！", "", ""
    close_message
    fade_out 1
    set &G22, op_406a(1, 1)
    op_3006 1
    call_external 3, 900401, 0x1001
    call_external 3, 905104, 0x1001
    call_external 3, 905101, 0x1001
    op_40e4 2
    op_404e 2, add(op_4006(2), 1)
    op_40c8 add(3067, 32768)
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40fa 50, 100, 0, 2
    op_3006 0
    fade_in 1
    open_unit_message 1, 14, 1, 2
    show_message @"あの３{人|にん}が{協力|きょうりょく}して\n{必殺技|ひっさつわざ}を{放|はな}つなんて…！？\nあんなの　{止|と}められるはず{無|な}い…！", "", "", "", "", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"くっ！\nこのままじゃ…。"
    close_message
    fade_out 1
    op_4059 2338, 184
    adjust_stamina_percent 2338, -30, 1
    op_4067 0
    op_40cd 2338, 0
    op_411c 2338, 0
    set &F1, 10
    op_40e7 0
    op_40c3 1, 1
}
function 55, 0x1026
guard eq(F1, 10) {
    op_40e7 1
    fade_out 1
    set &F3, op_400f(2, 1)
    set &F4, op_400f(0, 1)
    op_3070 "★nearUnit = %d", F3
    op_3070 "★dribbleUnit = %d", F4
    op_4060 F3
    op_4060 F4
    op_40fd 0
    wait 30
    fade_in 1
    op_40fc 1
    op_40fd 1, op_4103(add(3070, 32768)), op_4104(add(3070, 32768))
    open_unit_message 2, add(3070, 32768), 0, 2
    show_message @"まだまだ　{行|い}きますよ！\n「パーフェクトゾーンプレス」です！", ""
    open_unit_message 2, 0, 0, 2 &
    open_unit_message 1, 3001, 5, 2
    show_message @"くそおっ！\nこれじゃ　オレたちの{必殺技|ひっさつわざ}も\n{使|つか}えないじゃないですか！", "", ""
    timeline 0 {
        at_frame 0 {
            op_40fd 1, op_4103(30), op_4104(30)
        }
        at_frame 0 {
            open_unit_message 1, 30, 0, 1
            show_message @"…！　{必殺技|ひっさつわざ}！？", ""
            close_message
        }
    }
    load_se_bank 1, "2D_404"
    stop_bgm 0, 0, 500 &
    play_se 1, 4 &
    fade_out 34 &
    fade_out 33
    load_sprite 0, "edn_bg02"
    set_sprite_pos 0, 0, 0
    show_sprite 0, 1
    fade_in 33, 15
    wait 30
    open_unit_message 1, 1811, 0, 2
    show_message @"{必殺技|ひっさつわざ}の{特訓|とっくん}は{必要|ひつよう}{無|な}い。", "", "", "", ""
    close_message
    play_se 1, 2 &
    fade_out 33
    free_sprite 0
    wait 30
    resume_bgm 0, 0, 1000 &
    fade_in 34 &
    fade_in 33
    load_se_bank 1, "2D_000"
    open_unit_message 1, 30, 0, 2
    show_message @"そうか　あの{言葉|ことば}は\nパーフェクトゾーンプレスがあるから\n{必殺技|ひっさつわざ}を{使|つか}うことができない。", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"だから　{必殺技|ひっさつわざ}に{頼|たよ}る{練習|れんしゅう}を\nする{必要|ひつよう}が{無|な}い…。\nそういう{意味|いみ}だったのか。", "", "", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"そろそろ　{練習|れんしゅう}の{成果|せいか}を\n{見|み}せてくれないか。", "", "", ""
    open_unit_message 1, 30, 0, 1
    show_message @"みんな　{泥|どろ}のフィールドを{思|おも}い{出|だ}せ！\n{下|した}を{泥|どろ}だと{思|おも}って\nコントロールするんだ！", "", "", "", "", "", ""
    open_unit_message 1, 1, 2, 2
    show_message @"そうか！　{泥|どろ}のフィールドみたいに\nボールが{地面|じめん}に{落|お}ちないよう\nパス{回|まわ}しをするんだな！　", "", "", "", ""
    open_unit_message 1, 12, 0, 1
    show_message @"でも　あの{包囲|ほうい}{網|もう}じゃ{動|うご}けません！\nボールを{取|と}りにいくなんてムリですよ！", "", "", "", ""
    timeline 0 {
        at_frame 0 {
            op_40fd 1, op_4103(3006), op_4104(3006)
        }
        at_frame 0 {
            open_unit_message 1, 3006, 1, 1
            show_message @"ここはオレが…！\nオレが　パーフェクトゾーンプレスを\n{破|やぶ}るんだ！", ""
            open_unit_message 1, 0, 0, 2 &
            open_unit_message 2, add(3069, 32768), 0, 2
            show_message @"ヘッ　そうはさせるかよ\nセカンドランク！"
            open_unit_message 2, 0, 0, 2 &
            open_unit_message 1, 3006, 1, 2
            show_message @"…！　オレは…\nもう　セカンドランクじゃ{無|な}い！\nうおおおおお！", ""
            close_message
            fade_out 1
            op_40e7 1
            op_40fc 1
        }
    }
    op_4060 3006
    op_309e 1, 1
    call_external 3, op_40ef(1), 0x1001
    op_309f
    op_40e7 1
    op_40fc 1
    op_3076
    op_310f -1, 20.0, 30 &
    op_310d -1, 630, 30
    wait 30
    op_40fd 1, op_4103(add(3071, 32768)), op_4104(add(3071, 32768))
    load_se_bank 1, "2D_000"
    fade_in 1
    open_unit_message 2, add(3071, 32768), 0, 2
    show_message @"パーフェクトゾーンプレスが\n{破|やぶ}られただと！？\nセカンドランクごときに…　バカな！", ""
    close_message
    fade_out 1
    op_40fd 1, op_4103(3006), op_4104(3006)
    wait 40
    fade_in 1
    open_unit_message 1, 3006, 0, 2
    show_message @"は　はは…　やった。\nあとは　まかせるよ。"
    open_unit_message 1, 3006, 9, 2
    show_message @"これでボールがつながったね。\nぐっ！"
    open_unit_message 1, 15, 5, 2
    show_message @"もしかして　{今|いま}ので{足|あし}を！？\n{今|いま}までも　{特訓|とっくん}でムリしていたぶん\nツケがきてしまったんだわ…。", "", "", "", ""
    close_message
    wait 20
    load_se_bank 1, "2D_000"
    play_se 1, 129
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{緑川|みどりかわ}のＧＰが\n{少|すこ}し{減|へ}ってしまった。", "", "", ""
    close_message
    wait 20
    open_unit_message 2, add(3070, 32768), 0, 2
    show_message @"まさか　パーフェクトゾーンプレスを\n{破|やぶ}るとは…　{気|き}に{入|い}りましたよ\nイナズマジャパン。", "", "", ""
    close_message
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{必殺|ひっさつ}タクティクス\n「ルート・オブ・スカイ」を\n{覚|おぼ}えた！", "", ""
    close_message
    fade_out 1
    op_4116 2, 10
    op_4116 3, 10
    op_40ad 2, 25, 35
    op_40ad 3, 75, 35
    op_40fd 1, op_4103(op_401c()), op_4104(op_401c())
    wait 40
    fade_in 1
    load_se_bank 1, "2D_000"
    open_unit_message 1, 30, 0, 2
    show_message @"これはボールを{地面|じめん}に{落|お}とさないよう\n{次々|つぎつぎ}にパスを{回|まわ}す\n{必殺|ひっさつ}タクティクスだ！", "", "", "", "", ""
    open_unit_message 1, 30, 0, 2
    show_message @"これで「パーフェクトゾーンプレス」も\n{恐|おそ}れることは{無|な}い！\nさあみんな　{攻|せ}めて{行|い}くぞ！", "", "", "", ""
    close_message
    if ne(op_401c(), 2) {
        timeline 0 {
            at_frame 0 {
                set &F4, op_401c()
                op_3070 "★%d", F4
                op_3102 F4, 2, 1
            }
            at_frame 0 {
                op_40fd 0
            }
        }
    }
    wait 20
    op_40f7 2, 350
    op_40f7 3, 350
    op_40fd 0
    open_unit_message 1, 2, 0, 2
    show_message @"このチャンス…\n{必|かなら}ず　ゴールしてみせるっ！\n{行|い}くぞ！　{壁山|かべやま}っ！！", "", "", ""
    open_unit_message 1, 3, 0, 1
    show_message @"は　はいッス！！"
    close_message
    timeline 0 {
        at_frame 0 {
            op_40fd 0
        }
        at_frame 0 {
            op_310e 2, 1, -1 &
            op_3101 2, 45, 15, 2
            op_310e 2, 0, 1
            op_310d 2, 270, 30
        }
        at_frame 0 {
            op_310e 3, 1, -1 &
            op_3101 3, 55, 15, 2
            op_310e 3, 0, 1
            op_310d 3, 270, 30
        }
    }
    fade_out 0
    op_40e7 0
    op_40fc -1
    stop_bgm 0, 0, 500 &
    op_3006 2
    op_3010 "a3m19a", 1
    unlock_movie 27
    op_3006 1
    set &G22, op_401b(2)
    call_external 3, 905103, 0x1001
    call_external 3, 905101, 0x1001
    op_40e7 1
    op_40fc 1
    op_40e4 1
    op_404e 1, add(op_4006(1), 1)
    op_40c8 2
    load_goal_scoreboard
    update_goal_scoreboard
    release_goal_scoreboard
    op_40fa 50, 0, 0, 2
    op_3006 0
    resume_bgm 0, 0, 500 &
    fade_in 0
    open_unit_message 1, 2404, 0, 2
    show_message @"お　おいおい！\n{今|いま}のって　オレと{壁山|かべやま}が\n{特訓|とっくん}をしていた{技|わざ}じゃんか！", "", "", "", ""
    open_unit_message 1, 2404, 2, 1
    show_message @"…ま　いっか！\nシュートが{決|き}まったんだしな！\nタツマキおとしは　おまえらのもんだ！", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"…。"
    open_unit_message 1, 1, 2, 1
    show_message @"これで{思|おも}いっきり\nオレたちのサッカーができるな！\nがんばってくれ　みんな…！", ""
    close_message
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{風丸|かぜまる}が{必殺技|ひっさつわざ}\n「タツマキおとし」を\n{使|つか}えるようになった！", "", "", ""
    close_message
    load_se_bank 1, "2D_000"
    fade_out 1
    adjust_stamina_percent 3006, -30, 1
    op_404b 881
    op_4059 2, 236
    op_40cd 3006, 0
    op_40cd 2, 0
    op_40cd 3, 0
    op_4116 2, 0
    op_4116 3, 0
    set &F1, 15
    op_40e7 0
    op_40fd 0
    op_40c3 2, 1
}
function 56, 0x1005
guard 1 {
    op_30a0
    open_unit_message 1, 1, 2, 2
    show_message @"みんな！　いい{調子|ちょうし}だぞ。\n{後半|こうはん}もガンガン{攻|せ}めて{行|い}こうぜ！", "", "", "", ""
    open_unit_message 1, 2381, 1, 1
    show_message @"……{円堂|えんどう}さん。", ""
    open_unit_message 1, 2352, 0, 1
    show_message @"…そんなかんたんに{言|い}うなよ。\nあいつら　マジで{強|つよ}い。\nついていくのがやっとだよ…。", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"みんな…。"
    open_unit_message 1, 3001, 5, 1
    show_message @"{豪炎寺|ごうえんじ}さん…　オレたちの{必殺技|ひっさつわざ}\nちゃんと{完成|かんせい}するんでしょうか？", "", "", ""
    open_unit_message 1, 10, 0, 1
    show_message @"まだ…　{時間|じかん}はある。\n{最後|さいご}までは　まだ…。", "", ""
    close_message
    wait 45
    play_stream 0, "V0404a01.SAD", 0, 1 &
    open_unit_message 1, 1811, 0, 2, 0, -1
    show_message @"{行|い}けるな　{不動|ふどう}。", "", ""
    play_stream 0, "V0404a02.SAD", 0, 1 &
    open_unit_message 1, 30, 0, 1, 0, -1
    show_message @"なっ！？　{不動|ふどう}が！？", ""
    play_stream 0, "V0404a03.SAD", 0, 1 &
    open_unit_message 1, 3005, 0, 1, 0, -1
    show_message @"へえ　やっとですか。"
    play_stream 0, "V0404a04.SAD", 0, 1 &
    open_unit_message 1, 30, 0, 1, 0, -1
    show_message @"{待|ま}ってください！\n{不動|ふどう}は　まだチームに\n{解|と}けこんでいません！", "", "", ""
    play_stream 0, "V0404a05.SAD", 0, 1 &
    open_unit_message 1, 30, 0, 1, 0, -1
    show_message @"{今|いま}までの{練習|れんしゅう}だって\n{足並|あしな}みをそろえてこなかった。\nなぜ{今|いま}　{不動|ふどう}を{出|だ}すんですか！？", "", "", "", "", "", ""
    play_stream 0, "V0404a06.SAD", 0, 1 &
    open_unit_message 1, 1811, 0, 1, 0, -1
    show_message @"{敵|てき}は{不動|ふどう}を{知|し}らない。\n{言|い}うなれば…　{不動|ふどう}はジョーカーだ。", "", "", "", "", ""
    play_stream 0, "V0404a06b.SAD", 0, 1 &
    open_unit_message 1, 30, 0, 1, 0, -1
    show_message @"ジョーカー？"
    play_stream 0, "V0404a07.SAD", 0, 1 &
    open_unit_message 1, 3005, 0, 1, 0, -1
    show_message @"ジョーカーですか。\nそいつはいいや。"
    play_stream 0, "V0404a08.SAD", 0, 1 &
    open_unit_message 1, 2, 0, 1, 0, -1
    show_message @"そうか…　{今|いま}まで{試合|しあい}に\n{出|で}ていない{不動|ふどう}は\nきっと{韓国|かんこく}にもデータが{無|な}いはず。", "", "", "", "", "", ""
    play_stream 0, "V0404a09.SAD", 0, 1 &
    open_unit_message 1, 1, 2, 1, 0, -1
    show_message @"ああ　{流|なが}れをこっちに\n{戻|もど}せるかもしれない！\n…だろ　{鬼道|きどう}？", "", "", ""
    play_stream 0, "V0404a10.SAD", 0, 1 &
    open_unit_message 1, 30, 0, 1, 0, -1
    show_message @"{円堂|えんどう}…。", ""
    play_stream 0, "V0404a11.SAD", 0, 1 &
    open_unit_message 1, 3005, 0, 1, 0, -1
    show_message @"いいこと{言|い}うねぇ　キャプテン。", ""
    stop_stream 0, 0, 0
    close_message
    wait 45
    play_stream 0, "V0404a12.SAD", 0, 1 &
    open_unit_message 1, 3005, 1, 2, 0, -1
    show_message @"{強|つよ}いものは　{弱|よわ}いものを\n{食|く}らって{生|い}きる。\nそれが{自然界|しぜんかい}のオキテだ。", "", "", "", "", ""
    play_stream 0, "V0404a13.SAD", 0, 1 &
    open_unit_message 1, 30, 0, 1, 0, -1
    show_message @"くっ！"
    stop_stream 0, 0, 0
    close_message
    fade_out 1
    op_40d7 3005, 0
    op_412c 1
    if or(and(ne(party_status(3005), 1), ne(party_status(3005), 0)), and(ne(party_status(10), 1), ne(party_status(10), 0)), and(ne(party_status(3001), 1), ne(party_status(3001), 0)), and(ne(party_status(3002), 1), ne(party_status(3002), 0))) {
        op_3070 "■ポジション強制コマンド 2009/7/14版"
        while 1 {
            fade_out 1
            wait 90
            op_2008 1, "edn_bg00", 0
            open_unit_message 1, 0, 0, 2
            show_message @"{不動|ふどう}を　フィールドに{入|い}れてください。", "", ""
            open_unit_message 1, 0, 0, 2
            show_message @"{豪炎寺|ごうえんじ}　{虎丸|とらまる}　{飛鷹|とびたか}　は\nベンチにいる{場合|ばあい}は\nフィールドに{入|い}れてください。", "", "", "", "", ""
            close_message
            fade_out 1
            call_2009 1, 0
            op_307e 25
            if and(and(eq(party_status(3005), 1), eq(party_status(10), 1)), and(eq(party_status(3001), 1), eq(party_status(3002), 1))) {
                break 4
            }
        }
    }
    op_40cd 3005, 1
    op_40cd 10, 1
    op_40cd 3001, 1
    op_40cd 3002, 1
    if and(eq(op_4072(3005), 1), ne(party_status(3005), 0)) {
        op_3070 "■ポジション強制コマンド 2009/7/14版"
        while 1 {
            fade_out 1
            wait 90
            op_2008 1, "edn_bg00", 0
            set_text_speed 4
            open_unit_message 1, 1811, 0, 2
            show_message @"…おい　{不動|ふどう}。\nおまえは　キーパー{以外|いがい}で\n{出場|しゅつじょう}するんだ。", "", "", ""
            close_message
            fade_out 1
            call_2009 1, 0
            op_307e 25
            if ne(op_4072(3005), 1) {
                break 4
            }
        }
    }
    op_411c 3005, 1
    op_4067 0
    set &F1, 20
    op_406b -1, 0
    op_406b -2, 0
    op_40e7 1
    op_40fc -1
    fade_in 1
    wait 30
    timeline 0 {
        at_frame 0 {
            op_310f -2, 20.0, 30 &
            op_310d -2, 810, 30
        }
        at_frame 0 {
            op_310f -1, 20.0, 30 &
            op_310d -1, 810, 30
        }
    }
    wait 30
    fade_out 1
    op_40e7 0
}
function 57, 0x1026
guard eq(F1, 20) {
    fade_out 1
    op_2008 1, "edn_bg00", 0
    set_text_speed 1
    open_message_window 5, 1, 0, 0, 0, 0
    show_message @"いよいよ{後半|こうはん}{戦|せん}だ。\nオレが　キャプテン{失格|しっかく}な{理由|りゆう}…。\nヒントは　この{試合|しあい}にあるんだろうか？", "", "", "", "", ""
    close_message
    fade_out 1
    call_2009 1, 0
    fade_in 1
    op_412c 0
    open_unit_message 1, 2338, 0, 2
    show_message @"…{不動|ふどう}くん　たしかにいい{動|うご}きだね。\n{敵|てき}も　どうあつかったらいいか\nわからないみたいだ。", "", "", ""
    open_unit_message 1, 3006, 1, 1
    show_message @"もしかして　{久遠|くどう}{監督|かんとく}は{不動|ふどう}を\nジョーカーにするために　これまで\n{一度|いちど}も{試合|しあい}に{出|だ}さなかったのかな？", "", "", "", "", "", ""
    open_unit_message 1, 3006, 1, 1
    show_message @"この{韓国戦|かんこくせん}が{重要|じゅうよう}だと{判断|はんだん}して\nこんな{徹底|てってい}した{戦術|せんじゅつ}を{使|つか}ってくるなんて\nやっぱりすごいよ　この{監督|かんとく}…。", "", "", "", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"…。"
    close_message
    wait 30
    open_unit_message 1, 261, 0, 2
    show_message @"{強|つよ}い{想|おも}いをもった{者|もの}は{強|つよ}くなれる。\nたとえそれが{正|ただ}しき{方向|ほうこう}で\n{無|な}かろうとな。", "", "", "", "", "", "", ""
    open_unit_message 1, 1, 10, 1
    show_message @"{響木|ひびき}{監督|かんとく}！？", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"{不動|ふどう}が　あれほどまでに「{力|ちから}」を\n{得|え}ようとするのには{理由|りゆう}がある…。", "", "", "", ""
    close_message
    set_bgm_gain 500
    fade_out 1
    load_sprite 0, "edn_bg00"
    load_sprite 1, "c3t0405"
    sprite_fullscreen 0
    sprite_fullscreen 1
    op_300d 0, 200
    op_300d 1, 60
    show_sprite 0, 1
    show_sprite 1, 1
    op_306a 0, 1.0, 1.0, 1
    op_306a 1, 0.0, 0.39990234375, 1
    fade_in 1
    wait 60
    open_unit_message 1, 261, 0, 2
    show_message @"{不動|ふどう}は　もともと\nふつうのサラリーマンの{家庭|かてい}に\n{育|そだ}った{子|こ}どもだった。", "", "", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"だがある{日|ひ}　{父|ちち}が{上司|じょうし}のミスの\n{責任|せきにん}を{負|お}わされ\n{会社|かいしゃ}をやめさせられたのだ…。", "", "", "", "", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"それから　{父|ちち}は{借金取|しゃっきんと}りに{追|お}われ\n{不動|ふどう}の{家庭|かてい}は{沈|しず}んでいった…。", "", "", "", "", "", ""
    close_message
    op_306a 1, 0.39990234375, 1.0, 30
    open_unit_message 1, 1826, 0, 2
    open_unit_message 1, 1827, 0, 1
    show_message @"{明王|あきお}…　あなたは{偉|えら}くなってね。\n{偉|えら}くなって{人|ひと}を{見返|みかえ}しなさい。", "", "", "", "", ""
    open_unit_message 1, 1826, 0, 1
    show_message @"おかあ…　さん…。"
    open_unit_message 1, 1826, 0, 1
    show_message @"…オレは「{力|ちから}」をてにいれる。\n「{力|ちから}」をてにいれて\nえらくなってやる…！", "", ""
    close_message
    op_306a 1, 1.0, 0.39990234375, 30
    open_unit_message 1, 261, 0, 2
    show_message @"それから　{不動|ふどう}は{荒|あ}れていった。\n{悪|わる}い{仲間|なかま}とつるむようになり\nさらに{力|ちから}を{求|もと}めるようになった。", "", "", "", "", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"それからは…　{知|し}っての{通|とお}りだ。", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"{真|しん}・{帝国|ていこく}{学園|がくえん}の{影山|かげやま}に{取|と}り{入|い}ろうとし\nあいつはまた{１人|ひとり}になった…。", "", "", "", "", "", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"…だが{俺|おれ}は　あいつの{中|なか}に\nプレーヤーとしての{才能|さいのう}を{感|かん}じた。", "", "", "", ""
    open_unit_message 1, 261, 0, 1
    show_message @"だからイナズマジャパンに\nさそったのだ。"
    open_unit_message 1, 1, 0, 1
    show_message @"そうだったのか…。\nあいつに　そんな{過去|かこ}が。", ""
    open_unit_message 1, 30, 0, 1
    show_message @"…ありがとうございます\n……{少|すこ}しあいつがわかってきました。", ""
    open_unit_message 1, 30, 0, 1
    show_message @"ですが　それとこれとは{別|べつ}です。\nあんなプレーをする{不動|ふどう}を\n{受|う}け{入|い}れることはできません。", "", "", "", ""
    close_message
    fade_out 1
    free_sprite 0
    free_sprite 1
    op_40ad add(3070, 32768), 25, 20
    set_bgm_gain 1000
    fade_in 1
    open_unit_message 1, 1811, 0, 2
    show_message @"このままだと\n{日本|にっぽん}は{間違|まちが}いなく{負|ま}ける。\nどうする　{円堂|えんどう}？", "", "", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"…わかりません。\nオレには　この{試合|しあい}を\nどう{戦|たたか}ったらいいのか…。", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"{円堂|えんどう}　あせるな。\n{試合|しあい}を{見|み}ていても{答|こた}えは{出|で}ない。", "", "", "", "", ""
    open_unit_message 1, 1811, 0, 1
    show_message @"{試合|しあい}のことは{忘|わす}れろ。\n{今|いま}は…　「チーム」を{見|み}るんだ…。", "", "", "", ""
    open_unit_message 1, 1, 0, 1
    show_message @"{勝|か}つためには　チームを{見|み}る？", "", ""
    close_message
    fade_out 1
    set &F3, op_400e(3005, 0, 1, -1)
    op_40ad 3005, 50, 45
    op_40ad F3, 67, 30
    op_40ad op_406a(2, 3), 85, 10
    op_40ad op_406a(2, 4), 50, 25
    op_4116 3005, 10
    timeline 0 {
        at_frame 0 {
            op_310d 3005, 270, 30
        }
        at_frame 0 {
            op_310d F3, 225, 30
        }
        at_frame 0 {
            op_310d op_406a(2, 3), 90, 30
        }
        at_frame 0 {
            op_310d op_406a(2, 4), 90, 30
        }
    }
    op_40e7 1
    op_40fc 1
    op_40fd 0
    op_4060 op_406a(2, 4)
    fade_in 1
    wait 30
    timeline 0 {
        at_frame 0 {
            op_310e op_406a(2, 4), 1, -1 &
            op_3101 op_406a(2, 4), 50, 30, 2
            op_310e op_406a(2, 4), 0, 1
        }
        at_frame 0 {
            op_310e 3005, 1, -1 &
            op_3101 3005, 50, 30, 2
            op_310e 3005, 0, 1
            op_406b op_406a(2, 4), 60
            op_4060 3005
        }
        at_frame 65 {
            op_40f7 3005, 350
        }
    }
    open_unit_message 1, 1, 6, 2
    show_message @"チームを　{見|み}る…。", ""
    open_unit_message 1, 14, 0, 1
    show_message @"あっ！　{不動|ふどう}さんが\nパスを{出|だ}しましたよ！", "", ""
    close_message
    timeline 0 {
        at_frame 0 {
            op_3102 3005, op_406a(2, 3), 0
        }
        at_frame 0 {
            op_40f7 F3, 350
            op_310e F3, 1, -1 &
            op_3101 F3, 65, 25, 2
            op_310e F3, 0, 1
            op_310d F3, 125, 30
        }
        at_frame 60 {
            open_unit_message 1, 12, 0, 2
            show_message @"ああっ　でも{取|と}れない…。\nムリも{無|な}いですね\nあの{方向|ほうこう}とスピードじゃ…。", "", "", ""
            close_message
        }
    }
    op_40fd 1, op_4103(3005), op_4104(3005)
    open_unit_message 1, 3005, 1, 2
    show_message @"なぜ　{取|と}れない！\n{何|なに}をやってんだ！　バカが！", "", ""
    open_unit_message 1, 14, 5, 1
    show_message @"どうしたんでしょう？\nみんな　いつもはあれくらいのパス\n{追|お}いつけるはずなんですけど…。", ""
    close_message
    wait 60
    open_unit_message 1, 1, 6, 2
    show_message @"…！"
    open_unit_message 1, 1, 10, 1
    show_message @"もしかして！"
    close_message
    set_bgm_gain 500
    fade_out 1
    op_40e7 0
    load_sprite 1, "edn_bg00"
    sprite_fullscreen 1
    op_300d 1, 60
    show_sprite 1, 1
    op_306a 1, 1.0, 0.39990234375, 1
    fade_in 1
    open_unit_message 1, 1, 0, 2
    show_message @"あいつは{敵|てき}の{動|うご}きも\n{味方|みかた}の{能力|のうりょく}も　わかった{上|うえ}で\nパスを{出|だ}している。", "", "", "", "", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"…でも　みんなが{不動|ふどう}を\n{信頼|しんらい}していないせいで\nいつも{通|どお}りのプレーができないんだ。", "", "", ""
    close_message
    timeline 0 {
        at_frame 0 {
            op_40e7 1
        }
        at_frame 0 {
            op_306a 1, 0.39990234375, 0.0, 30
        }
        at_frame 0 {
            set_bgm_gain 1000
        }
        at_frame 0 {
            op_40fd 1, op_4103(3002), op_4104(3002)
        }
    }
    open_unit_message 1, 3002, 9, 2
    show_message @"くそっ！　これ{以上|いじょう}\nカッコ{悪|わる}いとこは{見|み}せられねえ。\nスズメたちのためにも…！", "", "", ""
    close_message
    timeline 0 {
        at_frame 0 {
            op_40e7 0
        }
        at_frame 0 {
            op_306a 1, 0.0, 0.39990234375, 30
        }
        at_frame 0 {
            set_bgm_gain 500
        }
    }
    open_unit_message 1, 1, 8, 2
    show_message @"…{特訓|とっくん}で　{覚|おぼ}えたはずのことが\nできなくなっている。", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"…{飛鷹|とびたか}　おまえもしかして\nミスを{恐|おそ}れて\nボールをこわがっているのか…？", "", ""
    close_message
    timeline 0 {
        at_frame 0 {
            op_40e7 1
        }
        at_frame 0 {
            op_306a 1, 0.39990234375, 0.0, 30
        }
        at_frame 0 {
            set_bgm_gain 1000
        }
        at_frame 0 {
            op_40fd 1, op_4103(10), op_4104(10)
        }
    }
    open_unit_message 1, 10, 0, 2
    show_message @"この{試合|しあい}でオレのすべてを\n{燃|も}やしつくす！\nそして{必|かなら}ず　みんなを{世界|せかい}へ…。", "", "", "", ""
    open_unit_message 1, 10, 0, 1
    show_message @"…そして　{断|た}ち{切|き}るんだ\nサッカーへの{想|おも}いを…。", "", "", ""
    close_message
    timeline 0 {
        at_frame 0 {
            op_40e7 0
        }
        at_frame 0 {
            op_306a 1, 0.0, 0.39990234375, 30
        }
        at_frame 0 {
            set_bgm_gain 500
        }
    }
    open_unit_message 1, 1, 8, 2
    show_message @"どうしたんだ　{豪炎寺|ごうえんじ}…。\nやっぱりおまえ　フィールドの{上|うえ}でも\n{悩|なや}んでいるのか…？", "", "", ""
    open_unit_message 1, 1, 8, 1
    show_message @"…みんな　あせっている。\n{全員|ぜんいん}がチグハグで\nどう{動|うご}いていいのかわからないんだ…。", "", ""
    close_message
    stop_bgm 0, 0, 1000
    wait 80
    timeline 0 {
        at_frame 0 {
            op_40e7 1
        }
        at_frame 0 {
            op_306a 1, 0.39990234375, 0.0, 30
        }
        at_frame 0 {
            set_bgm_gain 1000
            set_bgm 0, "E205", 1000
        }
    }
    wait 30
    play_stream 0, "V0405a01.SAD", 0, 1 &
    open_unit_message 1, 1, 10, 2, 0, -1
    show_message @"…{久遠|くどう}{監督|かんとく}！　…オレ！", "", ""
    play_stream 0, "V0405a02.SAD", 0, 1 &
    open_unit_message 1, 1811, 0, 1, 0, -1
    show_message @"わかったのか　{円堂|えんどう}。\n{自分|じぶん}のやるべきことが。", "", ""
    play_bgm 0, 0 &
    play_stream 0, "V0405a03.SAD", 0, 1 &
    open_unit_message 1, 1, 2, 1, 0, -1
    show_message @"はい！　{監督|かんとく}。\nオレ…　キャプテンなんですね。\nあいつらの…。", ""
    play_stream 0, "V0405a04.SAD", 0, 1 &
    open_unit_message 1, 1811, 0, 1, 0, -1
    show_message @"…なら{行|い}って{来|こ}い　{円堂|えんどう}。", "", "", ""
    play_stream 0, "V0405a05.SAD", 0, 1 &
    open_unit_message 1, 1811, 0, 1, 0, -1
    show_message @"あいつらを　{世界|せかい}の{舞台|ぶたい}へ\n{連|つ}れて{行|い}ってやれ。\nおまえの{力|ちから}でな。", "", "", "", "", ""
    play_stream 0, "V0405a06.SAD", 0, 1 &
    open_unit_message 1, 1, 2, 1, 0, -1
    show_message @"はい　{監督|かんとく}！", ""
    stop_stream 0, 0, 0
    close_message
    fade_out 1
    op_306a 1, 1.0, 1.0, 1
    free_sprite 1
    op_40d7 1, 0
    op_412c 1
    if and(ne(party_status(1), 1), ne(party_status(1), 0)) {
        op_3070 "■ポジション強制コマンド 2009/7/14版"
        while 1 {
            fade_out 1
            wait 90
            op_2008 1, "edn_bg00", 0
            open_unit_message 1, 0, 0, 2
            show_message @"{世界|せかい}の{舞台|ぶたい}へ…。\n{円堂|えんどう}を　フィールドに{入|い}れてください。", "", "", "", ""
            close_message
            fade_out 1
            call_2009 1, 0
            op_307e 25
            if eq(party_status(1), 1) {
                break 4
            }
        }
    }
    op_411d
    op_40e7 1
    op_406b -1, 0
    op_406b -2, 0
    op_3100 -1, -1, 1 &
    op_3100 -2, -1, 1
    op_3076
    op_3100 1, 1, 0
    op_3100 3005, 1, 0
    op_3100 30, 1, 0
    op_3100 10, 1, 0
    op_3100 3001, 1, 0
    op_3100 3002, 1, 0
    op_40ad 1, 75, 100
    op_40ad 3005, 55, 81
    op_40ad 30, 70, 85
    op_40ad 10, 85, 88
    op_40ad 3001, 73, 88
    op_40ad 3002, 80, 85
    op_310d 1, 270, 30
    op_310d 3005, 90, 30
    op_310d 30, 90, 30
    op_310d 10, 125, 30
    op_310d 3001, 90, 30
    op_310d 3002, 90, 30
    op_4060 add(3070, 32768)
    wait 10
    fade_in 1
    op_412c 0
    op_40fd 1, op_4103(1), op_4104(1)
    timeline 0 {
        at_frame 0 {
            fade_in 1, 20
        }
        at_frame 0 {
            op_310e 1, 1, -1 &
            op_3101 1, 75, 92, 2
            op_310e 1, 0, 1
        }
    }
    open_unit_message 1, 3001, 0, 2
    show_message @"おかえりなさい　キャプテン！"
    timeline 0 {
        at_frame 0 {
            op_310f 1, 20.0, 20
        }
        at_frame 0 {
            open_unit_message 1, 1, 0, 1
            show_message @"みんな　{勝|か}ちたく{無|な}いのか！？", "", ""
            open_unit_message 1, 30, 0, 1
            show_message @"{円堂|えんどう}…。", ""
            open_unit_message 1, 1, 10, 1
            show_message @"だったら　よく{見|み}るんだ！\n{不動|ふどう}の{言葉|ことば}じゃ{無|な}く\nあいつのプレーを！", "", "", "", ""
            close_message
        }
    }
    timeline 0 {
        at_frame 0 {
        }
        at_frame 0 {
            op_310d 30, 225, 30
        }
        at_frame 0 {
            op_310d 10, 225, 30
        }
        at_frame 0 {
            op_310d 3001, 225, 30
        }
        at_frame 0 {
            op_310d 3002, 225, 30
        }
    }
    open_unit_message 1, 1, 0, 2
    show_message @"あいつは　{自分|じぶん}だけじゃ{無|な}い\nおまえたちを{活|い}かした\nプレーをしようとしている。", "", "", ""
    open_unit_message 1, 3005, 1, 1
    show_message @"…。"
    open_unit_message 1, 3001, 5, 1
    show_message @"で　でもキャプテン…。\nあんなパス　いやがらせですよ！"
    open_unit_message 1, 1, 2, 1
    show_message @"ボールはウソをつかない。\nパスを{受|う}けてみればすべてわかる！", ""
    timeline 0 {
        at_frame 0 {
            op_310d 3005, 225, 30
        }
        at_frame 0 {
            open_unit_message 1, 3005, 1, 1
            show_message @"…。"
            close_message
        }
    }
    timeline 0 {
        at_frame 0 {
        }
        at_frame 30 {
            op_310d 30, 90, 30 &
        }
        at_frame 10 {
            op_310d 10, 125, 30 &
        }
        at_frame 15 {
            op_310d 3001, 90, 30 &
        }
        at_frame 5 {
            op_310d 3002, 90, 30
        }
    }
    wait 30
    open_unit_message 1, 1, 2, 2
    show_message @"さあ　{試合|しあい}{再開|さいかい}だ！\nまだまだ{勝負|しょうぶ}はこれからだぞ！", "", "", ""
    close_message
    timeline 0 {
        at_frame 0 {
        }
        at_frame 0 {
            op_310f 1, 20.0, 20
        }
        at_frame 0 {
            op_310f 30, 20.0, 20
        }
        at_frame 0 {
            op_310f 10, 20.0, 20
        }
        at_frame 0 {
            op_310f 3001, 20.0, 20
        }
        at_frame 0 {
            op_310f 3002, 20.0, 20
        }
    }
    wait 30
    fade_out 1
    op_40fd 0
    op_40cd 1, 1
    set &F1, 25
    op_4116 3005, 0
    op_4067 0
    op_40e7 0
    op_40c3 1, 0
}
function 58, 0x1026
guard eq(F1, 25) {
    fade_out 1
    op_40e7 1
    op_40fc 1
    op_4060 add(3070, 32768)
    wait 10
    op_4060 3005
    op_40ad add(3067, 32768), 45, 40
    op_40ad add(3071, 32768), 55, 40
    op_40ad 3005, 50, 52
    op_40ad 30, 70, 50
    timeline 0 {
        at_frame 0 {
            op_310d add(3067, 32768), 90, 30
        }
        at_frame 0 {
            op_310d add(3071, 32768), 90, 30
        }
        at_frame 0 {
            op_310d 3005, 270, 30
        }
        at_frame 0 {
            op_310d 30, 270, 30
        }
    }
    fade_in 1
    open_unit_message 2, add(3067, 32768), 0, 2
    show_message @"{円堂|えんどう}くんが{戻|もど}ってきたことで\n{不動|ふどう}がチームの{歯車|はぐるま}として\n{機能|きのう}し{始|はじ}めているね。", "", "", "", "", "", ""
    open_unit_message 2, add(3071, 32768), 0, 1
    show_message @"…これ{以上|いじょう}　{不動|ふどう}に\n{好|す}き{勝手|かって}なプレーはさせない！\nうおおおお！", "", "", "", ""
    open_unit_message 2, 0, 0, 2
    open_unit_message 1, 15, 5, 2
    show_message @"ああっ！　{不動|ふどう}くんの\nボールがカットされちゃう！！", ""
    timeline 0 {
        at_frame 30 {
            op_310d 30, 180, 30
        }
        at_frame 0 {
            open_unit_message 1, 30, 0, 1
            show_message @"{不動|ふどう}！　こっちだ！！　", ""
            open_unit_message 1, 3005, 1, 1
            show_message @"…！\n…チッ　{仕切|しき}ってんじゃねえ。", ""
            close_message
        }
    }
    op_310d 3005, 315, 30
    fade_out 1
    op_3006 1
    call_external 3, 900404, 0x1001
    op_40ad 3005, 50, 30
    op_4060 3005
    op_4114 3005, 100.0, 1
    op_4114 3005, 100.0, -1
    op_40ad 3005, 45, 30
    op_40ad 30, 55, 30
    op_310d 3005, 270, 30
    op_310d 30, 270, 30
    op_3006 0
    fade_in 0
    open_unit_message 1, 3, 0, 2
    show_message @"え　ええっ！？\n{鬼道|きどう}さんが…　{不動|ふどう}さんと{協力|きょうりょく}した！？", "", "", ""
    open_unit_message 1, 3005, 1, 1
    show_message @"おまえ…。"
    open_unit_message 1, 30, 0, 1
    show_message @"…{勝|か}ちたいという{気|き}もちは\n{同|おな}じはずだ。\nなら　{協力|きょうりょく}した{方|ほう}がいい。", "", "", "", "", ""
    open_unit_message 1, 2, 0, 1
    show_message @"{今|いま}の{技|わざ}…　{鬼道|きどう}の{動|うご}きを\nよくわかっていなければ\nタイミングが{合|あ}わなかった。", "", "", "", "", ""
    open_unit_message 1, 2, 0, 1
    show_message @"…あいつ{今|いま}まで　ずっと\nオレたちのことを{見|み}てきていたのか？\nベンチの{上|うえ}から。", "", "", ""
    open_unit_message 1, 3, 5, 1
    show_message @"オレたちの{知|し}らないとこで\n{努力|どりょく}をしていたのかも\nしれないッス…。", "", ""
    open_unit_message 1, 2, 0, 1
    show_message @"{勝|か}ちたいという{気|き}もちは…\nあいつも{同|おな}じ。", "", "", ""
    open_unit_message 1, 3005, 1, 1
    show_message @"おい！　おまえら\n{何|なに}をボサっとしている！\nさっさと{動|うご}け！", "", ""
    open_unit_message 1, 3, 5, 1
    show_message @"は　はいッス！\nボソッ…　でもやっぱり\nあの{性格|せいかく}は{直|なお}して{欲|ほ}しいッス。", "", "", ""
    open_unit_message 1, 30, 2, 1
    show_message @"あれが　{不動|ふどう}　{明王|あきお}なのさ。", "", ""
    open_unit_message 1, 1, 2, 1
    show_message @"ははっ！　だな。"
    open_unit_message 1, 3005, 1, 1
    show_message @"フン。"
    open_unit_message 1, 261, 0, 1
    show_message @"…フッ　わかってきたようだな\n{不動|ふどう}という{選手|せんしゅ}との\n{向|む}き{合|あ}い{方|かた}が。", "", "", "", "", ""
    close_message
    load_se_bank 1, "2D_015"
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{不動|ふどう}が{必殺技|ひっさつわざ}\n「キラーフィールズ」を\n{使|つか}えるようになった！", "", "", ""
    close_message
    fade_out 1
    op_40fd 1, op_4103(3002), op_4104(3002)
    op_40e7 0
    load_sprite 1, "edn_bg00"
    sprite_fullscreen 1
    op_300d 1, 60
    show_sprite 1, 1
    op_306a 1, 1.0, 0.39990234375, 1
    fade_in 1
    play_stream 0, "V0407a01.SAD", 0, 1 &
    open_unit_message 1, 3002, 9, 2, 0, -1
    show_message @"くっ…　{上手|うま}くいかねえ。\nこのままじゃ　オレはただの\n{足手|あしで}まといじゃねえか。", "", ""
    stop_stream 0, 0, 0
    close_message
    op_306a 1, 0.39990234375, 1.0, 30
    play_stream 0, "V0407a02.SAD", 0, 1 &
    open_unit_message 1, 1804, 0, 2, 0, -1
    show_message @"はばたいてください　{飛鷹|とびたか}さん…。\n{世界|せかい}に！", "", ""
    stop_stream 0, 0, 0
    close_message
    op_306a 1, 1.0, 0.39990234375, 30
    play_stream 0, "V0407a03.SAD", 0, 1 &
    open_unit_message 1, 3002, 9, 2, 0, -1
    show_message @"カッコ{悪|わる}いところは{見|み}せられねえ…。\nスズメたちのためにも！", "", ""
    stop_stream 0, 0, 0
    close_message
    timeline 0 {
        at_frame 0 {
            op_40e7 1
        }
        at_frame 0 {
            op_306a 1, 0.39990234375, 0.0, 30
        }
    }
    play_stream 0, "V0407a04.SAD", 0, 1 &
    open_unit_message 1, 1, 10, 2, 0, -1
    show_message @"どうした{飛鷹|とびたか}！\n{何|なに}をこわがっているんだ！", "", ""
    play_stream 0, "V0407a05.SAD", 0, 1 &
    open_unit_message 1, 3002, 0, 1, 0, -1
    show_message @"こわがってる？\nそんなこと…。"
    play_stream 0, "V0407a06.SAD", 0, 1 &
    open_unit_message 1, 1, 10, 1, 0, -1
    show_message @"{失敗|しっぱい}をするのがカッコ{悪|わる}いって\nそう{思|おも}っているんだろ！\nだからボールが{来|く}るとビクビクしてる。", "", "", "", ""
    play_stream 0, "V0407a07.SAD", 0, 1 &
    open_unit_message 1, 1, 10, 1, 0, -1
    show_message @"{失敗|しっぱい}はカッコ{悪|わる}くなんか{無|な}い！\n{本当|ほんとう}にカッコ{悪|わる}いのは\n{自分|じぶん}のプレーをしないことだ！", "", "", "", "", "", ""
    play_stream 0, "V0407a08.SAD", 0, 1 &
    open_unit_message 1, 3002, 9, 1, 0, -1
    show_message @"…！"
    play_stream 0, "V0407a09.SAD", 0, 1 &
    open_unit_message 1, 1, 2, 1, 0, -1
    show_message @"おまえ　{本当|ほんとう}は\nもっとすごいヤツだろ！\nおまえのプレーを{見|み}せてくれよ。", "", ""
    play_stream 0, "V0407a10.SAD", 0, 1 &
    open_unit_message 1, 3002, 0, 1, 0, -1
    show_message @"…キャプテンは\n{本当|ほんとう}によくしゃべるんですね。", ""
    play_stream 0, "V0407a11.SAD", 0, 1 &
    open_unit_message 1, 3002, 0, 1, 0, -1
    show_message @"でも…　キャプテンの{言葉|ことば}なら\nのっかってみても\nいいのかもしれない。", ""
    play_stream 0, "V0407a12.SAD", 0, 1 &
    open_unit_message 1, 1, 2, 1, 0, -1
    show_message @"{飛鷹|とびたか}！", ""
    play_stream 0, "V0407a13.SAD", 0, 1 &
    open_unit_message 1, 3002, 0, 1, 0, -1
    show_message @"…{失敗|しっぱい}がなんだ！\nオレは…　{飛鷹|とびたか}　{征矢|せいや}だ！！", "", "", ""
    stop_stream 0, 0, 0
    close_message
    wait 30
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{飛鷹|とびたか}が{必殺技|ひっさつわざ}\n「{真空|しんくう}{魔|ま}」を{使|つか}えるようになった！", "", "", "", "", ""
    close_message
    fade_out 1
    op_40fd 1, op_4103(10), op_4104(10)
    op_40e7 0
    op_306a 1, 1.0, 0.39990234375, 1
    fade_in 1
    play_stream 0, "V0406a01.SAD", 0, 1 &
    open_unit_message 1, 1111, 2, 2, 425, -1
    show_message @"…お{兄|にい}ちゃん　いつもと{違|ちが}う。\nサッカーをしているのに\nなんだか　{楽|たの}しそうじゃ{無|な}い。", "", "", "", ""
    stop_stream 0, 0, 0
    close_message
    timeline 0 {
        at_frame 0 {
            op_40e7 1
        }
        at_frame 0 {
            op_306a 1, 0.39990234375, 0.0, 30
        }
    }
    play_stream 0, "V0406a02.SAD", 0, 1 &
    open_unit_message 1, 10, 0, 2, 0, -1
    show_message @"…。"
    play_stream 0, "V0406a03.SAD", 0, 1 &
    open_unit_message 1, 1, 10, 1, 0, -1
    show_message @"{豪炎寺|ごうえんじ}！\nおまえ　それでも{雷門|らいもん}の\nエースストライカーか！", "", ""
    play_stream 0, "V0406a04.SAD", 0, 1 &
    open_unit_message 1, 1, 0, 1, 0, -1
    show_message @"{結果|けっか}は{最後|さいご}になるまでわからない。\n{今|いま}までだってそうだったろ。", "", "", ""
    play_stream 0, "V0406a05.SAD", 0, 1 &
    open_unit_message 1, 1, 2, 1, 0, -1
    show_message @"おまえの{親父|おやじ}さんにも\n{見|み}せてやろうぜ\nサッカーのすばらしさを！", "", ""
    play_stream 0, "V0406a06.SAD", 0, 1 &
    open_unit_message 1, 10, 0, 1, 0, -1
    show_message @"{円堂|えんどう}…。", ""
    timeline 0 {
        at_frame 0 {
            op_40fd 1, op_4103(3001), op_4104(3001)
        }
        at_frame 0 {
            play_stream 0, "V0406a07.SAD", 0, 1 &
            open_unit_message 1, 3001, 1, 1, 0, -1
            show_message @"{豪炎寺|ごうえんじ}さん！\nもっと{全力|ぜんりょく}でプレーをしてください！", "", ""
            play_stream 0, "V0406a08.SAD", 0, 1 &
            open_unit_message 1, 3001, 1, 1, 0, -1
            show_message @"{全力|ぜんりょく}を{出|だ}さないと{世界|せかい}に{勝|か}てない！\nそう{教|おし}えてくれたのは\n{豪炎寺|ごうえんじ}さんです！！", "", "", "", "", "", ""
            play_stream 0, "V0406a09.SAD", 0, 1 &
            open_unit_message 1, 3001, 1, 1, 0, -1
            show_message @"それなのに…\n{今|いま}の{豪炎寺|ごうえんじ}さんは　オレのあこがれてた\nストライカーじゃありません！", "", ""
            play_stream 0, "V0406a10.SAD", 0, 1 &
            open_unit_message 1, 1, 0, 1, 0, -1
            show_message @"{虎丸|とらまる}…。", ""
        }
    }
    timeline 0 {
        at_frame 0 {
            op_40fd 1, op_4103(10), op_4104(10)
        }
        at_frame 0 {
            play_stream 0, "V0406a11.SAD", 0, 1 &
            open_unit_message 1, 10, 2, 1, 0, -1
            show_message @"…フッ。"
            play_stream 0, "V0406a12.SAD", 0, 1 &
            open_unit_message 1, 10, 2, 1, 0, -1
            show_message @"はっ　ははは！"
            play_stream 0, "V0406a13.SAD", 0, 1 &
            open_unit_message 1, 10, 2, 1, 0, -1
            show_message @"…わかったよ　{円堂|えんどう}。\nオレは{何|なに}を{悩|なや}んでいたんだろうな。", "", "", ""
            play_stream 0, "V0406a14.SAD", 0, 1 &
            open_unit_message 1, 10, 2, 1, 0, -1
            show_message @"これから　オレがどういう{道|みち}を{進|すす}もうと\nオレのサッカーへの{気|き}もちは\n{変|か}わることは{無|な}い。", "", "", "", "", ""
            play_stream 0, "V0406a15.SAD", 0, 1 &
            open_unit_message 1, 10, 2, 1, 0, -1
            show_message @"おまえたちが{仲間|なかま}であることも\n{変|か}わることは{無|な}い。", "", "", ""
            play_stream 0, "V0406a16.SAD", 0, 1 &
            open_unit_message 1, 10, 2, 1, 0, -1
            show_message @"それでじゅうぶんだ。\n{今日|きょう}もいつも{通|どお}り\n{全力|ぜんりょく}で{勝利|しょうり}をめざすのみだ！", "", "", "", ""
            stop_stream 0, 0, 0 &
            open_unit_message 1, 3001, 0, 1
            show_message @"それでこそ　オレがあこがれてた\n{豪炎寺|ごうえんじ}さんです！", ""
            open_unit_message 1, 3001, 0, 1
            show_message @"オレたちの{必殺技|ひっさつわざ}を\n{見|み}せるんですよ！\n{今|いま}なら　{決|き}められます！", "", "", "", ""
            close_message
        }
    }
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{虎丸|とらまる}が　{新|あたら}しい{必殺|ひっさつ}シュート{技|わざ}を\n{使|つか}えるようになった！", "", "", "", "", ""
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{虎丸|とらまる}に　シュートを{打|う}たせよう！", "", ""
    close_message
    fade_out 1
    op_306a 1, 1.0, 1.0, 1
    free_sprite 1
    op_40fd 0
    op_4059 3005, 344
    op_4059 3002, 225
    op_4059 3001, 238
    op_4059 1, 425
    set &F1, 30
    op_40e7 0
    fade_in 1
    play_se 1, 220
    set_text_speed 4
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"みんなのやる{気|き}が　{円堂|えんどう}に{力|ちから}を{与|あた}える！", "", "", "", ""
    open_message_window 5, 2, 0, 0, 0, 0
    show_message @"{円堂|えんどう}は\nいかりのてっつい　を{覚|おぼ}えた！", "", ""
    open_unit_message 1, 1, 2, 2
    show_message @"よっしゃー！\nいくぞっ　みんな！"
    close_message
    load_se_bank 1, "2D_000"
}
function 59, 0x101B
guard eq(F1, 30), eq(op_4009(), 3001), eq(op_40eb(), 0) {
    op_2026
    set &F1, 40
    op_406f 1, 3001, 238
    set &F6, or(F6, 15)
}
function 60, 0x1010
guard eq(F1, 40), eq(op_400b(), 238) {
    fade_out 0
    op_2027
    fade_out 1
    set &F1, 50
    op_406f 0, 3001, 238
    set &F6, and(F6, 65520)
    op_40c3 2, 1
}
function 61, 0x1006
guard 1 {
    if lt(op_4006(2), op_4006(1)) {
        if le(50, F1) {
            op_30a0
            op_2028
        }
        else 2 {
            set &F5, 1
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
function 62, 0x1007
guard 1 {
    op_30a0
    op_2023
}
function 63, 0x1008
guard 1 {
    if le(op_4006(2), op_4006(1)) {
        if le(50, F1) {
            op_30a0
            if eq(op_4006(2), op_4006(1)) {
                op_2024
            }
            else 3 {
                op_2028
            }
        }
        else 2 {
            set &F5, 2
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
function 64, 0x1029
guard 1 {
    op_30a0
    op_2028
}
function 65, 0x1004 {
    op_406f 0, 3001, 238
    op_4113 1
    op_40cd 1, 0
    op_40cd 3006, 0
    op_40cd 2338, 0
    op_40cd 2, 0
    op_40cd 3, 0
    op_40cd 3005, 0
    op_40cd 30, 0
    op_40cd 10, 0
    op_40cd 3001, 0
    op_40cd 3002, 0
    op_40d7 1, 0
    op_40d7 3006, 0
    op_40d7 2338, 0
    op_40d7 2, 0
    op_40d7 3, 0
    op_40d7 3005, 0
    op_40d7 30, 0
    op_40d7 10, 0
    op_40d7 3001, 0
    op_40d7 3002, 0
    op_411c 3005, 0
    unlock_movie 28
    op_2013
}
function 66, 0x201B {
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
