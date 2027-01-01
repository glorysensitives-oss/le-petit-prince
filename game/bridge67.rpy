# A67 — plain-data bookmark. The legacy reader only tokenizes, never unpickles.
default persistent.origin67 = None
init 97 python:
    def library67():
        from pathlib import Path
        import os
        raw=os.environ.get("PP_READER67")
        if not raw:return None
        home=Path(raw).resolve()
        return home if home.drive.upper()=="D:" else None

    def legacy67(path):
        import pickletools, zlib
        if path.stat().st_size>1048576:return {}
        stream=zlib.decompressobj()
        raw=stream.decompress(path.read_bytes(),2097152)
        if not stream.eof:return {}
        keys=("leaf06","bookmark_b05","reading","pace35","finished46")
        # Ren'Py tracks change times first and references these keys again.
        memo={}
        fields={}
        last=None
        for op,arg,offset in pickletools.genops(raw):
            name=op.name
            if name=="STOP":break
            if name=="MEMOIZE":
                memo[len(memo)]=last
                continue
            if name in ("BINPUT","LONG_BINPUT"):
                memo[arg]=last
                continue
            if name in ("BINGET","LONG_BINGET"):value=memo.get(arg)
            elif name in ("SHORT_BINUNICODE","BINUNICODE","BINUNICODE8"):value=arg
            elif name in ("NEWTRUE","NEWFALSE"):value=name=="NEWTRUE"
            else:value=None
            if last in keys and value is not None:fields[last]=value
            last=value
        return fields

    def valid67(fields):
        # json.loads returns a standard dict, while Ren'Py rewrites dict
        # literals in the script into rollback-aware mappings.
        from collections.abc import Mapping
        if not isinstance(fields,Mapping):return False
        mark=fields.get("leaf06")
        if not isinstance(mark,str):return False
        row=next((x for x in idx63 if x[0]==mark),None)
        return row is not None and fields.get("bookmark_b05")==book_ids[max(0,row[1]-1)] and renpy.has_label(mark)

    def candidates67(home):
        import json
        shared=home/"bookmark-v1.json"
        if shared.is_file() and shared.resolve().parent==home:
            try:
                if shared.stat().st_size<=4096:
                    info=json.loads(shared.read_text(encoding="utf-8"))
                    if valid67(info) and info.get("edition")=="ELG-L06":
                        yield "ELG",info
            except (OSError,ValueError,TypeError):pass
        candidates=[]
        for tag in ("A68","A67","A66","A65","A64","A63","A62","L06"):
            folder=home/tag/"saves"/("PetitPrince-"+tag)
            for path in (folder/"persistent",folder/"sync"/"persistent"):
                try:
                    if path.is_file() and path.resolve().is_relative_to(home):
                        candidates.append((path.stat().st_mtime_ns,tag,path))
                except OSError:continue
        for _,tag,path in sorted(candidates,key=lambda item:item[0],reverse=True):
            try:
                info=legacy67(path)
                if valid67(info):yield tag,info
            except Exception as exc:
                renpy.log("Skip legacy bookmark "+tag+" "+type(exc).__name__)

    def start67():
        if persistent.bookmark_b05 in book_ids or persistent.leaf06:return
        try:
            home=library67()
            if not home:return
            for tag,fields in candidates67(home):
                persistent.bookmark_b05=fields["bookmark_b05"]
                persistent.leaf06=fields["leaf06"]
                persistent.finished46=fields.get("finished46") is True and fields["leaf06"]==idx63[-1][0]
                if fields.get("reading") in ("both","zh","fr"):persistent.reading=fields["reading"]
                if fields.get("pace35") in ("normal","slow","still"):persistent.pace35=fields["pace35"]
                persistent.origin67=tag
                renpy.save_persistent()
                break
        except (ValueError,OSError,RuntimeError) as exc:
            renpy.log("Bookmark import unavailable "+type(exc).__name__)

    def store67(done=False):
        import json, os, tempfile
        if excerpt33 is not None or main_menu or not persistent.leaf06:return
        signature=(persistent.leaf06,persistent.reading,persistent.pace35,done)
        if renpy.session.get("bookmark67")==signature:return
        info=dict(edition="ELG-L06",leaf06=persistent.leaf06,bookmark_b05=persistent.bookmark_b05,
                  reading=persistent.reading,pace35=persistent.pace35,finished46=done)
        if not valid67(info):return
        try:
            home=library67()
            if not home:return
            home.mkdir(parents=True,exist_ok=True)
            dest=home/"bookmark-v1.json"
            if dest.resolve().parent!=home:return
            with tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",dir=str(home),prefix="position-",suffix=".tmp",delete=False) as f:
                f.write(json.dumps(info,ensure_ascii=False)+"\n")
            os.replace(f.name,dest)
            renpy.session["bookmark67"]=signature
            persistent.origin67=None
        except (OSError,ValueError,RuntimeError) as exc:
            renpy.log("Shared bookmark unavailable "+type(exc).__name__)

    config.start_callbacks.append(start67)

screen help67():
    modal True
    zorder 195
    key "game_menu" action Hide("help67")
    add Solid("#162f4544")
    frame:
        align (.5,.5)
        xysize (896,550)
        padding (56,40)
        background Solid("#faf6ea")
        vbox:
            spacing 17
            text tr21("阅读指南","Guide de lecture") size 34 color "#183a50"
            add Solid("#d8bd93") xysize (784,1)
            for section67,body67 in [(tr21("翻页","Avancer"),tr21("单击画面或按空格键。双语、法语和中文共用同一处书签。","Cliquez ou appuyez sur Espace. Les trois modes partagent le même marque-page.")), (tr21("续读","Reprendre"),tr21("正读自动记到当前段。关闭后再打开，点「继续阅读」。片段选读不会移动正读书签。","Votre paragraphe est mémorisé. Choisissez « Reprendre » au retour. Les extraits ne déplacent pas le marque-page.")), (tr21("工具","Outils"),tr21("点「赏画」或按 H 收起文字，单击返回同一段。自动播放会暂停。「展开工具」可切换语言和存档。","« Image » ou H masque le texte et coupe la lecture auto. Un clic le rétablit. « Outils » permet de changer de langue et de sauvegarder.")), (tr21("选读","Extraits"),tr21("打开章节目录，选择「查找法文原文」。输入 199.1 或 206.3，可查看狐狸与葡萄园、玫瑰与毛毛虫。","Dans le sommaire, choisissez « Rechercher dans le texte ». Saisissez 199.1 ou 206.3 pour voir les illustrations."))]:
                hbox:
                    spacing 16
                    text section67 xsize 124 size 21 color "#885426"
                    text body67 xsize 640 size 20 line_spacing 3 color "#25465b"
        textbutton tr21("返回扉页","Retour") id "guide_close67" action Hide("help67") xalign 1.0 yalign 1.0 style "folio61"
