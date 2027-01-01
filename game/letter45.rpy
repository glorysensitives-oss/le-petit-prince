# XXVII. The bell is recalled twice. Nothing moves in the sky after the question.
init 30 python:
    def install45():
        global picks45
        before={n:plate_files[plate_ids[book_ids[n-1]]] for n in range(273,283)}
        friends="letter45/A25_V30_01_v01.png"
        tip="letter45/A30_W04_02_v01.png"
        latch="a311/A31_W11_03_v01.png"
        # A change of drawing, never a travelling lens.
        cuts={
            273:(.82,[(0.,before[273]),(2.05,friends)]),
            275:(.21,[(0.,latch),(.89,before[275])]),
            276:(.31,[(0.,before[276]),(1.24,tip)]),
            278:(.69,[(0.,before[275]),(1.55,before[278])])}
        for n in range(273,283):
            pg=book_ids[n-1]
            soft,seq=cuts.get(n,(0.,[(0.,before[n])]))
            parts=[layers34((f,())) for sec,f in seq]
            rest=parts[-1]
            scene=Page35(n,parts,[sec for sec,f in seq],rest,soft) if len(seq)>1 else rest
            stage34[n]=[(sec,(f,())) for sec,f in seq]
            final34[pg]=rest
            scenes34[pg]=scene
            tag="letter45p"+str(n)
            plate_files[tag]=seq[-1][1]
            plate_ids[pg]=tag
            roster14.pop(pg,None)
            renpy.image("plate "+tag,scene)
        picks45=[
            (273,275,"I",friends,"六年以后","Six ans après"),
            (276,279,"II",tip,"忘画的皮带","La courroie oubliée"),
            (280,282,"III",before[280],"请写信给我","Écrivez-moi")]
        for n,fade in enumerate([.98,.73,.68,.24,.39,.51,.46,.93,.65,.82],273):
            before_tag,pg=book_ids[n-2:n]
            pair=plate_ids[before_tag],plate_ids[pg]
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=fade
        for n,level in {275: (-42.77, -17.0, 0.0, 0.325, 3.5), 278: (-41.53, -25.11, 0.0, 0.175, 1.66)}.items():
            key="A45_"+str(n)
            f="audio/"+key+".wav"
            fx10[book_ids[n-1]]=key
            level35[f]=level
            action_gain35[f]=1.
        beat35.update({275:.81,276:.81,278:.44})
        pan35.update({275:0.,278:.14})
        exit37[book_ids[278]]=.38
        waits35.update({273:4.85,274:4.31,275:5.10,276:4.76,277:4.32,278:4.75,279:6.08,280:5.03,281:5.98,282:6.48})
    install45()
