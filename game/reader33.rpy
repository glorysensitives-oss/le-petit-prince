# A61. A sample has its own playback ledger. Normal play keeps the original persistent ledger.
default excerpt33 = None
init python:
    class Listen33(renpy.python.NoRollback):
        def __init__(self, n):
            self.n = n
            self.heard10 = set()
            self.m1_used = set()

    def ledger33():
        return excerpt33 if excerpt33 is not None else persistent

    def close33():
        global excerpt33
        stop_book_playback()
        clear11("excerpt", True)
        reset10()
        excerpt33 = None
        renpy.block_rollback()

    def enter33(n):
        global excerpt33
        close33()
        excerpt33 = Listen33(n)
        # A deliberate start, unlike a load or a jump, may play the first page's cue.
        state10.page = book_ids[n-2] if n > 1 else "begin"

    focus33 = [
        (12,25,23,"沙漠里的相遇","Dans le désert"),
        (52,58,55,"移动的椅子","La chaise et le soleil"),
        (78,86,82,"玫瑰与晚风","La rose et le vent"),
        (123,132,125,"点灯人的一分钟","Une minute de lumière"),
        (193,203,199,"四点钟的约定","À quatre heures"),
        (211,218,216,"隔着车窗","À la vitre"),
        (232,245,235,"直到天亮","Jusqu’à l’aube"),
        (253,282,253,"石墙与星星","Le mur et les étoiles")]

label return33:
    $ close33()
    jump book_resume

screen about33():
    modal True
    zorder 190
    key "game_menu" action Hide("about33")
    add Solid("#162f4544")
    frame:
        align (.5,.5)
        xysize (816,476)
        background Solid("#faf6ea")
        padding (53,43)
        vbox:
            spacing 16
            text "Le Petit Prince" font "fonts/Title61.ttf" size 43 color "#193a51"
            text tr21("原作　Antoine de Saint-Exupéry","D’après Antoine de Saint-Exupéry") size 23 color "#854d22"
            text tr21("游戏制作者：ChatGPT&Junmin Yan","Création du jeu : ChatGPT&Junmin Yan") id "maker71" size 22 color "#854d22"
            add Solid("#d2b47e") xysize (700,1)
            text tr21("法文据 ELG 电子版（2008），含献词及 27 章。中文为本项目新译初校稿。目录小标题为编者所加。","Texte français ELG (2008), dédicace et 27 chapitres. Traduction chinoise provisoire. Titres du sommaire ajoutés.") size 22 color "#28475a" xmaximum 700
            text tr21("个人非商业创作  ·  AI 辅助插画  ·  Ren’Py  ·  1.0.2","Projet personnel non commercial · Illustrations assistées par IA · Ren’Py · 1.0.2") size 19 color "#705634" xmaximum 700
            textbutton tr21("返回扉页","Retour") id "about_back33" action Hide("about33") text_size 22 text_color "#875326" text_hover_underline True

