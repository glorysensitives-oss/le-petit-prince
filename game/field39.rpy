# Chapter XXI. Actors change their own pose. The frame and horizon never move.
init 24 python:
    import math as trig39
    picks39=[
        (181,188,art34[202],"苹果树下","Sous le pommier"),
        (189,192,"season017/A25_V22_02_v01.png","金色的麦浪","Le blé doré"),
        (193,203,final34[book_ids[198]],"四点钟的约定","À quatre heures"),
        (204,210,art34[245],"临别的秘密","Le secret du renard")]

    class Breeze39(Panel311):
        def __init__(self,n,base):
            super(Breeze39,self).__init__(book_ids[n-1],base,[])
            self.n=n
        def visit(self):
            return [self.rest]
        def render(self,width,height,st,at):
            n=self.n
            t=time36(n)
            out=renpy.Render(1280,720)
            out.blit(renpy.render(self.rest,1280,720,st,at),(0,0))
            if t is None:return out
            if n==181:
                if t>=3.66:return out
                u=max(0.,min(1.,(t-.54)/3.03))
                if 0.<u<1.:
                    # One leaf falls away from the cluster above the hiding place.
                    a=trig39.sin(u*trig39.pi)
                    x=round(1003-102*u+24*trig39.sin(13*u)*a)
                    y=round(170+195*u-7*a*trig39.sin(12*u))
                    angle=1.24+1.8*trig39.sin(10*u)
                    dx,dy=trig39.cos(angle),trig39.sin(angle)
                    pts=[]
                    for v,w in ((-11,0),(-5,3),(1,4.2),(8,2),(12,0),(6,-2),(0,-4),(-7,-3)):
                        h=w*(.36+.64*abs(trig39.cos(10*u)))
                        pts.append((round(x+v*dx-h*dy),round(y+v*dy+h*dx)))
                    cv=out.canvas()
                    cv.polygon((163,151,79,int(190*min(1.,a*3.))),pts)
                    cv.line((131,113,67,int(157*a)),pts[0],pts[4],1)
            else:
                if t>4.3:return out
                cv=out.canvas()
                # Loose husks lift in a travelling gust. At the farewell the gust comes back.
                for i in range(7 if n==191 else 4):
                    u=(t-.43-.21*i)/2.42 if n==191 else (t-.83-.24*i)/2.68
                    if not 0.<u<1.:continue
                    env=trig39.sin(trig39.pi*u)
                    if n==191:
                        x0,y0=675-(i*97)%238,62+(i*41)%174
                        drift=-220-8*i
                    else:
                        x0,y0=398+(i*63)%166,141+(i*37)%86
                        drift=185+13*i
                    x=round(x0+drift*(.5*u+.5*u*u))
                    y=round(y0+97*u*u-env*(19+i*4+7*trig39.sin(8*u+i)))
                    dx=round((4+i%3)*trig39.cos(8*u+i))
                    dy=round(3*trig39.sin(8*u+i))
                    cv.polygon((210,150,56,int(171*env)),[(x-dx,y-dy),(x+1,y-2),(x+dx,y+dy),(x-1,y+1)])
            renpy.redraw(self,.033)
            return out

    renpy.register_shader("pp39.harvest",glsl=100,variables="""
        varying vec2 v_tex_coord;
        uniform vec2 u_field39;
    """,fragment_300="""
        vec2 p39=v_tex_coord*vec2(1280.,720.);
        float t39=u_field39.x;
        float mode39=u_field39.y;
        float d39=mode39>200.?p39.x-(30.+213.*t39):p39.x-(1100.-307.*t39);
        float gold39=smoothstep(.11,.30,gl_FragColor.r-gl_FragColor.b);
        float breeze39=1.-smoothstep(0.,217.,abs(d39));
        float area39=(1.-smoothstep(310.,360.,p39.y))*(mode39>200.?1.-smoothstep(530.,635.,p39.x):1.);
        gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.,.927,.643),.49*gold39*area39*breeze39);
    """)
    class Sheen39:
        def __init__(self,n):self.n=n
        def __call__(self,tr,st,at):
            t=time36(self.n)
            tr.u_field39=(9. if t is None else t,float(self.n))
            if t is None:return .12 if hold31.page!=book_ids[self.n-1] and not still35() else None
            return .04 if t<4.4 else None

    def install39():
        def picture(key):return (key,())
        def full(n):return plate_files[plate_ids[book_ids[n-1]]]
        apple="season017/A25_V21_"
        prince="season017/A25_T04_"
        fox="season017/A25_T07_"
        seated=(prince+"03_v01.png",93,-52,.41)
        leaning=(prince+"04_v01.png",93,-52,.41)
        ears=(fox+"02_v01.png",816,183,.211)
        listening=(fox+"03_v01.png",816,183,.211)
        down=(211,667,-113,.472)
        profile=("images/characters/prince/prince_profile.png",446,86,.395)
        reply=(prince+"06_v01.png",455,97,.259)
        meadow="plates/A05-wheat.png"
        scenes={
            181:[(0.,picture(201))],
            182:[(0.,picture(apple+"02_v01.png")),(.93,picture(202))],
            183:[(0.,picture(apple+"03_v01.png")),(.8,picture(203))],
            184:[(0.,picture(204)),(1.16,picture(apple+"04_v01.png"))],
            185:[(0.,picture(apple+"05_v01.png"))],
            186:[(0.,picture(205))],
            187:[(0.,picture("plates/A25_V21_06_v02.png")),(1.58,(231,(seated,ears))),(2.49,(231,(leaning,ears)))],
            188:[(0.,(231,(leaning,ears))),(.81,(231,(leaning,down))),(1.71,(231,(seated,down)))],
            189:[(0.,picture(full(189)))],
            190:[(0.,(meadow,(profile,ears))),(.94,(meadow,(profile,listening))),(2.11,picture(full(190)))],
            191:[(0.,picture(full(191)))],
            192:[(0.,(meadow,(profile,listening))),(1.17,(meadow,(reply,listening)))],
            210:[(0.,picture(full(210)))]}
        for n,seq in scenes.items():
            pg=book_ids[n-1]
            parts=[layers34(frame) for sec,frame in seq]
            rest=parts[-1]
            scene=Page35(n,parts,[sec for sec,frame in seq],rest,0.) if len(parts)>1 else rest
            if n==181:scene=rig48(scene,181,"ears",3.55)
            if n==182:
                # Keep the same trunk as the child takes a step.
                right=rig48(parts[1],182,"peek",2.65)
                reach=Composite((1280,720),(0,0),right,(0,0),Transform(parts[0],crop=(0,0,537,432)))
                scene=Page35(n,[reach,right],[0.,.93],rest,0.)
            if n in (181,191,210):
                scene=Breeze39(n,scene)
            if n in (191,210):
                scene=Transform(scene,mesh=True,shader="pp39.harvest",function=Sheen39(n),u_field39=(9.,float(n)))
            stage34[n]=seq
            final34[pg]=rest
            scenes34[pg]=scene
            tag="field39p"+str(n)
            bg=seq[-1][1][0]
            plate_files[tag]=art34.get(bg,bg)
            plate_ids[pg]=tag
            roster14.pop(pg,None)
            renpy.image("plate "+tag,scene)
        for n,fade in [(181,.35),(182,.16),(183,.11),(184,.22),(185,.18),(186,.17),(187,.19),(189,.41),(190,.29),(191,.47),(192,.31),(193,.51),(210,.78),(211,.36)]:
            before,pg=book_ids[n-2:n]
            pair=plate_ids[before],plate_ids[pg]
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=fade
        tree="A25_H03_02_v01"
        wheat="A25_H03_03_v01"
        for key,gain in [(tree,.62),(wheat,.45)]:
            beds311[key]=gain
            scale_bed35[key]=gain
        for n,level in [(181,.96),(182,.64),(183,.48),(184,.59),(185,.71),(186,.42),(187,.78),(188,.58),(189,.36),(190,.61),(191,1.),(192,.75),(210,.84)]:
            pg=book_ids[n-1]
            amb10[pg]=(tree if n<189 else wheat,.85 if n!=210 else .54)
            bed_curve36[pg]=level
            song=tracks11.get(zones11.get(pg))
            if song:scores311.setdefault(song,1.)
        beat35.update({183:.88,191:1.44})
        pan35.update({183:.36,191:.18})
        attack37.update({tracks11[zones11[book_ids[180]]]:1.34,tracks11[zones11[book_ids[188]]]:1.76})
        waits35.update({181:3.24,182:1.76,183:1.84,184:2.21,185:2.47,186:2.35,187:3.29,188:2.64,189:2.39,190:3.12,191:4.22,192:2.23,210:3.86})
    install39()
