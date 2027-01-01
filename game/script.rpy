init python:
    def title_enter22():
        import renpy.display.focus as focus22
        if main_menu and focus22.get_focused() is None and not any(renpy.get_screen(k) for k in ("confirm","help67","about33","selections31","book_index","save","load","preferences","history")):
            renpy.run(Start("book_resume" if persistent.bookmark_b05 in book_ids else "book_begin"))

init python:
    def reading_layer(tag, argument, contents):
        if argument == "fr" and book_id:
            import re
            contents = [(kind, re.sub(r" (?=[»!?;:])|(?<=«) ", "\u00a0", item) if kind == renpy.TEXT_TEXT else item) for kind, item in contents]
        return contents if persistent.reading in ("both", argument) else []
    config.custom_text_tags["layer"] = reading_layer
default persistent.reading = "both"
image bg cover = Transform("images/cover.png", xysize=(1280,720), fit="cover")

screen modes():
    hbox:
        spacing (9 if persistent.reading=='fr' else 16)
        for code, caption in [("both","双语"),("fr","Français"),("zh","中文")]:
            textbutton caption text_selected_bold True action SetField(persistent,"reading",code) xpadding (2 if persistent.reading=="fr" else 5) text_size 20 text_color "#bccedc" text_selected_color "#ffda91" text_hover_underline True text_hover_color "#fff"

# A61. The two halves of the same painted page share a single stationary star.
screen main_menu():
    tag menu
    add "bg title"
    key "K_RETURN" action Function(title_enter22, _update_screens=False) capture False
    $ saved21 = persistent.bookmark_b05 in book_ids
    $ fr21 = persistent.reading == "fr"
    $ dest21 = book_target()
    $ done61 = saved21 and persistent.finished46 and dest21 == book_ids[-1]
    $ title21 = book_titles[dest21[2:4]][0 if fr21 else 1]
    $ open21 = tr21("重读末页","Relire la fin") if done61 else (tr21("继续阅读","Reprendre") if saved21 else tr21("开始阅读","Commencer"))
    if saved21 and (persistent.leaf06 or "").startswith("leaf06_0_"):
        $ title21 = tr21("献词","Dédicace")
    text "Antoine de Saint-Exupéry" font "fonts/Title61.ttf" size 30 xcenter 329 ypos 100 color "#775332"
    text "Le Petit Prince" font "fonts/Title61.ttf" size 84 xcenter 329 ypos 390 color "#1c3a50"
    text "小    王    子" size 33 xcenter 329 ypos 500 color "#224359"
    add Solid("#ccab76") xysize (46,1) xcenter 329 ypos 579
    text tr21("法 中 双 语 绘 本","Édition bilingue illustrée") size 18 xcenter 329 ypos 603 color "#855d35"
    add Solid("#e0d1b6") xysize (1,516) pos (650,103)
    fixed:
        pos (693,0)
        xysize (518,712)
        hbox:
            xcenter 259 ypos 104
            spacing 32
            for code, caption in [("both","双语"),("fr","Français"),("zh","中文")]:
                textbutton caption id ("lang46_"+code) text_selected_bold True action SetField(persistent,"reading",code) padding (5,8) text_size 21 text_color "#526778" text_selected_color "#894617" text_hover_underline True text_hover_color "#ad5025"
        add Solid("#d5bd95") pos (50,182) xysize (418,1)
        text (tr21("全书读毕","Lecture terminée") if done61 else (savedloc06(dest21) if saved21 else tr21("全 27 章    ·    282 页","27 chapitres    ·    282 pages"))) xcenter 259 ypos 227 size 19 color "#82542b"
        textbutton open21 id "primary21" default_focus True xcenter 259 ypos 262 padding (12,9) text_size 36 text_color "#183a50" text_hover_underline True text_hover_color "#994a21" action Start("book_resume" if saved21 else "book_begin")
        if saved21 and persistent.origin67:
            text (tr21("已接续上次阅读","Marque-page retrouvé") if persistent.origin67=="ELG" else tr21("书签来自 ","Marque-page importé · ")+persistent.origin67) xcenter 259 ypos 375 size 16 color "#85623a"
        text title21 xcenter 259 ypos 333 size 22 color "#455f70" xmaximum 493 textalign .5
        if saved21:
            add Solid("#e5d6bc") pos (50,410) xysize (418,2)
            add Solid("#b17830") pos (50,410) xysize (max(2,round(418*(book_ids.index(dest21)+1)/len(book_ids))),2)
        else:
            add Solid("#d5bd95") pos (50,410) xysize (418,1)
        hbox:
            xcenter 259 ypos 450
            spacing 28
            textbutton tr21("章节目录","Chapitres") id ("menu46_"+tr21("章节目录","Chapitres")) style "folio61" action Show("book_index")
            textbutton tr21("片段选读","Extraits") id "scenes31" style "folio61" action Show("selections31")
            textbutton tr21("读取存档","Charger") id ("menu46_"+tr21("读取存档","Charger")) style "folio61" action ShowMenu("load")
        hbox:
            xcenter 259 ypos 508
            spacing 28
            textbutton tr21("设置","Réglages") id ("menu46_"+tr21("设置","Réglages")) style "folio61" action ShowMenu("preferences")
            textbutton tr21("制作信息","À propos") id "about33" style "folio61" action Show("about33")
            textbutton tr21("退出","Quitter") id "exit61" style "folio61" action Quit(confirm=True)
        hbox:
            xcenter 259 ypos 581
            spacing 38
            textbutton tr21("阅读指南","Guide de lecture") id "guide67" style "folio61" action Show("help67")
            if saved21:
                textbutton tr21("从头阅读","Recommencer") id "begin33" style "folio61" action Confirm(tr21("从头开始并更新正读书签？","Recommencer et déplacer le marque-page ?"),Start("book_begin")) text_size 19 text_color "#805126"
        if not saved21:
            text tr21("法文原文（ELG）  ·  中文新译初校","Texte français (ELG) et traduction chinoise") xcenter 259 ypos 645 size 17 color "#785331"

