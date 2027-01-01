# The horizon and the reading area stay fixed throughout XVIII–XX.
init 23 python:
    import math as math38
    picks38=[
        (160,165,"XVIII","plates/A25_V18_02_v01.png","风里的三瓣花","La fleur à trois pétales"),
        (166,172,"XIX","a34/A32_W19_03_v01.png","山那边的回答","La voix de la montagne"),
        (173,180,"XX","plates/A25_V20_04_v01.png","五千朵玫瑰","Cinq mille roses")]
    levels38={'petals': [3.8, -16.6, -40.29, 0.05, 0.625, 3.5500000000000003], 'garden': [3.5, -15.7, -40.51, 0.025, 0.2, 3.25], 'stone': [3.12, -14.6, -80.1, 0.35000000000000003, 0.35000000000000003, 1.8], 'return': [3.68, -21.5, -36.59, 0.225, 0.4, 2.975]}
    # The hinge stays on the right. Only the wooden leaf occludes the roses.
    renpy.register_shader("pp38.garden",glsl=100,variables="""
        uniform vec2 u_time38;
        varying vec2 v_tex_coord;
        uniform sampler2D tex0;
    """,fragment_300="""
        vec2 p38=v_tex_coord*vec2(1280.,720.);
        float n38=u_time38.x;
        float t38=u_time38.y;
        vec4 ink38=gl_FragColor;
        if(n38==174. && t38<1.94){
            float rest38=1.-smoothstep(.42,1.94,t38);
            float edge38=987.-34.*rest38;
            float reveal38=smoothstep(edge38-.75,edge38+.75,p38.x)*(1.-smoothstep(1134.,1144.,p38.x))*(1.-smoothstep(380.,406.,p38.y));
            float board38=987.+(p38.x-edge38)*157./(1144.-edge38);
            vec4 wood38=texture2D(tex0,vec2(board38/1280.,v_tex_coord.y));
            ink38.rgb=mix(ink38.rgb,wood38.rgb,reveal38);
            float shade38=(1.-smoothstep(1.,19.,abs(p38.x-edge38)))*rest38*(1.-smoothstep(367.,399.,p38.y));
            ink38.rgb*=1.-.098*shade38;
        } else if(n38==176.){
            // Resolve the near blooms first, ending on the untouched original wash.
            float rose38=smoothstep(.044,.155,ink38.r-ink38.g);
            float wait38=.2+(360.-p38.y)*.005+.00042*abs(p38.x-630.);
            float depth38=(1.-smoothstep(wait38,wait38+.89,t38))*smoothstep(0.,72.,p38.y);
            ink38.rgb=mix(ink38.rgb,vec3(.989,.965,.919),rose38*depth38*.77);
        } else if(n38==169. || n38==171.){
            float u38=(n38==169.?1.-p38.x/1280.:p38.x/1280.);
            float h38=213.+52.*sin(5.*u38+.3);
            float band38=1.-smoothstep(.0,96.,abs(p38.y-h38));
            float veil38=(1.-smoothstep(.02,.29,abs(u38-(t38-.21)/1.62)))+.7*(1.-smoothstep(.0,.27,abs(1.-u38-(t38-1.35)/1.72)));
            ink38.rgb=mix(ink38.rgb,vec3(.991,.969,.933),veil38*band38*.39);
        }
        gl_FragColor=ink38;
    """)
    class Local38:
        def __init__(self,n):self.n=n
        def __call__(self,tr,st,at):
            t=time36(self.n)
            tr.u_time38=(float(self.n),9. if t is None else t)
            if t is None:return .10 if not still35() and hold31.page!=book_ids[self.n-1] else None
            return .033 if t<3.55 else None

    class Air38(Panel311):
        def __init__(self,n,base):
            super(Air38,self).__init__(book_ids[n-1],base,[])
            self.n=n
        def render(self,width,height,st,at):
            frame=renpy.Render(1280,720)
            frame.blit(renpy.render(self.rest,1280,720,st,at),(0,0))
            n,t=self.n,time36(self.n)
            if t is None or t>3.75:return frame
            cv=frame.canvas()
            if n in (163,165,173):
                # Small grains passing the rooted flower, or falling behind a heel.
                x,y,reach,count={163:(240,275,445,31),165:(87,291,174,11),173:(309,376,-103,13)}[n]
                for j in range(count):
                    u=(t-.24-(j%10)*.077-j*.013)/1.01
                    if 0.<u<1.:
                        z=math38.sin(math38.pi*u)
                        px=round(x+(j*59)%152+reach*(u*u*(3.-2.*u)))
                        py=round(y+(j*33)%23-(11+(j*19)%26)*z)
                        cv.line((188,139,77,round((71+12*(j%5))*z)),(px,py),(px+j%5+1,py),1)
            elif n==166:
                # Loose shale falls from the handhold.
                for j in range(6):
                    u=t-.51-j*.081
                    if 0.<u<.92:
                        x=int(965-38*u-9*j)
                        y=int(126+j*6+14*u+322*u*u)
                        cv.polygon((142,112,81,int(163*min(1.,(.92-u)*3))),[(x,y),(x+3+j%2,y-1),(x+2,y+2+j%3)])
            elif n in (175,180):
                # A petal turns and settles; a single tuft moves before the fox enters.
                if n==175:
                    u=max(0.,min(1.,(t-.33)/2.18))
                    x=round(598-108*u+15*math38.sin(9*u))
                    y=round(254+78*u**1.45)
                    d=round(6*math38.cos(10*u))
                    alpha=int(197*math38.sin(math38.pi*u)**.5)
                    if alpha>0:
                        cv.polygon((223,117,94,alpha),[(x-d,y-2),(x+2,y-4),(x+d,y),(x+2,y+5),(x-2,y+3)])
                else:
                    u=(t-1.74)/.96
                    if 0.<u<1.:
                        for j in range(6):
                            x=837+j*7
                            tip=int(6+12*math38.sin(u*6.28-j*.33))
                            cv.polygon((147,157,94,int(141*math38.sin(math38.pi*u))),[(x,392),(x+tip,381-j%3*3),(x+3,392)])
            renpy.redraw(self,.032)
            return frame

    def install38():
        # The rightmost flat rock of the left cliff runs from x=271 to x=318 at y=190.
        roster14[book_ids[170]]=(("step311_W06_01",291,192,.253,303,687),)
        for n in (175,177,178):
            item=roster14[book_ids[n-1]][0]
            roster14[book_ids[n-1]]=((item[0],419,333,.35,360,687),)
        def gesture(n,takes):
            pg=book_ids[n-1]
            path=ready14[roster14[pg][0][0]]
            cues31[pg,path]=[(sec,art311[key]) for sec,key in takes]
        gesture(162,[(.68,"W05_01")])
        gesture(163,[(.33,"W05_02"),(.66,"W05_03"),(1.42,"W05_04"),(1.69,"W05_03"),(1.92,"W05_01")])
        gesture(164,[(.64,"W05_05")])
        gesture(177,[(.87,"W06_02")])
        gesture(178,[(1.08,"W06_03")])
        for n in (163,165,166,169,171,173,174,175,176,180):
            pg=book_ids[n-1]
            bg=plate_files[plate_ids[pg]]
            base=renpy.displayable(bg)
            if n in (169,171,174,176):
                scene=Transform(base,mesh=True,shader='pp38.garden',function=Local38(n),u_time38=(float(n),9.))
            else:
                scene=Air38(n,base)
            tag="valley38p"+str(n)
            plate_ids[pg]=tag
            plate_files[tag]=bg
            renpy.image("plate "+tag,scene)
        for n,duration in [(160,.42),(161,.24),(162,.35),(165,.52),(166,.36),(167,.16),(168,.48),(169,.43),(170,.31),(171,.50),(172,.65),(173,.55),(174,.26),(175,.31),(176,.48),(177,.54),(179,.37),(180,.58),(181,.24)]:
            prev,pg=book_ids[n-2:n]
            pair=plate_ids[prev],plate_ids[pg]
            if pair[0]==pair[1]:continue
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=duration
        for n,key,gain in [(163,"petals",.89),(167,"stone",.57),(171,"return",.76),(174,"garden",.87)]:
            path="audio/A38_"+key+".wav"
            length,peak,high,on,accent,off=levels38[key]
            fx10[book_ids[n-1]]=path[6:-4]
            level35[path]=(high,peak,on,accent,off)
            action_gain35[path]=gain
        beat35.update({163:.82,166:.56,167:.74,171:.68,174:.52})
        # Fade the wind away after the last response. Leave the crying page silent.
        for n in (168,169,170,171):
            pg=book_ids[n-1]
            amb10[pg]=("AMB_air",.58)
            song=tracks11.get(zones11.get(pg))
            if song:scores311.setdefault(song,1.)
        bed_curve36.update({book_ids[n-1]:v for n,v in [(160,.63),(161,.5),(162,.72),(163,.91),(164,.67),(165,.4),(168,.65),(169,.81),(170,.62),(171,.32),(173,.67),(174,.59),(175,.83),(176,1.),(177,.74),(178,.57),(179,.33)]})
        attack37.update({tracks11[zones11[book_ids[n-1]]]:v for n,v in [(166,1.23),(173,1.46)]})
        exit37.update({book_ids[169]:.81,book_ids[178]:.97})
        waits35.update({162:1.25,163:2.72,164:1.36,165:2.32,166:1.98,167:2.72,168:2.22,169:3.46,170:2.22,171:3.78,172:2.4,173:1.97,174:2.77,175:2.67,176:3.15,177:1.73,178:2.4,179:2.61,180:3.47})
    install38()
