default persistent.bookmark_b05 = None
default book_id = None
image paper_b05 = Solid("#faf6ea")

init python:
    def firstnote06():
        return cards06.get(leaf06,[None])[0]
    def tail06():
        how=leafcounts06.get(book_id,1)
        return ("    ·    "+str(part06)+"/"+str(how)) if how>1 else ""
    def savedloc06(k):
        mark=persistent.leaf06 or ""
        if mark.startswith("leaf06_0_"):
            return tr21("献词","Dédicace")+"   "+mark.split("_")[-1]+"/"+str(leafcounts06["dedication"])
        return location22(k)+("   ·   "+mark.split("_")[-1]+"/"+str(leafcounts06[k]) if mark and leafcounts06[k]>1 else "")
    def resume_target06():
        k=book_target()
        mark=persistent.leaf06 or ""
        if mark.startswith("leaf06_0_") and renpy.has_label(mark):return mark
        if mark.startswith("leaf06_"+str(book_ids.index(k)+1)+"_") and renpy.has_label(mark):return mark
        return k
    def book_target():
        key = persistent.bookmark_b05
        return key if key in book_ids else book_ids[0]

    def stop_book_playback():
        renpy.stop_skipping()
        preferences.afm_enable = False

    def mark_book():
        global save_name
        if leaf06 and not main_menu and renpy.get_screen("say") and excerpt33 is None:
            persistent.leaf06=leaf06
            if not book_id:
                save_name=tr21("献词","Dédicace")+" · "+str(part06)+"/8"
                persistent.bookmark_b05=book_ids[0]
                persistent.finished46=False
        if book_id and book_id in book_ids and not main_menu and renpy.get_screen("say"):
            save_name = location22(book_id)+tail06()
            if excerpt33 is None and (persistent.bookmark_b05 != book_id or persistent.finished46):
                persistent.bookmark_b05 = book_id
                persistent.finished46 = False

        if leaf06 and not main_menu and excerpt33 is None and renpy.get_screen("say"):
            store67()
    config.interact_callbacks.append(mark_book)

label book_begin:
    $ excerpt33 = None
    $ new10()
    $ fresh11()
    scene paper_b05
    jump dedication

label book_resume:
    $ resume46()
    scene paper_b05
    if resume_target06().startswith("leaf06_0_"):
        scene bg title
    jump expression resume_target06()