screen selections31():
    default group33 = 0
    default latest38 = 40
    modal True
    zorder 170
    key "game_menu" action Hide("selections31")
    add Solid("#faf6ea")
    text tr21("片段选读","Extraits") pos (81,54) size 34 color "#193a51"
    textbutton tr21("返回","Retour") id "back33" pos (1200,59) xanchor 1.0 action Hide("selections31") text_size 22 text_color "#845630" text_hover_underline True
    add Solid("#d2b47e") pos (82,124) xysize (1116,1)
    hbox:
        pos (244,60)
        spacing 2
        for index33,tab33,title33 in [(0,"focus33",tr21("八段精选","Choix")),(10,"motion48",tr21("动作","Gestes")),(9,"letter45",tr21("终章","Fin")),(8,"farewell44",tr21("告别","Adieu")),(7,"stars43",tr21("星星","Étoiles")),(6,"wall42",tr21("石墙","Le mur")),(5,"well41",tr21("井边","Le puits")),(4,"fox39",tr21("狐狸","Le renard")),(3,"arc37",tr21("三章连读","Trio")),(1,"tab_new",tr21("新片段","Récents")),(2,"tab_old",tr21("经典片段","Classiques"))]:
            textbutton title33 id tab33 padding (3,5) action SetScreenVariable("group33",index33) text_size 18 text_color "#536b79" text_selected_color "#984816" text_selected_underline True text_hover_underline True
    if group33 == 10:
        text tr21("动作选读","Gestes") pos (83,151) size 31 color "#193a51"
        text tr21("选一幅画，从这一页开始。","Choisissez un passage.") pos (84,201) size 18 color "#73604c"
        for slot52,(key52,n52,cn52,fr52) in enumerate([("sip50",243,"水的滋味","Le goût de l’eau"),("promise51",245,"还欠一幅画","Le dessin promis"),("year52",248,"明天，整整一年","Un an déjà")]):
            button:
                id key52
                pos (389+slot52*272,153)
                xysize (261,53)
                padding (0,0)
                background Solid("#25465b" if slot52==2 else "#eae4d5")
                hover_background Solid("#a76729" if slot52==2 else "#e7d5b6")
                action [Hide("selections31"),Start("excerpt33_"+str(n52))]
                text (str(n52)+"  ·  "+tr21(cn52,fr52)) align (.5,.5) size 19 color ("#fff9ed" if slot52==2 else "#26475b")
        hbox:
            pos (82,252)
            spacing 12
            for n48,art48,zh48,fr48 in picks48:
                button:
                    id ("scene48_"+str(n48))
                    xysize (176,258)
                    padding (0,0)
                    background Solid("#fffcf4")
                    hover_background Solid("#f0e2c6")
                    action [Hide("selections31"),Start("excerpt33_"+str(n48))]
                    fixed:
                        add Transform(art48,crop=(0,0,1280,440),xysize=(176,61)) pos (0,31)
                        add Solid("#d6bb8e") pos (15,132) xysize (146,1)
                        text ("P.  "+str(n48)) pos (15,152) size 17 color "#885229"
                        text tr21(zh48,fr48) pos (15,186) size 20 color "#193a51" xmaximum 149
        if persistent.pace35=="still":
            text tr21("静帧模式。请在设置里选择「自然」或「舒缓」观看动作。","Pour voir les gestes, choisissez Normal ou Lent dans les réglages.") pos (84,546) size 18 color "#825429"
        else:
            text tr21("从第 248 页读到章末。飞行员走远时，留意水壶里的声音。","À partir de la page 248, écoutez la gourde quand le pilote s’éloigne.") pos (84,546) size 18 color "#536b79"
        textbutton tr21("直达第 242 页  ·  放下水桶  →","Page 242  ·  Poser le seau  →") id "land49" pos (1196,533) xanchor 1.0 padding (18,10) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 18 action [Hide("selections31"),Start("excerpt33_242")]
    elif group33 == 9:
        text tr21("六年以后","Six ans après") pos (83,149) size 31 color "#193a51"
        text tr21("第二十七章    ·    10 页","Chapitre XXVII    ·    10 pages") pos (84,201) size 19 color "#73604c"
        textbutton tr21("277–282  ·  读到结尾","277–282  ·  Fin") id "last60" pos (545,153) xanchor 1.0 padding (15,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 20 action [Hide("selections31"),Start("excerpt33_277")]
        textbutton tr21("276  ·  忘画的皮带","276  ·  La courroie oubliée") id "strap58" pos (875,153) xanchor 1.0 padding (18,13) background Solid("#eae4d5") hover_background Solid("#e7d5b6") text_color "#26475b" text_size 21 action [Hide("selections31"),Start("excerpt33_276")]
        textbutton tr21("273  ·  六年以后  →","273  ·  Six ans après  →") id "read45" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"),Start("excerpt33_273")]
        hbox:
            pos (82,259)
            spacing 24
            for start37,last37,chapter37,cover37,zh37,fr37 in picks45:
                button:
                    id ("scene45_"+str(start37))
                    action [Hide("selections31"), Start("excerpt33_"+str(start37))]
                    padding (0,0)
                    xysize (356,295)
                    background Solid("#fffbf1")
                    hover_background Solid("#f0e3c8")
                    fixed:
                        add Transform(cover37,crop=(0,0,1280,460),xysize=(356,128)) ypos 14
                        add Solid("#d6bb8e") pos (19,158) xysize (318,1)
                        text (chapter37+"     /     "+("p. %d"%start37 if start37==last37 else "p. %d – %d"%(start37,last37))) pos (19,180) size 17 color "#895326"
                        text tr21(zh37,fr37) pos (18,216) size 24 color "#183950" xmaximum 323
    elif group33 == 8:
        text tr21("最后的告别","Le dernier adieu") pos (83,149) size 31 color "#193a51"
        text tr21("第二十六章末尾    ·    7 页","Fin du chapitre XXVI    ·    7 pages") pos (84,201) size 19 color "#73604c"
        textbutton tr21("270  ·  四根小刺","270  ·  Quatre petites épines") id "thorns57" pos (845,153) xanchor 1.0 padding (18,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"),Start("excerpt33_270")]
        textbutton tr21("266  ·  他握住了我的手  →","266  ·  Il m’a pris la main  →") id "read44" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"),Start("excerpt33_266")]
        hbox:
            pos (82,259)
            spacing 24
            for start37,last37,chapter37,cover37,zh37,fr37 in picks44:
                button:
                    id ("scene44_"+str(start37))
                    action [Hide("selections31"), Start("excerpt33_"+str(start37))]
                    padding (0,0)
                    xysize (356,295)
                    background Solid("#fffbf1")
                    hover_background Solid("#f0e3c8")
                    fixed:
                        add Transform(cover37,crop=(0,0,1280,460),xysize=(356,128)) ypos 14
                        add Solid("#d6bb8e") pos (19,158) xysize (318,1)
                        text (chapter37+"     /     "+("p. %d"%start37 if start37==last37 else "p. %d – %d"%(start37,last37))) pos (19,180) size 17 color "#895326"
                        text tr21(zh37,fr37) pos (18,216) size 24 color "#183950" xmaximum 323
    elif group33 == 7:
        text tr21("会笑的星星","Les étoiles qui rient") pos (83,149) size 31 color "#193a51"
        text tr21("第二十六章中段    ·    5 页","Chapitre XXVI    ·    5 pages") pos (84,201) size 19 color "#73604c"
        textbutton tr21("262  ·  笑声里的小铃铛","262  ·  Les grelots du rire") id "bells55" pos (864,153) xanchor 1.0 padding (18,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"),Start("excerpt33_262")]
        textbutton tr21("从第 261 页连读  →","Lire dès la page 261  →") id "read43" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#eae4d5") hover_background Solid("#e7d5b6") text_color "#26475b" text_size 21 action [Hide("selections31"),Start("excerpt33_261")]
        hbox:
            pos (82,259)
            spacing 24
            for start37,last37,chapter37,cover37,zh37,fr37 in picks43:
                button:
                    id ("scene43_"+str(start37))
                    action [Hide("selections31"), Start("excerpt33_"+str(start37))]
                    padding (0,0)
                    xysize (356,295)
                    background Solid("#fffbf1")
                    hover_background Solid("#f0e3c8")
                    fixed:
                        add Transform(cover37,crop=(0,0,1280,460),xysize=(356,128)) ypos 14
                        add Solid("#d6bb8e") pos (19,158) xysize (318,1)
                        text (chapter37+"     /     "+("p. %d"%start37 if start37==last37 else "p. %d – %d"%(start37,last37))) pos (19,180) size 17 color "#895326"
                        text tr21(zh37,fr37) pos (18,216) size 24 color "#183950" xmaximum 323
    elif group33 == 6:
        text tr21("墙那边的回答","La réponse derrière le mur") pos (83,149) size 31 color "#193a51"
        text tr21("第二十六章开篇    ·    8 页","Début du chapitre XXVI    ·    8 pages") pos (84,201) size 19 color "#73604c"
        textbutton tr21("259  ·  我家更远","259  ·  Plus loin") id "home54" pos (865,153) xanchor 1.0 padding (21,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"),Start("excerpt33_259")]
        textbutton tr21("从第 253 页连读  →","Lire dès la page 253  →") id "read42" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#eae4d5") hover_background Solid("#e7d5b6") text_color "#26475b" text_size 21 action [Hide("selections31"),Start("excerpt33_253")]
        hbox:
            pos (82,259)
            spacing 24
            for start37,last37,chapter37,cover37,zh37,fr37 in picks42:
                button:
                    id ("scene42_"+str(start37))
                    action [Hide("selections31"), Start("excerpt33_"+str(start37))]
                    padding (0,0)
                    xysize (356,295)
                    background Solid("#fffbf1")
                    hover_background Solid("#f0e3c8")
                    fixed:
                        add Transform(cover37,crop=(0,0,1280,460),xysize=(356,128)) ypos 14
                        add Solid("#d6bb8e") pos (19,158) xysize (318,1)
                        text (chapter37+"     /     p. %d – %d"%(start37,last37)) pos (19,180) size 17 color "#895326"
                        text tr21(zh37,fr37) pos (18,216) size 24 color "#183950" xmaximum 323
    elif group33 in (4,5):
        if group33 == 5:
            text tr21("沙漠中的井","Le puits du désert") pos (83,149) size 31 color "#193a51"
            text tr21("第二十五章    ·    14 页","Chapitre XXV    ·    14 pages") pos (84,201) size 19 color "#73604c"
            textbutton tr21("从第 239 页连读  →","Lire dès la page 239  →") id "read41" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"),Start("excerpt33_239")]
        else:
            text tr21("麦子的颜色","La couleur du blé") pos (83,149) size 31 color "#193a51"
            text tr21("第二十一章    ·    30 页","Chapitre XXI    ·    30 pages") pos (84,201) size 19 color "#73604c"
            textbutton tr21("从第 181 页连读  →","Lire dès la page 181  →") id "read39" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"),Start("excerpt33_181")]
        hbox:
            pos (82,262)
            spacing 24
            for num39,end39,art39,zh39,fr39 in (picks41 if group33==5 else picks39):
                button:
                    id (("scene41_" if group33==5 else "scene39_")+str(num39))
                    action [Hide("selections31"),Start("excerpt33_"+str(num39))]
                    padding (0,0)
                    xysize (261,257)
                    background Solid("#fffbf1")
                    hover_background Solid("#f0e3c8")
                    fixed:
                        add Transform(art39,crop=(0,0,1280,454),xysize=(261,93)) ypos 18
                        add Solid("#d6bb8e") pos (14,131) xysize (233,1)
                        text ("p. %03d – %03d" % (num39,end39)) pos (15,149) size 17 color "#865125"
                        text tr21(zh39,fr39) pos (14,188) size 21 xmaximum 235 color "#183950"
        text tr21("选一幅画，可以从那里接着读。","Choisissez une image pour commencer la lecture à cet endroit.") pos (84,548) size 18 color "#70604e"
    elif group33 == 3:
        if latest38==40:
            text tr21("五十三分钟","Cinquante-trois minutes") pos (83,149) size 29 color "#193a51"
            text tr21("第二十二至二十四章   ·   28 页","Chapitres XXII à XXIV   ·   28 pages") pos (84,201) size 19 color "#73604c"
            textbutton tr21("从第 211 页连读  →","Lire dès la page 211  →") id "read40" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"), Start("excerpt33_211")]
        elif latest38==38:
            text tr21("风、回声与玫瑰","Le vent et les roses") pos (83,149) size 31 color "#193a51"
            text tr21("第十八至二十章   ·   21 页","Chapitres XVIII à XX   ·   21 pages") pos (84,201) size 19 color "#73604c"
            textbutton tr21("从第 160 页连读  →","Lire dès la page 160  →") id "read38" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"), Start("excerpt33_160")]
        else:
            text tr21("从书桌到沙漠","Du livre au désert") pos (83,149) size 31 color "#193a51"
            text tr21("第十五至十七章   ·   27 页","Chapitres XV à XVII   ·   27 pages") pos (84,201) size 19 color "#73604c"
            textbutton tr21("从第 133 页连读  →","Lire dès la page 133  →") id "read37" pos (1196,153) xanchor 1.0 padding (23,13) background Solid("#25465b") hover_background Solid("#855427") text_color "#fff9ed" text_size 21 action [Hide("selections31"), Start("excerpt33_133")]
        hbox:
            pos (467,165) spacing 8
            for choice38,title38 in [(37,"XV – XVII"),(38,"XVIII – XX"),(40,"XXII – XXIV")]:
                textbutton title38 id ("group"+str(choice38)) text_size 19 text_color "#536b79" text_selected_color "#984816" text_selected_underline True text_hover_underline True action SetScreenVariable("latest38",choice38)
        hbox:
            pos (82,259)
            spacing 24
            for start37,last37,chapter37,cover37,zh37,fr37 in (picks40 if latest38==40 else picks38 if latest38==38 else picks37):
                button:
                    id ("pick37_"+str(start37))
                    action [Hide("selections31"), Start("excerpt33_"+str(start37))]
                    padding (0,0)
                    xysize (356,295)
                    background Solid("#fffbf1")
                    hover_background Solid("#f0e3c8")
                    fixed:
                        add Transform(cover37,crop=(0,0,1280,460),xysize=(356,128)) ypos 14
                        add Solid("#d6bb8e") pos (19,158) xysize (318,1)
                        text (chapter37+"     /     p. %d – %d"%(start37,last37)) pos (19,180) size 17 color "#895326"
                        text tr21(zh37,fr37) pos (18,216) size 24 color "#183950" xmaximum 323
    elif group33 == 0:
        grid 4 2:
            pos (82,150)
            spacing 24
            for n,end33,cover,zh,fr in focus33:
                button:
                    id ("focus33_"+str(n))
                    action [Hide("selections31"), Start("excerpt33_"+str(n))]
                    padding (0,0)
                    xysize (261,202)
                    background Solid("#fffbf1")
                    hover_background Solid("#f0e3c8")
                    fixed:
                        add scene31(cover)
                        add Solid("#d6bb8e") pos (15,101) xysize (230,1)
                        text tr21(zh,fr) pos (14,115) size 20 color "#183950" xmaximum 234
                        text ("p. %03d – %03d" % (n,end33)) pos (15,166) size 16 color "#815a32"
    else:
        grid 4 2:
            pos (82,157)
            xspacing 24
            yspacing 28
            for n,cover,zh,fr in (more311 if group33==1 else scenes31):
                button:
                    id ("pick31_"+str(n))
                    action [Hide("selections31"), Start("excerpt33_"+str(n))]
                    padding (0,0)
                    xysize (261,188)
                    background Solid("#fffaf0")
                    hover_background Solid("#f3e3c5")
                    fixed:
                        add scene31(cover)
                        add Solid("#d6bb8e") pos (15,102) xysize (228,1)
                        text tr21(zh,fr) pos (15,112) size 21 color "#183950" xmaximum 235
                        text ("p. %03d" % n) pos (15,150) size 17 color "#815a32"
    add Solid("#dfccac") pos (82,607) xysize (1116,1)
    text tr21("可一直读到书末。每次进入都会重新播放本段声音，正读书签保持不变。","Lisez librement au-delà de l’extrait. Les sons reprennent sans déplacer votre marque-page.") pos (84,635) size 19 color "#765531"

label excerpt33_12:
    $ enter33(12)
    jump ch02_s01_p001

label excerpt33_52:
    $ enter33(52)
    jump ch06_s01_p001

label excerpt33_193:
    $ enter33(193)
    jump ch21_s02_p005

label excerpt33_211:
    $ enter33(211)
    jump ch22_s01_p001

label excerpt33_232:
    $ enter33(232)
    jump ch24_s02_p002

label excerpt33_253:
    $ enter33(253)
    jump ch26_s01_p001

label excerpt33_2:
    $ enter33(2)
    jump ch01_s01_p002

label excerpt33_25:
    $ enter33(25)
    jump ch02_s03_p004

label excerpt33_43:
    $ enter33(43)
    jump ch04_s02_p004

label excerpt33_59:
    $ enter33(59)
    jump ch07_s01_p001

label excerpt33_72:
    $ enter33(72)
    jump ch08_s01_p005

label excerpt33_160:
    $ enter33(160)
    jump ch18_s01_p001

label excerpt33_171:
    $ enter33(171)
    jump ch19_s02_p003

label excerpt33_225:
    $ enter33(225)
    jump ch23_s02_p003

label excerpt33_36:
    $ enter33(36)
    jump ch04_s01_p001

label excerpt33_82:
    $ enter33(82)
    jump ch09_s02_p001

label excerpt33_98:
    $ enter33(98)
    jump ch11_s01_p001

label excerpt33_110:
    $ enter33(110)
    jump ch12_s02_p001

label excerpt33_200:
    $ enter33(200)
    jump ch21_s03_p005

label excerpt33_241:
    $ enter33(241)
    jump ch25_s01_p003

label excerpt33_252:
    $ enter33(252)
    jump ch25_s02_p008

label excerpt33_275:
    $ enter33(275)
    jump ch27_s01_p003

label excerpt33_1:
    $ enter33(1)
    jump ch01_s01_p001

label excerpt33_78:
    $ enter33(78)
    jump ch09_s01_p001

label excerpt33_123:
    $ enter33(123)
    jump ch14_s01_p001

label excerpt33_133:
    $ enter33(133)
    jump ch15_s01_p001

label excerpt33_143:
    $ enter33(143)
    jump ch16_s01_p001

label excerpt33_150:
    $ enter33(150)
    jump ch17_s01_p001

label excerpt33_166:
    $ enter33(166)
    jump ch19_s01_p001

label excerpt33_173:
    $ enter33(173)
    jump ch20_s01_p001

label excerpt33_181:
    $ enter33(181)
    jump ch21_s01_p001

label excerpt33_189:
    $ enter33(189)
    jump ch21_s02_p001

label excerpt33_204:
    $ enter33(204)
    jump ch21_s04_p001

label excerpt33_219:
    $ enter33(219)
    jump ch23_s01_p001

label excerpt33_226:
    $ enter33(226)
    jump ch24_s01_p001

label excerpt33_239:
    $ enter33(239)
    jump ch25_s01_p001

label excerpt33_242:
    $ enter33(242)
    jump ch25_s01_p004

label excerpt33_245:
    $ enter33(245)
    jump ch25_s02_p001

label excerpt33_248:
    $ enter33(248)
    jump ch25_s02_p004

label excerpt33_255:
    $ enter33(255)
    jump ch26_s01_p003

label excerpt33_258:
    $ enter33(258)
    jump ch26_s01_p006

label excerpt33_259:
    $ enter33(259)
    jump ch26_s02_p001

label excerpt33_261:
    $ enter33(261)
    jump ch26_s02_p003

label excerpt33_262:
    $ enter33(262)
    jump ch26_s02_p004

label excerpt33_263:
    $ enter33(263)
    jump ch26_s02_p005

label excerpt33_264:
    $ enter33(264)
    jump ch26_s02_p006

label excerpt33_266:
    $ enter33(266)
    jump ch26_s03_p001

label excerpt33_269:
    $ enter33(269)
    jump ch26_s03_p004

label excerpt33_270:
    $ enter33(270)
    jump ch26_s03_p005

label excerpt33_271:
    $ enter33(271)
    jump ch26_s03_p006

label excerpt33_273:
    $ enter33(273)
    jump ch27_s01_p001

label excerpt33_276:
    $ enter33(276)
    jump ch27_s01_p004

label excerpt33_277:
    $ enter33(277)
    jump ch27_s02_p001

label excerpt33_280:
    $ enter33(280)
    jump ch27_s02_p004

label excerpt33_11:
    $ enter33(11)
    jump ch01_s02_p006

label excerpt33_240:
    $ enter33(240)
    jump ch25_s01_p002

label excerpt33_183:
    $ enter33(183)
    jump ch21_s01_p003

label excerpt33_243:
    $ enter33(243)
    jump ch25_s01_p005
