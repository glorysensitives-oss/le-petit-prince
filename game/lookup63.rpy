# Independent text index. Original dialogue is still read from pages.rpy.
init 40 python:
    import json as json63, unicodedata as unicode63, re as re63
    def fold63(s):
        s = unicode63.normalize("NFKD",s.lower().replace("œ","oe").replace("æ","ae"))
        return re63.sub(r"[\W_]+","", "".join(c for c in s if not unicode63.combining(c)))
    with renpy.file("reader63.json") as f63:
        data63 = json63.loads(f63.read().decode("utf-8"))
    del f63
    idx63 = tuple((row[0], row[1], row[2], row[3], row[4], row[5], row[6], fold63(row[6])) for row in data63["text"])
    def matches63(query):
        query = query.strip()
        if not query:
            return []
        slot=query.upper()
        row=data63["art"].get(slot) or data63["score"].get(slot)
        if row and row.get("file"):
            return [i for i,t in enumerate(idx63) if t[0]==row["leaves"][0]]
        if re63.fullmatch(r"\d{1,3}\.\d{1,2}",query):
            pos, seg = map(int,query.split("."))
            return [i for i,r in enumerate(idx63) if r[1]==pos and r[2]==seg]
        if re63.fullmatch(r"#\d{1,3}",query):
            return [i for i,r in enumerate(idx63) if r[4]<=int(query[1:])<=r[5]]
        needle = fold63(query)
        if not needle:return []
        out=[]
        for i,row in enumerate(idx63):
            text=row[7]
            j=i+1
            while j<len(idx63) and idx63[j][3]==row[3] and len(text)<len(row[7])+len(needle)-1:
                text+=idx63[j][7]
                j+=1
            k=text.find(needle)
            if 0<=k<len(row[7]):out.append(i)
        return out
    def snippet63(i,query):
        row=idx63[i]
        original=" ".join(row[6].split())
        needle=fold63(query)
        numeric=re63.fullmatch(r"(?:#\d+|\d+\.\d+)",query.strip())
        numeric=numeric or query.strip().upper() in data63["art"] or query.strip().upper() in data63["score"]
        if not numeric and needle not in row[7] and i+1<len(idx63) and idx63[i+1][3]==row[3]:
            original+=" "+" ".join(idx63[i+1][6].split())
        positions=[pos for pos,c in enumerate(original) for _ in fold63(c)]
        k=-1 if numeric else fold63(original).find(needle)
        first=positions[k] if k>=0 else 0
        last=positions[k+len(needle)-1]+1 if k>=0 else 0
        start=max(0,min(len(original)-76,first-19))
        if start and " " in original[start:first]:
            start=original.index(" ",start,first)+1
        end=min(len(original),start+76)
        if end<len(original) and " " in original[max(start+54,last):end]:
            end=original.rindex(" ",max(start+54,last),end)
        part=original[start:end]
        if k>=0:
            part=original[start:first]+"{color=#a34b20}"+original[first:min(last,end)]+"{/color}"+original[min(last,end):end]
        return ("… " if start else "")+part.strip()+("…" if end<len(original) else "")
    def locator63(i):
        _,pg,seg,ch,lo,hi,_,_=idx63[i]
        name=tr21("第 %02d 章"%ch,"Ch. %02d"%ch) if ch else tr21("献词","Dédicace")
        return name+"   ·   %d.%d"%(pg,seg)+"      /      ELG  p. "+str(lo)+("–"+str(hi) if lo!=hi else "")
    def select63(i):
        renpy.session["target63"]=i

label found63:
    $ result63 = idx63[renpy.session["target63"]]
    $ enter33(max(1,result63[1]))
    if result63[1]:
        scene paper_b05
    else:
        scene bg title
    jump expression result63[0]