screen book_index():
    modal True
    $ dest14 = book_target()
    $ saved46 = persistent.bookmark_b05 in book_ids
    $ live46 = not main_menu and book_id in book_ids
    $ here46 = book_id if live46 else (dest14 if saved46 else None)
    $ ded63 = not live46 and saved46 and (persistent.leaf06 or "").startswith("leaf06_0_")
    if ded63:
        $ here46 = None
    $ current21 = here46[2:4] if here46 else ""
    $ same14 = live46 and not excerpt33 and book_id == dest14 and renpy.get_screen("say") is not None
    on "show" action Function(stop_book_playback)
    zorder 150
    key "game_menu" action Hide("book_index")
    add Solid("#faf6ea")
    text tr21("章节目录", "Chapitres") pos (62,26) size 34 color "#173a51"
    text (tr21("选读    ·    ","Extrait    ·    ") + location22(here46) if excerpt33 and here46 else (location22(here46) if here46 else savedloc06(dest14) if ded63 else tr21("全 27 章    ·    282 页", "27 chapitres    ·    282 pages"))) pos (264,41) color "#895028" size 19
    hbox:
        pos (1227,24)
        xanchor 1.0
        spacing 12
        textbutton tr21("从头阅读","Du début") id "first46" style "leaf21" action [Hide("book_index"), Start("book_begin") if main_menu else Jump("excerpt33_1" if excerpt33 else "book_begin")]
        if saved46:
            textbutton (tr21("回到正读","Au marque-page") if excerpt33 else tr21("继续阅读","Reprendre")) id "resume46" style "leaf21" action (Hide("book_index") if same14 else [Hide("book_index"), Start("book_resume") if main_menu else Jump("return33" if excerpt33 else "book_resume")])
        textbutton tr21("返回","Retour") id "back46" style "leaf21" action Hide("book_index")
    add Solid("#c9a574") pos (62,88) xysize (1156,1)
    grid 3 9:
        pos (57,103) transpose True xspacing 15 yspacing 6
        for no46,key46 in starts46:
            $ num = key46[2:4]
            $ pair = book_titles[num]
            $ img46, left46 = thumbs46[num]
            button:
                id ("chapter"+num)
                xysize (378,54) padding (0,0)
                background Solid("#ede1c8" if current21==num else "#faf6ea")
                hover_background Solid("#f0e4ca")
                action (Hide("book_index") if live46 and book_id==key46 and same14 and part06==1 and not renpy.get_screen("book_last") else [Hide("book_index"),Start("chapter46_"+num) if main_menu else Jump("chapter46_"+num)])
                fixed:
                    if current21==num:
                        add Solid("#ae6e33") xysize (3,46) pos (0,4)
                    text num pos (9,13) size 19 color "#915321"
                    add Transform(img46,crop=(left46,0,864,432),xysize=(86,43)) pos (42,5)
                    text (pair[1] if persistent.reading=="zh" else pair[0]) id ("name"+num) xpos 139 ypos (2 if persistent.reading=="both" else 13) size 19 color "#173a51" xmaximum 236 layout "nobreak"
                    if persistent.reading=="both":
                        text pair[1] pos (139,28) color "#765234" size 16
                    if saved46 and not (persistent.leaf06 or "").startswith("leaf06_0_") and num==dest14[2:4]:
                        add Solid("#bc8544") pos (9,42) xysize (24,3)
    add Solid("#d9c6a5") pos (62,651) xysize (1156,1)
    if saved46:
        text (tr21("正读书签    ·    ","Marque-page    ·    ")+savedloc06(dest14)) pos (63,666) size 18 color "#835323"
    else:
        text tr21("全书按章节顺序连读","Lecture continue des 27 chapitres") pos (63,666) size 18 color "#765234"
    textbutton tr21("查找法文原文","Rechercher") id "find63" style "leaf21" xcenter 652 ypos 657 action Show("lookup63")
    text (tr21("选读中跳章会保留正读书签","En extrait, le marque-page reste en place.") if excerpt33 else tr21("选择一章，从章首读起","Choisissez un chapitre pour le lire depuis le début.")) pos (1218,666) xanchor 1.0 size 17 color "#536b79"

screen b06_chapter():
    $ pair = (heads06[book_id[2:4]],"第 "+str(int(book_id[2:4]))+" 章")
    frame:
        pos (64,432) anchor (0,0)
        xysize (1152,34)
        padding (0,0)
        background Solid("#fff8e9f5")
        hbox:
            align (.5,.5)
            spacing 18
            if persistent.reading != "zh":
                text pair[0] font "fonts/Title61.ttf" size 25 color "#1b3c50" yalign .5
            if persistent.reading == "both":
                text "·" size 20 color "#a76429" yalign .5
            if persistent.reading != "fr":
                text pair[1] size 20 color "#1b3c50" yalign .5

label book_end:
    $ renpy.stop_skipping()
    $ preferences.afm_enable = False
    if excerpt33 is None:
        $ persistent.finished46 = True
        $ store67(True)
    call screen book_last
    return

screen book_last():
    add "plates/A25_V30_05_v01.png"
    vbox:
        pos (640,448)
        xanchor .5
        spacing 22
        text ("Fin    ·    终" if persistent.reading=="both" else tr21("终","Fin")) xalign .5 color "#25465b" size 35
        add Solid("#d2b47e") xysize (56,1) xalign .5
        hbox:
            xalign .5
            spacing 22
            for caption, action_ in [("重读末段",Jump("reprise61")),("回看",ShowMenu("history")),("存档",ShowMenu("save")),("目录",Show("book_index")),("标题",MainMenu(confirm=False))]:
                textbutton nav21(caption) id ("end45_"+caption) action action_ text_color "#764925" text_size 22 text_hover_underline True
        if excerpt33:
            textbutton ((tr21("回到正读","Au marque-page")+"    ·    "+location22(book_target())) if persistent.bookmark_b05 in book_ids else tr21("结束选读","Quitter l’extrait")) id "close45" action (Jump("return33") if persistent.bookmark_b05 in book_ids else MainMenu(confirm=False)) text_color "#425e72" text_size 20 text_hover_underline True xalign .5

label reprise61:
    if excerpt33:
        $ enter33(277)
    else:
        $ start46(book_ids[276])
    scene paper_b05
    jump ch27_s02_p001
