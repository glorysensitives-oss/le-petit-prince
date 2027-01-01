# Chapter XXVI. Five pages, one promise. Stars appear once and hold.
init 28 python:
    import math as orbit43
    class Light43(Panel311):
        def __init__(self,n,plate,marks):
            super(Light43,self).__init__(book_ids[n-1],plate,[])
            self.n=n
            self.marks=[(at,x,y,size,Transform("a29/A25_E04_0%d_v01.png"%kind,xysize=(size,size))) for at,x,y,size,kind in marks]
        def visit(self):
            return [self.rest]+[m[4] for m in self.marks]
        def render(self,width,height,st,at):
            t=time36(self.n)
            out=renpy.Render(1280,720)
            out.blit(renpy.render(self.rest,1280,720,st,at),(0,0))
            for start,x,y,size,star in self.marks:
                a=1. if t is None else min(1.,max(0.,(t-start)/.58))
                if not a:continue
                a=a*a*(3.-2.*a)
                out.blit(renpy.render(star if a==1. else Transform(star,alpha=a),size,size,st,at),(x-size//2,y-size//2))
            if self.n==265 and t is not None and 2.05<t<4.58:
                # Broken, horizontal reflection inside the ellipse of the bucket.
                s=t-2.05
                cv=out.canvas()
                for i in range(5):
                    u=(s-.093*i)/2.1
                    if 0.<u<1.:
                        a=orbit43.sin(orbit43.pi*u)
                        half=round((19-abs(2-i)*6)*a)
                        x=round(334+6*orbit43.sin(7*s+i*.9))
                        y=189+3*i
                        cv.line((255,249,205,int(228*a)),(x-half,y),(x+half,y),2)
                        cv.line((228,169,68,int(146*a)),(x-half//2,y+1),(x+half//2,y+1),1)
            if t is not None and t<{262:1.86,263:2.49,264:3.72,265:4.65}[self.n]:renpy.redraw(self,.04)
            return out
    # Leave the sand nearly white. Reuse the well from the preceding chapter.
    renpy.register_shader("pp43.wash",glsl=100,variables="""
        varying vec2 v_tex_coord;
    """,fragment_300="""
        float y43=v_tex_coord.y*720.;
        float wash43=(1.-smoothstep(0.,355.,y43))*(.71+.07*sin(v_tex_coord.x*11.+v_tex_coord.y*8.));
        gl_FragColor.rgb=mix(gl_FragColor.rgb,gl_FragColor.rgb*vec3(.76,.84,.97),wash43);
    """)
    renpy.register_shader("pp43.horizon",glsl=100,variables="""
        varying vec2 v_tex_coord;
    """,fragment_300="""
        float edge43=1.-smoothstep(.022,.207,v_tex_coord.y);
        gl_FragColor*=.85*edge43;
    """)
    def install43():
        global picks43
        sky="stars43/A25_V28_06_v01.png"
        dusk="plates/A23-dusk.png"
        well="plates/EX01-well.png"
        water="plates/EX02-074.png"
        def pose(i):
            return (dusk,(("a311/A31_W08_0%d_v01.png"%i,388,44,.52),))
        def bare(f):return (f,())
        def picture(shot):
            bg,people=shot
            if bg==dusk:
                name,x,y,z=people[0]
                return Composite((1280,720),(0,0),Transform(bg,xysize=(1280,720)),(x,y),Transform(name,zoom=z))
            if bg==well:
                return Composite((1280,720),(0,0),Transform(bg,mesh=True,shader="pp43.wash"),
                    (0,0),Transform(dusk,xysize=(1280,720),mesh=True,shader="pp43.horizon"))
            if bg==water:return Transform(bg,mesh=True,shader="pp43.wash")
            return renpy.displayable(bg)
        left=(1.16,415,185,30,6)
        right=(1.83,1044,152,34,5)
        spread=[(0.,840,79,46,5),(0.,415,185,30,6),(0.,1044,152,34,5)]
        marks={262:[(1.22,840,79,46,5)],263:[(0.,840,79,46,5),left,right],
            264:spread+[(1.54,275,117,61,6),(1.87,626,99,39,5),(2.51,921,178,30,6),(3.03,753,218,28,5)],
            265:[(2.05,333,194,24,5)]}
        cuts={
            261:(.53,[(0.,bare(sky)),(1.69,pose(1))]),
            262:(0.,[(0.,pose(2)),(1.06,pose(4)),(1.94,pose(2))]),
            263:(0.,[(0.,pose(2)),(.69,pose(3))]),
            264:(.30,[(0.,pose(3)),(.62,pose(4)),(1.49,bare(well))]),
            265:(.52,[(0.,pose(5)),(1.62,bare(water))])}
        for n,(soft,seq) in cuts.items():
            pg=book_ids[n-1]
            parts=[picture(shot) for _,shot in seq]
            rest=parts[-1]
            scene=Page35(n,parts,[sec for sec,frame in seq],rest,soft)
            if n in marks:
                rest=Light43(n,rest,marks[n])
                scene=Light43(n,scene,marks[n])
            stage34[n]=seq
            final34[pg]=rest
            scenes34[pg]=scene
            tag="stars43p"+str(n)
            plate_files[tag]=seq[-1][1][0]
            plate_ids[pg]=tag
            roster14.pop(pg,None)
            renpy.image("plate "+tag,scene)
        picks43=[
            (261,262,"I",sky,"一年前的夜空","Le ciel d’il y a un an"),
            (263,263,"II",picture(pose(3)),"猜猜是哪一颗","Laquelle est la mienne ?"),
            (264,265,"III",final34[book_ids[263]],"井上的小铃铛","Les grelots du puits")]
        for n,fade in enumerate([.72,.19,.15,.22,.52,.87],261):
            before,pg=book_ids[n-2:n]
            pair=plate_ids[before],plate_ids[pg]
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=fade
        for n,level in {262: (-30.91, -20.0, 0.0, 0.225, 0.65), 264: (-43.55, -21.0, 0.0, 0.525, 4.1)}.items():
            key="A43_"+str(n)
            f="audio/"+key+".wav"
            fx10[book_ids[n-1]]=key
            level35[f]=level
            action_gain35[f]=1.
        beat35.update({262:1.26,264:1.02})
        pan35.update({262:-.11,264:-.04})
        well_air="A25_H04_04_v02"
        for n,level in [(264,.39),(265,.76)]:
            pg=book_ids[n-1]
            amb10[pg]=(well_air,.82)
            bed_curve36[pg]=level
            scores311.setdefault(tracks11[zones11[pg]],1.)
        exit37[book_ids[265]]=1.16
        waits35.update({261:3.68,262:3.15,263:3.47,264:4.96,265:5.14})
    install43()