screen lookup63():
    modal True
    zorder 205
    default query63 = ""
    default offset63 = 0
    default for63 = ""
    key "game_menu" action Hide("lookup63")
    add Solid("#faf6ea")
    text tr21("查找法文原文","Rechercher dans le texte") pos (70,33) size 32 color "#18374c"
    textbutton tr21("返回目录","Sommaire") id "back63" action Hide("lookup63") pos (1205,31) xanchor 1.0 style "leaf21"
    add Solid("#efe5cf") pos (70,96) xysize (1140,55)
    input id "query63" value ScreenVariableInputValue("query63") pos (90,108) size 24 pixel_width 1080 length 72 font "DejaVuSans.ttf" color "#16384a" exclude "{}[]"
    $ results63=matches63(query63)
    $ start63=offset63 if for63==query63 and offset63<len(results63) else 0
    text tr21("法文可省略重音。画页 208.1　底本 #4　插画 A02　配乐 S14","Accents facultatifs. Passage 208.1   ·   PDF #4   ·   Illustration A02   ·   Musique S14") pos (73,163) size 17 color "#805a37"
    if not query63.strip():
        text tr21("从一句话回到书里","Retrouver un passage") pos (75,248) size 25 color "#193a51"
        vbox:
            pos (75,310)
            spacing 12
            for word63 in ("dessine-moi un mouton", "apprivoiser", "on ne voit bien qu’avec le cœur", "grelots"):
                textbutton word63 id ("sample63_"+word63[:3]) text_font "DejaVuSans.ttf" text_size 22 text_color "#8d5428" text_hover_underline True action [SetScreenVariable("query63",word63),SetScreenVariable("offset63",0)]
    elif not results63:
        text tr21("没有找到。试试更短的词组，或检查页码与段号。","Aucun résultat. Essayez une expression plus courte ou vérifiez le numéro.") pos (74,290) size 22 color "#6d5239"
    else:
        for slot63,ii63 in enumerate(results63[start63:start63+5]):
            button:
                id ("hit63_"+str(slot63))
                pos (70,203+slot63*81)
                xysize (1140,76)
                padding (14,6)
                background Solid("#fffaf0")
                hover_background Solid("#f1e4ca")
                action [Function(select63,ii63,_update_screens=False),Hide("lookup63"),Hide("book_index"),Start("found63") if main_menu else Jump("found63")]
                vbox:
                    spacing 4
                    text locator63(ii63) size 16 color "#935728"
                    text snippet63(ii63,query63) size 21 font "DejaVuSans.ttf" color "#1c384a" substitute False layout "nobreak"
    add Solid("#ceb58b") pos (70,623) xysize (1140,1)
    text tr21("点选结果进入选读，保留原来的正读书签。","Ouvrez un extrait sans déplacer votre marque-page.") pos (74,650) size 18 color "#385268"
    hbox:
        pos (1207,642)
        xanchor 1.0
        spacing 16
        if query63:
            textbutton tr21("清空","Effacer") id "clear63" style "leaf21" action [SetScreenVariable("query63",""),SetScreenVariable("offset63",0)]
        if start63:
            textbutton "‹" text_font "DejaVuSans.ttf" id "prev63" style "leaf21" action [SetScreenVariable("for63",query63),SetScreenVariable("offset63",start63-5)]
        if results63:
            text ("%d–%d / %d"%(start63+1,min(start63+5,len(results63)),len(results63))) yalign .5 size 19 color "#805a37"
        if start63+5<len(results63):
            textbutton "›" text_font "DejaVuSans.ttf" id "next63" style "leaf21" action [SetScreenVariable("for63",query63),SetScreenVariable("offset63",start63+5)]

# Optional artwork and one-shot music. Only explicitly staged paths are active.
init 41 python:
    art63 = {}
    enter_cue63 = {}
    inside63 = {}
    for slot63, row63 in data63["art"].items():
        if row63.get("file") and renpy.loadable(row63["file"]):
            for point63 in row63["leaves"]:
                art63[point63]=row63["file"]
    for slot63, row63 in data63["score"].items():
        if row63.get("file") and renpy.loadable(row63["file"]):
            enter_cue63[row63["leaves"][0]]=(slot63,row63["file"],row63["gain"])
            for point63 in row63["leaves"]:
                inside63[point63]=slot63
    def within65(retry):
        # After a short first line we can still enter on the next line, never later.
        return (retry and clock11.monotonic()<=retry[1] and
                leaf06 in data63["score"][enter_cue63[retry[0]][0]]["leaves"][:2])
    def attempt63(s,z,entry=None):
        change=enter_cue63.get(entry or leaf06)
        if not change or s.last63==leaf06:return False
        s.last63=leaf06
        name,path,gain=change
        stamp="score63_"+name
        if stamp in ledger33().m1_used:return False
        # Respect the previous piece, including a tail ending between two clicks.
        pos=renpy.music.get_pos("score11") if s.zone else None
        length=renpy.music.get_duration("score11") if pos is not None else None
        tail65=length and 0.<=length-pos<=5.8
        # One music channel. Hand over long, already established beds only at
        # these four narrative entrances. Let a natural last phrase finish.
        handoff66 = (name in ("S06","S12","S14","S16") and not tail65
            and s.zone==z and z and not s.cue63 and not s.hold and not s.pending
            and pos is not None and pos>=3.0 and renpy.music.get_playing("score11")
            and not renpy.is_skipping() and not renpy.in_rollback()
            and not preferences.get_mute("music") and preferences.get_volume("music")>0
            and not renpy.get_screen("study_card"))
        if not handoff66 and ((name in ("S01","S06") or tail65) and s.zone==z and not s.cue63 and not s.hold
            and not renpy.is_skipping() and not renpy.in_rollback() and not preferences.get_mute("music")
            and preferences.get_volume("music")>0):
            s.wait64=(leaf06, clock11.monotonic()+6.)
            return False
        use11(stamp)
        if not handoff66 and (s.zone or s.pending or s.hold or not z or renpy.music.get_playing("score11")
            or renpy.is_skipping() or renpy.in_rollback() or preferences.get_mute("music")
            or preferences.get_volume("music")<=0 or renpy.get_screen("study_card")):
            return False
        if handoff66:event11("handoff66-"+name)
        s.zone=z
        s.wait64=None
        s.cue63=name
        s.page=book_id
        s.started=clock11.monotonic()
        use11(z)
        renpy.music.set_pause(False,channel="score11")
        renpy.music.set_volume(.64 if accent35.lowered else 1,delay=0,channel="score11")
        renpy.music.play(path,channel="score11",relative_volume=gain,loop=False,fadeout=1.25 if handoff66 else 0,fadein={"S01":.72,"S06":.86,"S12":.91,"S14":.92,"S16":1.05}.get(name,.45))
        return True

transform from_seat63:
    alpha 0.0
    pause .38
    linear .22 alpha 1.0

transform to_window63:
    alpha 0.0
    pause .21
    linear .20 alpha 1.0
