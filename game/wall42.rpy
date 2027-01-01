# Chapter XXVI. The child stops moving before the pilot hears anything.
init 27 python:
    def install42():
        global picks42
        shoulder="wall42/A25_V28_02_v01.png"
        dusk="plates/A23-dusk.png"
        seat="images/characters/a23/prince_wall_seated_v01.png"
        a,b,c,d=["a31/A30_W03_0%d_v01.png"%i for i in range(1,5)]
        e,f,h,j,k=["a311/A31_W09_0%d_v01.png"%i for i in range(1,6)]
        def seated(p):return (dusk,((p,596,45,.5),))
        def image42(p):return (p,())
        def frame42(n,shot):
            if shot[0]!=dusk:return layers34(shot)
            # The line of the wall stays anchored as the wash deepens.
            tint={253:.65,254:.73,255:.83,256:.94,257:1.}[n]
            key,x,y,z=shot[1][0]
            return Composite((1280,720),(0,0),Solid("#faf6ea"),
                (0,0),Transform(dusk,xysize=(1280,720),alpha=tint),
                (x,y),Transform(key,zoom=z))
        cuts={
            253:(0.,[(0.,image42(shoulder))]+[(t,seated(p)) for t,p in
                [(1.06,seat),(1.29,e),(1.43,f),(1.58,a),(1.88,f),(2.04,e),(2.19,seat),(2.48,e),(2.63,f),(2.81,a)]]),
            254:(0.,[(0.,seated(a)),(.43,seated(e)),(.63,seated(h)),(1.12,seated(b))]),
            255:(0.,[(0.,seated(b)),(.51,seated(j)),(1.27,seated(c))]),
            256:(0.,[(0.,seated(c)),(.69,seated(k)),(1.18,seated(d))]),
            257:(0.,[(0.,seated(d))]),
            258:(.12,[(0.,image42(321)),(.79,image42(322)),(2.02,image42(323))]),
            259:(.26,[(0.,image42("trial25/wall_held_v01.png")),(1.43,image42(324))]),
            260:(.35,[(0.,image42("trial25/wall_embrace_v01.png")),(1.68,image42(325))])}
        for n,(soft,seq) in cuts.items():
            pg=book_ids[n-1]
            parts=[frame42(n,frame) for sec,frame in seq]
            rest=parts[-1]
            scene=Page35(n,parts,[sec for sec,frame in seq],rest,soft) if len(parts)>1 else rest
            stage34[n]=seq
            final34[pg]=rest
            scenes34[pg]=scene
            tag="wall42p"+str(n)
            bg=seq[-1][1][0]
            plate_files[tag]=art34.get(bg,bg)
            plate_ids[pg]=tag
            roster14.pop(pg,None)
            for key in list(cues31):
                if key[0]==pg:cues31.pop(key)
            renpy.image("plate "+tag,scene)
        picks42=[
            (253,254,"I",shoulder,"悬空的双脚","Les jambes dans le vide"),
            (255,257,"II",final34[book_ids[254]],"他在听谁说话？","Qui écoute-t-il ?"),
            (258,260,"III",art34[322],"像一只小鸟","Comme un oiseau")]
        for n,fade in enumerate([.62,.13,.17,.24,.14,.17,.44,.31,.66],253):
            before,pg=book_ids[n-2:n]
            pair=plate_ids[before],plate_ids[pg]
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=fade
        for n,level in enumerate([.94,.65,.29,.14],253):
            bed_curve36[book_ids[n-1]]=level
        fx10[book_ids[256]]="A25_F08_04_v01"
        beat35.update({253:1.61,257:1.04,258:.85})
        pan35.update({253:.28,257:-.48,258:.03})
        attack37[tracks11[zones11[book_ids[258]]]]=1.78
        waits35.update({253:3.74,254:2.67,255:3.77,256:3.18,257:3.39,258:3.37,259:2.95,260:3.54})
    install42()