style folio61 is button:
    padding (5,8)
    background None
style folio61_text is button_text:
    size 21
    color "#214257"
    hover_color "#9b4b20"
    hover_underline True

# Each statement stores both lines. Recompose the visible page on language changes.
screen say(who, what):
    key "K_F5" action QuickSave(message=tr21("快速保存完成。","Sauvegarde rapide effectuée."))
    default look68 = False
    $ open68 = [Function(stop_book_playback),SetScreenVariable("look68",True)]
    $ back68 = SetScreenVariable("look68",False)
    if book_id:
        key "hide_windows" action (back68 if look68 else open68)
    use stage23
    use snake25
    use layer017
    $ group14 = current14(book_id)
    if group14:
        if active017 and on25("ART") and book_id==book_ids[260] and animate26():
            add group14[0][0] id "late017" pos group14[0][1] anchor (0,0) zoom group14[0][2] at arrive017
        else:
            add cel31(group14[0][0]) id "actor13" pos group14[0][1] anchor (0,0) zoom group14[0][2]
        if len(group14) > 1:
            add cel31(group14[1][0]) id "partner14" pos group14[1][1] anchor (0,0) zoom group14[1][2]
    if leaf06=="leaf06_265_1" and still35():
        add offer65
    elif leaf06 in ("leaf06_196_1","leaf06_196_2","leaf06_196_3"):
        add hours66[part06-1] id "hours66"
    elif book_id==book_ids[133] and part06<4 and still35():
        add art34[141]
    elif leaf06 in art63:
        add art63[leaf06] id "supplement63" pos (0,0) xysize (1280,720)
    elif leaf06 in ("leaf06_216_3","leaf06_216_4"):
        if part06==3:
            if not still35():
                add art34[274]
                add art34[263] id "adults63" at from_seat63
            else:
                add art34[263]
        else:
            if not still35():
                add art34[263]
                add art34[264] id "glass63" at to_window63
            else:
                add art34[264]
    elif leaf06=="leaf06_262_9":
        add lift65 id "insert62"
    elif leaf06=="leaf06_262_10":
        add reflection65 id "reflection65"
    elif leaf06 in ("leaf06_264_4","leaf06_264_5","leaf06_264_6","leaf06_264_7","leaf06_264_11"):
        add offer65 id "offer65"
    elif leaf06=="leaf06_265_3":
        add serious65 id "quiet65"
    elif leaf06 in ("leaf06_243_1","leaf06_243_2") and still35():
        add "a31/A30_W06_03_v01.png"
    elif leaf06 in ("leaf06_42_1","leaf06_42_2","leaf06_42_3","leaf06_268_10"):
        add inserts62[leaf06] id "insert62" pos (0,0) xysize (1280,720)
    elif leaf06 in inserts62:
        add inserts62[leaf06] id "insert62" pos (0,0)
    if leaf06 in memories68 and not still35() and hold31.previous68==memories68[leaf06][0] and hold31.since65 is not None:
        add Transform(memories68[leaf06][1],xysize=(1280,720),function=Fade68(leaf06)) id "memory68"
    if leaf06:
        on "show" action Function(mark_book)
    frame:
        id "window"
        at paper68(look68)
        pos (64,452) anchor (0,0)
        xysize (1152,246)
        padding (0,0)
        background Solid("#fff8e9f2")
        add Solid("#c99e61") xysize (1090,2) pos (31,12)
        if persistent.reading == 'zh':
            text what id "what" xpos 44 ypos 55 xsize 1064 size 24 line_spacing 3 color "#19344a" outlines []
        elif persistent.reading == 'fr':
            text what id "what" xpos 44 ypos 55 xsize 1064 size 24 line_spacing 3 color "#19344a" outlines []
        else:
            text what id "what" xpos 44 ypos 29 xsize 1064 size 24 line_spacing 3 color "#19344a" outlines []
        if not book_id and leaf06:
            text (tr21("献词","Dédicace")+"    ·    "+str(part06)+" / "+str(leafcounts06["dedication"])) pos (41,205) color "#765234" size 16
            hbox:
                pos (1111,199)
                xanchor 1.0
                spacing 19
                textbutton tr21("设置","Réglages") action ShowMenu("preferences") text_size 18 text_color "#25465b"
                if excerpt33:
                    textbutton tr21("结束选读","Retour") id "end33" action (Jump("return33") if persistent.bookmark_b05 in book_ids else MainMenu(confirm=False)) text_size 17 text_color "#855724"
                textbutton tr21("目录","Sommaire") id "ded_index63" action Show("book_index") text_size 18 text_color "#25465b"
                textbutton tr21("标题","Accueil") id "ded_home06" action MainMenu() text_size 18 text_color "#25465b"
        elif look68:
            null width 1
        elif book_id and persistent.quiet46:
            hbox:
                pos (41, (205 if not excerpt33 else 199))
                spacing 19
                text (location22(book_id)+"   /   282"+tail06()) yalign .5 color "#765234" size 16
                if excerpt33:
                    textbutton tr21("结束选读","Retour") id "end33" action (Jump("return33") if persistent.bookmark_b05 in book_ids else MainMenu(confirm=False)) text_size 17 text_color "#855724"
            hbox:
                pos (1111,199)
                xanchor 1.0
                spacing 19
                $ note46 = firstnote06()
                if note46:
                    textbutton tr21("注释","Note") id "note20" action Show("study_card", entry=note46) text_size 18 text_color "#915321" text_hover_underline True
                if preferences.afm_enable:
                    textbutton tr21("暂停","Pause") id "stop46" action Preference("auto-forward","toggle") text_size 18 text_color "#915321"
                textbutton tr21("声音","Son") id "listen61" action Show("listening61") text_size 18 text_color "#25465b" text_hover_underline True
                textbutton tr21("赏画","Image") id "art68" action open68 text_size 18 text_color "#25465b" text_hover_underline True
                textbutton tr21("展开工具","Outils") id "expand46" action SetField(persistent,"quiet46",False) text_size 18 text_color "#25465b" text_hover_underline True
        elif book_id:
            $ entry = firstnote06()
            hbox:
                id "actions68"
                pos (40,199)
                spacing (4 if persistent.reading=="fr" else 14)
                for code,caption in [("both","双语"),("fr","FR"),("zh","中文")]:
                    textbutton caption id ("mode68_"+code) style "ink68" text_size (17 if persistent.reading=="fr" else 18) action SetField(persistent,"reading",code)
                add Solid("#d8bc90") xysize (1,18) yalign .5
                if entry:
                    textbutton tr21("注释","Note") id "note20" style "ink68" text_size (17 if persistent.reading=="fr" else 18) action Show("study_card",entry=entry)
                for caption,act in [("回看",ShowMenu("history")),("自动",Preference("auto-forward","toggle")),("快进",Skip()),("存档",ShowMenu("save")),("读档",ShowMenu("load")),("设置",ShowMenu("preferences")),("标题",MainMenu())]:
                    textbutton (tr21("暂停","Pause") if caption=="自动" and preferences.afm_enable else nav21(caption)) id ("tool"+caption) style "ink68" text_size (17 if persistent.reading=="fr" else 18) action act
                textbutton tr21("目录","Index") id "index33" style "ink68" text_size (17 if persistent.reading=="fr" else 18) action Show("book_index")
                textbutton tr21("声音","Son") id "listen61" style "ink68" text_size (17 if persistent.reading=="fr" else 18) action Show("listening61")
                textbutton tr21("赏画","Image") id "art68" style "ink68" text_size (17 if persistent.reading=="fr" else 18) action open68
            hbox:
                id "edge68"
                pos (1112,199)
                xanchor 1.
                spacing 10
                if excerpt33:
                    textbutton tr21("结束选读","Retour") id "end33" style "ink68" text_size (17 if persistent.reading=="fr" else 18) action (Jump("return33") if persistent.bookmark_b05 in book_ids else MainMenu(confirm=False))
                elif persistent.reading!="fr" or not entry:
                    text (str(book_ids.index(book_id)+1)+" · "+str(part06)+"/"+str(leafcounts06[book_id])) id "badge21" size 16 color "#805b36" yalign .5
                textbutton tr21("收起","Réduire") id "fold46" style "ink68" text_size (17 if persistent.reading=="fr" else 18) action SetField(persistent,"quiet46",True)
        if book_id:
            add Solid("#d2ae70") pos (0,244) xysize (max(3,round(1152*(book_ids.index(book_id)+1)/len(book_ids))),2)
    if look68 and book_id:
        button:
            id "return68"
            xfill True
            yfill True
            background None
            hover_background None
            action back68
        key "game_menu" action back68
        key "dismiss" action back68
    elif book_id and part06==1 and book_id.endswith("_s01_p001"):
        use b06_chapter

