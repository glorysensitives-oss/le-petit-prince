# An in-page mixer leaves the book on the same statement and keeps its cue.
screen listening61():
    modal True
    zorder 181
    on "show" action Function(stop_book_playback)
    key "game_menu" action Hide("listening61")
    button:
        xfill True yfill True
        background Solid("#1a30401f")
        action Hide("listening61")
    frame:
        pos (714,57)
        xysize (466,358)
        padding (32,22)
        background Solid("#fff9ed")
        fixed:
            $ mute61 = preferences.get_mute("music") and preferences.get_mute("sfx")
            text tr21("声音","Son") size 25 color "#1c3b50"
            textbutton tr21("返回","Retour") id "listen_back61" xalign 1.0 ypos -5 style "folio61" action Hide("listening61")
            add Solid("#d4b380") pos (0,44) xysize (402,1)
            for i61,lab61,pref61 in [(0,tr21("背景音乐","Musique"),"music volume"),(1,tr21("音效总控","Effets et ambiance"),"sound volume"),(2,tr21("环境声","Ambiance"),None)]:
                text (lab61 if pref61 else lab61+"    "+str(int(persistent.ambience19))+" %") pos (0,58+66*i61) size 19 color "#1c3b50"
                if pref61:
                    bar value Preference(pref61) id ("volume61_"+str(i61)) pos (0,89+66*i61) style "slider61"
                else:
                    bar value FieldValue(persistent,"ambience19",range=100,step=1,style="slider",action=Function(apply_ambience19)) id "air61" pos (0,221) style "slider61"
            textbutton (tr21("恢复声音","Rétablir le son") if mute61 else tr21("全部静音","Tout couper")) style "folio61" id "mute61" pos (-4,262) text_color "#875225" action Preference("all mute","toggle")
            textbutton tr21("更多设置","Réglages") id "settings61" xalign 1.0 ypos 262 style "folio61" action [Hide("listening61"),ShowMenu("preferences")]

style slider61 is bar:
    xysize (402,17)
    left_bar Solid("#456578")
    right_bar Solid("#e7dbc6")
    thumb Solid("#ac6c38", xsize=10, ysize=17)
    thumb_offset 5
