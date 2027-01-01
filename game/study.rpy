define extra20 = {}
init python:
    def page_note(what):return None

screen study_card(entry):
    default slot20 = 0
    modal True
    zorder 120
    key "game_menu" action Hide("study_card")
    if book_id:
        key "mouseup_1" action Function(outside21)
        key "K_BACKSPACE" action Hide("study_card")
    else:
        key "dismiss" action Hide("study_card")
    if book_id:
        on "show" action Function(stop_book_playback)
        $ two20 = len(cards06.get(leaf06,()))==2
        $ shown20 = cards06[leaf06][1] if two20 and slot20 else entry
        $ head20, usage21, grammar20 = shown20[0], shown20[2], shown20[3]
        if active017 and on25("ART"):
            add Solid("#faf6ea") pos (0,0) xysize (1280,452)
        add Solid("#fff8e9") pos (64,467) xysize (1152,185)
        add Solid("#10283f88")
        fixed:
            pos (200,119)
            xysize (880,458)
            add Solid("#10283f18") pos (3,5) xysize (880,458)
            add Solid("#fff9eb") xysize (880,458)
            add Solid("#c59555") pos (44,0) xysize (62,4)
            text tr21("第 " + book_id[2:4] + " 章 · 法语笔记","Chap. "+book_id[2:4]+" · Notes") pos (44,28) size 20 color "#75552d" id "chapter20"
            vbox:
                pos (44,68)
                xsize 792
                spacing 13
                text head20 size 31 color "#17344b" xmaximum 792 id "anchor20"
                text shown20[1] size 25 color "#86542d" xmaximum 792 id "meaning20"
                add Solid("#d4b683") xysize (792,1)
                text usage21 size 23 color "#17344b" line_spacing 5 xmaximum 792 id "usage20"
                text grammar20 size 23 color "#365568" line_spacing 5 xmaximum 792 id "grammar20"
            add Solid("#e7d6b8") pos (44,376) xysize (792,1)
            fixed:
                pos (44,391)
                xysize (792,46)
                if two20:
                    text ("2 / 2" if slot20 else "1 / 2") size 21 color "#75552d" yalign .5 id "counter20"
                    textbutton (tr21("上一条","Préc.") if slot20 else tr21("下一条","Suiv.")) id "turn20" pos (81,0) xysize (104,46) padding (0,0) text_align (.5,.5) action SetScreenVariable("slot20", 1-slot20) text_size 22 text_color "#254c62" text_hover_underline True text_hover_color "#934b25" background Solid("#e4ece9") hover_background Solid("#f1e2c7")
                textbutton tr21("返回阅读","Retour") id "return20" pos (664,0) xysize (128,46) padding (0,0) text_align (.5,.5) action Hide("study_card") text_size 22 text_color "#fff9eb" background Solid("#23465b") hover_background Solid("#86542d")