label start:
    jump book_begin

# Full-page visual quotations. No side effects on the active stage or sound.
init 92 python:
    hours66 = tuple(layers34(pose) for t,pose in stage34[196])

define inserts62 = {
    "leaf06_134_6": "plates/EX02-044.png",
    "leaf06_134_7": "a34/A32_W14_01_v01.png",
    "leaf06_141_4": "a34/A32_W14_05_v01.png",
    "leaf06_10_4": "plates/A25_V01_03_v01.png",
    "leaf06_11_1": "plates/A25_V01_03_v01.png",
    "leaf06_17_8": "plates/A25_V01_03_v01.png",
    "leaf06_18_1": "plates/A25_V01_03_v01.png",
    "leaf06_41_4": "a34/A32_W03_05_v01.png",
    "leaf06_41_5": "a34/A32_W03_05_v01.png",
    "leaf06_41_6": "plates/A25_V04_01_v01.png",
    "leaf06_41_7": "plates/A25_V04_01_v01.png",
    "leaf06_41_11": "plates/A25_V06_01_v01.png",
    "leaf06_41_12": "plates/A25_V06_01_v01.png",
    "leaf06_43_3": "plates/EX02-006.png",
    "leaf06_43_4": "plates/EX02-006.png",
    "leaf06_244_5": "plates/A25_V20_04_v01.png",
    "leaf06_244_6": "plates/A25_V20_04_v01.png",
    "leaf06_244_7": "plates/A25_V08_04_v01.png",
    "leaf06_244_8": "plates/A25_V08_04_v01.png",
    "leaf06_244_9": "plates/A25_V08_04_v01.png",
    "leaf06_262_7": "plates/A25_V08_04_v01.png",
    "leaf06_262_8": "plates/A25_V08_04_v01.png",
    "leaf06_268_8": "plates/EX01-well.png",
    "leaf06_268_9": "plates/A25_V29_03_v01.png",
    "leaf06_268_10": "work64/A62_A13_v01.png",
    "leaf06_92_3": "a34/A32_W06_03_v01.png",
    "leaf06_92_4": "a34/A32_W06_03_v01.png",
    "leaf06_92_5": "a34/A32_W06_03_v01.png",
    "leaf06_121_1": "a34/A32_W24_04_v01.png",
    "leaf06_121_2": "a34/A32_W07_02_v01.png",
    "leaf06_128_2": "a34/A32_W06_01_v01.png",
    "leaf06_141_2": "plates/A25_V08_04_v01.png",
    "leaf06_141_3": "plates/A25_V08_04_v01.png",
    "leaf06_208_3": "a34/A32_W07_05_v01.png",
    "leaf06_208_4": "a34/A32_W07_05_v01.png",
    "leaf06_216_1": "trial25/train_return_v01.png",
    "leaf06_216_2": "trial25/train_return_v01.png",
    "leaf06_264_12": "a31/A25_V30_03_v01.png",
    "leaf06_264_13": "a31/A25_V30_03_v01.png",
    "leaf06_264_14": "a31/A25_V30_03_v01.png",
    "leaf06_16_5": "plates/A25_V01_03_v01.png",
    "leaf06_16_6": "plates/A25_V01_03_v01.png",
    "leaf06_16_11": "a34/A32_W04_01_v01.png",
    "leaf06_16_12": "a34/A32_W04_01_v01.png",
    "leaf06_16_13": "a34/A32_W04_01_v01.png",
    "leaf06_51_3": "plates/A25_V05_05_v01.png",
    "leaf06_51_4": "plates/A25_V05_05_v01.png",
    "leaf06_51_5": "plates/A25_V05_05_v01.png",
    "leaf06_64_7": "plates/A25_V07_04_v01.png",
    "leaf06_64_8": "plates/A25_V07_04_v01.png",
    "leaf06_91_4": "a31/A30_W05_01_v01.png",
    "leaf06_91_5": "a31/A30_W05_01_v01.png",
    "leaf06_91_6": "a31/A30_W05_01_v01.png",
    "leaf06_91_7": "a31/A30_W05_01_v01.png",
    "leaf06_91_8": "plates/A25_V10_02_v01.png",
    "leaf06_91_9": "plates/A25_V10_02_v01.png",
    "leaf06_91_10": "plates/A25_V10_02_v01.png",
    "leaf06_94_1": "a34/A32_W09_03_v01.png",
    "leaf06_94_2": "a34/A32_W09_03_v01.png",
    "leaf06_94_3": "a34/A32_W09_03_v01.png",
    "leaf06_94_4": "a34/A32_W09_03_v01.png",
    "leaf06_94_7": "plates/A25_V10_03_v01.png",
    "leaf06_94_8": "plates/A25_V10_03_v01.png",
    "leaf06_95_1": "a34/A32_W09_05_v01.png",
    "leaf06_95_2": "a34/A32_W09_05_v01.png",
    "leaf06_95_3": "a34/A32_W09_05_v01.png",
    "leaf06_95_4": "a34/A32_W09_05_v01.png",
    "leaf06_95_5": "a34/A32_W09_05_v01.png",
    "leaf06_95_6": "a34/A32_W09_03_v01.png",
    "leaf06_95_7": "a34/A32_W09_03_v01.png",
    "leaf06_95_8": "a34/A32_W09_02_v01.png",
    "leaf06_95_9": "a34/A32_W09_02_v01.png",
    "leaf06_95_10": "a34/A32_W09_02_v01.png",
    "leaf06_117_4": "plates/A25_V13_01_v01.png",
    "leaf06_117_5": "plates/A25_V13_01_v01.png",
    "leaf06_117_6": "plates/A25_V13_02_v01.png",
    "leaf06_117_7": "plates/A25_V13_02_v01.png",
    "leaf06_117_8": "plates/A25_V13_02_v01.png",
    "leaf06_117_9": "plates/A25_V13_02_v01.png",
    "leaf06_117_10": "plates/A25_V13_02_v01.png",
    "leaf06_119_2": "plates/A25_V13_02_v01.png",
    "leaf06_119_3": "plates/A25_V13_02_v01.png",
    "leaf06_119_4": "plates/A25_V13_02_v01.png",
    "leaf06_119_9": "a34/A32_W12_01_v01.png",
    "leaf06_119_10": "a34/A32_W12_01_v01.png",
    "leaf06_127_1": "plates/A25_V14_04_v01.png",
    "leaf06_127_2": "plates/A25_V14_04_v01.png",
    "leaf06_127_3": "plates/A25_V14_04_v01.png",
    "leaf06_127_8": "a34/A32_W13_02_v01.png",
    "leaf06_137_1": "plates/A25_V15_02_v01.png",
    "leaf06_137_2": "plates/A25_V15_02_v01.png",
    "leaf06_137_3": "plates/A25_V15_02_v01.png",
    "leaf06_137_5": "plates/A25_V15_01_v01.png",
    "leaf06_137_6": "plates/A25_V15_01_v01.png",
    "leaf06_137_7": "plates/EX02-043.png",
    "leaf06_137_8": "plates/EX02-043.png",
    "leaf06_264_3": "plates/EX01-well.png",
    "leaf06_42_1": "work64/A62_A02_v01.png",
    "leaf06_42_2": "work64/A62_A02_v01.png",
    "leaf06_42_3": "work64/A62_A02_v01.png",
    "leaf06_42_7": "plates/A25_V01_04_v01.png",
    "leaf06_47_1": "plates/A05-planet.png",
    "leaf06_47_2": "plates/A05-planet.png",
    "leaf06_47_9": "plates/A25_V05_05_v01.png",
    "leaf06_47_10": "plates/A25_V05_05_v01.png",
    "leaf06_65_7": "plates/A25_V08_04_v01.png",
    "leaf06_65_8": "plates/A25_V08_04_v01.png",
    "leaf06_65_9": "plates/A25_V08_04_v01.png",
    "leaf06_120_1": "a31/A30_W05_05_v01.png",
    "leaf06_120_2": "a31/A30_W05_05_v01.png",
    "leaf06_120_6": "plates/A25_V13_02_v01.png",
    "leaf06_120_7": "plates/A25_V13_02_v01.png",
    "leaf06_123_3": "plates/EX02-041.png",
    "leaf06_123_4": "plates/EX02-041.png",
    "leaf06_123_7": "plates/A25_V14_02_v01.png",
    "leaf06_123_8": "plates/A25_V14_02_v01.png",
    "leaf06_123_9": "plates/A25_V14_02_v01.png",
    "leaf06_136_1": "plates/A25_V15_02_v01.png",
    "leaf06_136_2": "plates/A25_V15_02_v01.png",
    "leaf06_136_3": "plates/A25_V15_02_v01.png",
    "leaf06_136_6": "plates/A25_V15_01_v01.png",
    "leaf06_136_7": "plates/A25_V15_01_v01.png",
    "leaf06_136_8": "plates/A25_V15_01_v01.png",
    "leaf06_136_9": "plates/A25_V15_01_v01.png",
    "leaf06_139_4": "a29/A25_V15_04_v02.png",
    "leaf06_139_5": "a34/A32_W07_03_v01.png",
    "leaf06_139_6": "a34/A32_W07_03_v01.png",
    "leaf06_191_2": "season017/A25_V21_06_v01.png",
    "leaf06_206_2": "plates/EX02-023.png",
    "leaf06_206_4": "plates/A25_V08_04_v01.png",
    "leaf06_237_1": "a34/A32_W30_04_v01.png",
    "leaf06_237_2": "plates/A25_V08_04_v01.png"
}

