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
function 13, 0x200C {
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
function 14, 0x200D {
    op_3070 "■MatchFieldSelect"
    override_match_settings map_field_id(current_map_name()), 0, 0
}
function 15, 0x200E {
    play_previous_bgm 0
    op_307b
    fade_in 1
}
function 16, 0x200F {
    stop_stream 0, 0, 500
    op_200c
}
function 17, 0x2010 {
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
function 18, 0x1022 {
    op_200d
}
function 19, 0x1003 {
    set &F2, op_406a(2, 2)
    op_200e
    switch F2 {
        case 2, 32772
        open_unit_message 2, F2, 0, 2
        show_message @"ふふふ…。\nオレたちだって　{日本|にっぽん}{代表|だいひょう}を\nあきらめたわけじゃないんだ！", "", ""
        open_unit_message 2, F2, 0, 2
        show_message @"{勝負|しょうぶ}だ！", ""
        break 2
        case 2, 32774
        open_unit_message 2, F2, 0, 2
        show_message @"{円堂|えんどう}！\nオレたちだって　{日本|にっぽん}{代表|だいひょう}を\nあきらめたわけじゃないぞ！", "", "", ""
        open_unit_message 2, F2, 0, 2
        show_message @"{勝負|しょうぶ}だっ！", ""
        break 2
        case 2, 32775
        open_unit_message 2, F2, 0, 2
        show_message @"キャプテン！\nオレたちだって　{日本|にっぽん}{代表|だいひょう}を\nあきらめたわけじゃないんですよ！", "", ""
        open_unit_message 2, F2, 0, 2
        show_message @"{勝負|しょうぶ}ですっ！", ""
        break 2
        case 2, 32776
        open_unit_message 2, F2, 0, 2
        show_message @"キャプテン！\nオレたちだって　{日本|にっぽん}{代表|だいひょう}を\nあきらめてませんよ！", "", ""
        open_unit_message 2, F2, 0, 2
        show_message @"{勝負|しょうぶ}です！", ""
        break 2
        default 2
        open_unit_message 2, F2, 0, 2
        show_message @"{勝負|しょうぶ}っ！", ""
        break 2
    }
    close_message
    fade_out 1
    wait 10
}
function 20, 0x1005 {
    op_2010
}
function 21, 0x1004 {
    op_200f
}
