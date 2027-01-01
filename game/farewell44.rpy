# XXVI, last seven pages. The ground and horizon do not move.
init 29 python:
    import math as sand44

    # Integrate a rod pivoting about a planted foot. Stretch playback time,
    # keeping acceleration towards the ground and a single point of contact.
    def arc44():
        a,v=0.,.11
        angles=[a]
        dt=1./240.
        while a<1.36 and len(angles)<1200:
            v+=dt*1.5*9.81/1.16*sand44.sin(a+.041)
            a+=dt*v
            angles.append(min(a,1.36))
        return tuple(angles)
    arc_table44=arc44()

    class Figure44(renpy.Displayable):
        # Draw at four times final size. Local coordinates are in book pixels.
        def __init__(self,n,**kw):
            super(Figure44,self).__init__(**kw)
            self.n=n
            self.head=Transform("images/characters/prince/prince_profile.png",crop=(284,77,158,147))
        def visit(self):return [self.head]
        def per_interact(self):renpy.redraw(self,0.)
        def render(self,width,height,st,at):
            t=time36(self.n)
            t=0. if t is None else t
            u=min(1.,max(0.,(t-.44)/2.63)) if self.n==272 else 0.
            z=u*(len(arc_table44)-1)
            i=int(z)
            a=arc_table44[i]+(arc_table44[min(i+1,len(arc_table44)-1)]-arc_table44[i])*(z-i)
            sine,cosine=sand44.sin,sand44.cos
            r=renpy.Render(896,728)
            cv=r.canvas()
            ink=(151,127,87,218)
            coat=(216,222,188,255)
            shadow=(193,203,165,255)
            gold=(247,202,109,255)
            def loc(o,x,y,angle):
                return (o[0]+x*cosine(angle)-y*sine(angle),o[1]+x*sine(angle)+y*cosine(angle))
            def pt(o,x,y,angle):
                px,py=loc(o,x,y,angle)
                return (round(px*4),round(py*4))
            def draw(o,angle,fill,ps,line=ink):
                path=[pt(o,x,y,angle) for x,y in ps]
                cv.polygon(fill,path)
                if line:
                    for a0,b0 in zip(path,path[1:]+path[:1]):cv.line(line,a0,b0,2)
            # Sand softens the shadow. The toe stays at (66,156).
            toe=(66.,156.)
            ankle=loc(toe,-7,-3,a*.82)
            knee=loc(ankle,1,-28,a-.035*sine(2*a))
            hip=loc(knee,.7,-29,a+.034*sine(2*a))
            lean=a+.058*sine(2*a)
            neck=loc(hip,0,-33,lean)
            # Narrow contact wash under the toe. No puff of sand on the descent.
            for w,depth,opacity in [(20.,2.1,29),(11.,1.1,48),(5.,.62,75)]:
                cx=-5.*cosine(a)
                draw(toe,.13,(171,131,78,opacity),[(cx-w,0),(cx-w*.47,-depth*.58),(cx,-depth),(cx+w,0),(cx+w*.31,depth*.7),(cx-3,depth)],None)
            draw(toe,a*.82,(183,150,110,255),[(-14,-6),(-7,-5),(-2,-3),(.4,-.7),(0,.2),(-4,.2),(-14,-1)])
            draw(hip,a,shadow,[(-3,-1),(6,-2),(7,22),(9,53),(4,54),(-3,52)])
            draw(hip,a,coat,[(-7,-2),(5,-1),(5,16),(3,31),(4,55),(-4,57),(-12,56),(-11,42),(-8,26)])
            draw(hip,a,(201,211,177,210),[(-7,1),(-5,21),(-10,53),(-11,54)],None)
            draw(hip,lean,coat,[(-7,0),(-8,-13),(-6,-26),(-3,-34),(4,-32),(8,-21),(9,-6),(7,0)])
            draw(hip,lean,gold,[(-6,-3),(8,-3),(7,0),(-6,0)])
            # The sleeve trails the shoulder. A loose scarf lags behind the collar.
            shoulder=loc(neck,-1,5,lean)
            arm=lean-.29*sine(a*1.85)
            wrist=loc(shoulder,-3,33,arm)
            draw(wrist,arm,(247,219,185,255),[(-2,-2),(2,-2),(3,4),(2,8),(0,9),(-2,7)])
            draw(shoulder,arm,coat,[(-4,-3),(2,-3),(4,8),(2,18),(3,32),(-8,34),(-9,32),(-6,17),(-5,5)])
            tail=lean-.66*sine(a*1.43)-.11*sine(u*6.28)
            draw(neck,tail,gold,[(-2,-1),(-10,-1),(-15,2),(-21,3),(-17,6),(-11,6),(-3,2)])
            head_angle=lean+.066*sine(a*2.1)
            head=Transform(self.head,zoom=.82,rotate=head_angle*180./sand44.pi,rotate_pad=True)
            face=renpy.render(head,896,728,st,at)
            hx,hy=pt(neck,4.3,-15.,head_angle)
            r.blit(face,(hx-face.width//2,hy-face.height//2))
            cv=r.canvas()
            draw(neck,lean,gold,[(-5,-3),(4,-2),(7,0),(5,4),(-5,2),(-6,0)])
            if self.n==272 and u<1.:renpy.redraw(self,.025)
            return r

    class Trace44(Panel311):
        def __init__(self,n,still,wide=None):
            super(Trace44,self).__init__(book_ids[n-1],still,[])
            self.n=n
            self.wide=wide
        def visit(self):
            return [self.rest]+([self.wide] if self.wide is not None else [])
        def render(self,width,height,st,at):
            n=self.n
            t=time36(n)
            def shot(img):return renpy.render(img,1280,720,st,at)
            if t is None:return shot(self.rest)
            out=renpy.Render(1280,720)
            if n==272:
                if t>=4.09:return shot(self.rest)
                out.blit(shot(self.wide),(0,0))
                if t>2.89:translucent35(out,shot(self.rest),ease35((t-2.89)/1.2))
            elif n==271:
                if t>=2.23:return shot(self.wide)
                out.blit(shot(self.rest),(0,0))
                if .99<t<1.29:
                    a=sand44.sin((t-.99)*sand44.pi/.30)
                    cv=out.canvas()
                    for x,y,x2,y2 in [(525,272,547,263),(547,263,555,257),(555,257,574,249),(574,249,585,245)]:
                        cv.line((211,146,33,round(204*a)),(x,y),(x2,y2),3)
                        cv.line((255,231,134,round(250*a)),(x,y-1),(x2,y2-1),2)
                if t>1.93:translucent35(out,shot(self.wide),ease35((t-1.93)/.30))
            else:
                if t>2.51:return shot(self.rest)
                out.blit(shot(self.rest),(0,0))
                if .58<t<2.47:
                    u=ease35((t-.58)/1.89)
                    a=round(164*sand44.sin(sand44.pi*u))
                    x,y=round(646-5*u),round(166+14*u)
                    cv=out.canvas()
                    cv.circle((136,168,177,a),(x,y),3)
                    cv.circle((255,254,240,a),(x-1,y-1),2)
            renpy.redraw(self,.025)
            return out

    def install44():
        global picks44
        walk="night44/A25_V29_01_v01.png"
        shoe="night44/A25_V29_05_v01.png"
        still=lambda n:plate_files[plate_ids[book_ids[n-1]]]
        hands=still(267)
        seated=still(269)
        palm=still(270)
        empty=still(272)
        well="plates/EX01-well.png"
        night=still(271)
        rose=("plates/A05-dome.png",(("trial25/rose_farewell_v02.png",397,94,.265),))
        def picture(f):return (f,())
        cuts={
            266:(.71,[(0.,picture(well)),(1.52,picture(walk))]),
            267:(.22,[(0.,picture(walk)),(1.03,picture(hands))]),
            268:(0.,[(0.,picture(still(268)))]),
            269:(0.,[(0.,picture(seated))]),
            270:(.83,[(0.,picture(palm)),(1.46,rose)]),
            271:(0.,[(0.,picture(shoe))]),
            272:(0.,[(0.,picture(empty))])}
        def wash(f):return Transform(f,mesh=True,shader="pp43.wash")
        def far(n):
            return Composite((1280,720),(0,0),wash(night),
                (588,164),Transform(Figure44(n),zoom=.25))
        for n,(soft,seq) in cuts.items():
            pg=book_ids[n-1]
            parts=[wash(view[0]) if view[0]==well else layers34(view) for t,view in seq]
            rest=parts[-1]
            if n in (271,272):
                scene=Trace44(n,rest,far(n))
            elif n==269:
                scene=Trace44(n,rest)
            elif len(parts)>1:
                scene=Page35(n,parts,[sec for sec,frame in seq],rest,soft)
            else:scene=rest
            stage34[n]=seq
            final34[pg]=rest
            scenes34[pg]=scene
            tag="farewell44p"+str(n)
            plate_files[tag]=seq[-1][1][0]
            plate_ids[pg]=tag
            roster14.pop(pg,None)
            renpy.image("plate "+tag,scene)
        picks44=[
            (266,268,"I",hands,"他握住了我的手","Il m’a pris la main"),
            (269,270,"II",seated,"四根小刺","Quatre petites épines"),
            (271,272,"III",empty,"沙地无声","Le silence du sable")]
        for n,fade in enumerate([.84,.12,.36,.48,.54,.61,.0,.92],266):
            before,pg=book_ids[n-2:n]
            pair=plate_ids[before],plate_ids[pg]
            if fade>0 and pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=fade
        for n,level in enumerate([.89,.97,.71,.44,.035],266):
            bed_curve36[book_ids[n-1]]=level
        waits35.update({266:3.87,267:3.12,268:3.49,269:3.79,270:4.53,271:4.37,272:5.81})
    install44()