style ink68 is button:
    padding (3,5)
    background None
style ink68_text is button_text:
    size 18
    color "#27465a"
    hover_color "#904719"
    selected_color "#94521c"
    selected_bold True
    hover_underline True

transform paper68(hide):
    alpha (0.0 if hide else 1.0)
    xoffset (-1560 if hide else 0)

init 93 python:
    # A previous sheet is visible only after a genuine forward turn between
    # two known illustrations. Never reconstruct a skipped scene on load.
    memories68={}
    for num68,step68,span68 in [(141,4,.50),(206,3,.39),(206,4,.46),(237,2,.51),(244,5,.45),(244,7,.46),(268,9,.42),(268,10,.54)]:
        key68="leaf06_%s_%s"%(num68,step68)
        old68="leaf06_%s_%s"%(num68,step68-1)
        picture68=art63.get(old68) or inserts62.get(old68)
        if picture68 and (key68 in art63 or key68 in inserts62):
            memories68[key68]=(old68,picture68,span68)
    class Fade68:
        def __init__(self,key):
            self.key=key
        def __call__(self,tr,st,at):
            origin,img,length=memories68[self.key]
            if (hold31.since65 is None or self.key!=hold31.leaf65 or hold31.previous68!=origin
                or still35() or renpy.is_skipping() or renpy.in_rollback()):
                tr.alpha=0.
                return None
            elapsed=(clock11.monotonic()-hold31.since65)/(length*scale35())
            tr.alpha=1.-ease35(max(0.,min(1.,elapsed)))
            return .025 if elapsed<1 else None

