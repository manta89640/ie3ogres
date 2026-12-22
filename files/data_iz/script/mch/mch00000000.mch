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
function 8, 0x100E
guard or(eq(op_4003(op_4011(1, 0)), 1), and(eq(op_4003(op_4011(2, 0)), 1), eq(op_4013(), 1)), ge(op_4012(1), 100), ge(op_4012(2), 100)) {
    op_2000
}
function 9, 0x100F {
    op_3006 1
    call_external 3, 30000, 0x1001
}
function 10, 0x1018 {
    op_3006 1
    call_external 3, 40000, 0x1001
}
function 11, 0x1010 {
    op_2001
}
function 12, 0x101E {
    op_3006 1
    call_external 3, 70000, 0x1001
}
function 13, 0x1011 {
    op_2002
}
function 14, 0x101F {
    op_3006 1
    call_external 3, 71000, 0x1001
}
function 15, 0x1012 {
    op_3006 1
    set &L5, op_4007()
    if or(eq(op_400b(), 21), eq(op_400b(), 497)) {
        set &L1, 120000
    }
    else 1
    if le(L5, 3) {
        set &L1, 120001
    }
    else 1
    if le(L5, 8) {
        set &L1, 120000
    }
    else 1 {
        set &L1, 120002
    }
    call_external 3, L1, 0x1001
}
function 16, 0x1019 {
    if eq(op_4025(), op_4003(op_4008())) {
        op_3006 1
        if eq(op_4025(), 1) {
            set &L1, 110002
        }
        else 2 {
            set &L1, 110012
        }
        call_external 3, L1, 0x1001
    }
    else 1 {
        update_goal_scoreboard
        play_result_jingle &
    }
}
function 17, 0x2007, 6, 7 {
    fade_out 1
    load_sprite 0, L6
    set_sprite_pos 0, 0, 48
    show_sprite 0, 1
    load_sprite 1, L7
    play_se 1, 123 &
    fade_in 1
    set_sprite_pos 1, 256, 110
    show_sprite 1, 1
    move_sprite 1, 48, 110, 10
    wait 40
    move_sprite 1, -256, 110, 10
    free_sprite 1
    show_sprite 0, 0
    free_sprite 0
}
function 18, 0x101C {
    if eq(op_4033(), 1) {
        op_2007 "gmdn_f02", "gmdn_f00"
    }
    else 1 {
        op_2007 "gmdn_f03", "gmdn_f01"
    }
}
function 19, 0x102E {
    op_2005
}
function 20, 0x102F {
    fade_in 0
    op_2006
}
