# A37. The ink stays in the scanned drawings. The travelling light, page and dust are procedural.
default persistent.fixed37 = False
init 22 python:
    # Four intentional changes of scale across the two batches. All other pages hold.
    pulls37={82:(542,221,1.075),132:(350,154,1.17),143:(634,222,1.22),156:(351,234,1.14)}
    def camera37(n,t,span):
        if n not in pulls37 or t is None or persistent.fixed37 or still35():return 1.
        return 1.+(pulls37[n][2]-1.)*(1.-ease35(min(1.,t/span)))
    for p37 in lens36:
        cx37,cy37,priorStart37,priorEnd37,duration37=lens36[p37]
        lens36[p37]=(cx37,cy37,pulls37[p37][2] if p37 in pulls37 else 1.,1.,duration37)
    for p37 in (79,80,81):
        waits35.pop(p37,None)
    waits35.update({83:1.71,84:1.5,85:1.75,126:1.48,128:1.75,129:1.42,131:1.83})
    import math as m37
    picks37=[
        (133,142,"XV","plates/A25_V15_01_v01.png","地理学家的登记簿","Le grand registre"),
        (143,149,"XVI","plates/A25_V16_02_v01.png","地球上的点灯人","Les allumeurs de la Terre"),
        (150,159,"XVII","plates/A25_V17_02_v01.png","沙漠里的圆环","Un anneau dans le sable")]
    renpy.register_shader("pp37.atlas",glsl=100,variables="""
        varying vec2 v_tex_coord;
        uniform sampler2D tex0;
        uniform vec4 u_sheet37;
        uniform vec4 u_cue37;
    """,fragment_300="""
        vec2 size37=vec2(1280.,720.);
        vec2 p37=(v_tex_coord*size37-u_sheet37.xy)/u_sheet37.z+u_sheet37.xy;
        vec4 c37=texture2D(tex0,p37/size37);
        float n37=u_cue37.x;
        float t37=u_cue37.y;
        float night37=u_cue37.z;
        float lamps37=u_cue37.w;
        if (n37==138. && t37<2.25 && p37.x<696. && p37.x>262. && p37.y>132. && p37.y<252.) {
            // Reveal the original three graphite marks in successive passes.
            float ridge37=floor(clamp((p37.x-288.)/135.,0.,2.));
            float progress37=clamp((t37-.27-ridge37*.54)/.46,0.,1.);
            float tip37=265.+ridge37*135.+181.*progress37;
            float hide37=smoothstep(tip37-4.,tip37+3.,p37.x)*(1.-smoothstep(.945,1.,progress37));
            hide37*=smoothstep(262.,286.,p37.x)*(1.-smoothstep(681.,696.,p37.x))*smoothstep(132.,151.,p37.y)*(1.-smoothstep(244.,252.,p37.y));
            vec3 blank37=texture2D(tex0,vec2(p37.x,255.+mod(p37.y,22.))/size37).rgb;
            c37.rgb=mix(c37.rgb,blank37,hide37);
        }
        if (night37>0.) {
            vec2 earth37=p37-vec2(633.,224.);
            float rim37=1.-smoothstep(133.,140.,length(earth37));
            float shade37=smoothstep(150.-340.*night37,238.-340.*night37,earth37.x+.23*earth37.y);
            c37.rgb=mix(c37.rgb,c37.rgb*vec3(.53,.65,.79)+vec3(.03,.047,.068),.79*rim37*shade37);
        }
        if (lamps37>0. && p37.y<157.) {
            for(int i37=0;i37<5;i37++){
                vec2 lamp37=(i37==0?vec2(756.,134.):(i37==1?vec2(707.,89.):(i37==2?vec2(640.,68.):(i37==3?vec2(574.,93.):vec2(525.,134.)))));
                float f37=clamp(lamps37-float(i37),0.,1.);
                float radius37=distance(p37,lamp37);
                float oil37=f37*(.31+.28*sin(3.14159*f37)+.034*sin(t37*5.+float(i37)));
                c37.rgb=mix(c37.rgb,vec3(1.,.74,.24),oil37*(1.-smoothstep(1.,16.,radius37)));
                c37.rgb=mix(c37.rgb,vec3(1.,.97,.67),f37*(1.-smoothstep(.6,2.6,radius37)));
            }
        }
        if (n37==148. || n37==149. || n37==154. || n37==155.) {
            vec2 pin37=(n37==148.?vec2(883.,86.):(n37==149.?vec2(369.,107.):vec2(532.,55.)));
            float r37=distance(pin37,p37);
            float shine37=(n37==148.?.65+.18*sin(t37*5.):(n37==149.?sin(3.14159*clamp((t37-.35)/2.,0.,1.)):(n37==154.?smoothstep(.72,1.92,t37):1.-smoothstep(.64,2.17,t37))));
            c37.rgb=mix(c37.rgb,vec3(.98,.72,.24),.33*shine37*(1.-smoothstep(0.,n37==148.?29.:13.,r37)));
            if(n37>=154.){
                vec2 cross37=abs(p37-pin37);
                float point37=1.-smoothstep(3.5,5.4,r37+2.7*min(cross37.x,cross37.y));
                c37.rgb=mix(c37.rgb,vec3(.84,.59,.19),.84*shine37*point37);
            }
        }
        if(n37==151. || n37==157. || n37==158.){
            // Moonlight travels along the painted arc, preserving the line and paper grain.
            float slide37=smoothstep(n37==151.?1.29:.49,n37==151.?2.67:2.08,t37);
            float theta37=3.04-3.93*slide37;
            vec2 fleck37=vec2(680.+127.*cos(theta37),285.+47.*sin(theta37));
            if(n37==157.){
                float a37=2.04-2.33*slide37;
                fleck37=vec2(807.+143.*cos(a37),149.+107.*sin(a37));
            }
            if(n37==158.){
                float a37=-1.31+2.66*slide37;
                fleck37=vec2(943.+89.*cos(a37),277.+49.*sin(a37));
            }
            float glint37=(1.-smoothstep(1.,10.,distance(fleck37,p37)))*sin(3.14159*slide37);
            c37.rgb=mix(c37.rgb,vec3(1.,1.,.94),.96*glint37);
        }
        gl_FragColor=c37;
    """)

    # Only pages that have moving elements need a redraw clock.
    durations37={133:1.98,138:2.49,143:3.21,144:3.13,145:2.63,146:2.53,147:2.57,
                 148:2.15,149:3.26,150:3.07,151:2.87,154:2.41,155:2.35,156:3.32,
                 157:2.27,158:2.46,159:3.06}
    lens37={i:(pulls37.get(i,(634,222,1.))[0],pulls37.get(i,(634,222,1.))[1],span) for i,span in durations37.items()}
    class Watch37:
        def __init__(self,n):self.n=n
        def __call__(self,tr,st,at):
            n=self.n
            live=time36(n)
            t=9. if live is None else min(live,7.)
            x,y,span=lens37[n]
            u=ease35(min(1.,t/span))
            z=camera37(n,live,span)
            night=lamps=0.
            if n==144:night=.69*u
            if n==145:
                night=.97*ease35(min(1.,max(0.,(t-1.44)/.50)))
                lamps=ease35(min(1.,max(0.,(t-1.57)/.64)))
            if n in (146,147):
                night=.97
                lamps=(1. if n==146 else 3.)+ease35(min(1.,max(0.,(t-.36)/.62)))+ease35(min(1.,max(0.,(t-1.59)/.61)))
            tr.u_sheet37=(float(x),float(y),z,0.)
            tr.u_cue37=(float(n),t,night,lamps)
            if live is None:return .13 if not still35() and hold31.page!=book_ids[n-1] else None
            return .03 if live<span+.20 else None

    def leaf37(out,t):
        # Project strips of a curling leaf around the diagonal binding of the book.
        u=ease35(max(0.,min(1.,(t-.22)/1.46)))
        if u<=0. or u>=1.:return
        a=m37.pi*u
        lift=m37.sin(a)
        opacity=int(247*min(1.,u*7.,(1.-u)*7.))
        cv=out.canvas()
        def edge(f):
            bend=a-.44*lift*f
            reach=m37.cos(bend)*f
            h=m37.sin(bend)*f
            w=reach*(109 if reach>=0 else 146)
            top=(round(599+w-17*h),round(52-57*h-14*reach-8*m37.sin(m37.pi*f)))
            foot=(round(674+w-12*h),round(146-62*h-12*reach-6*m37.sin(m37.pi*f)))
            return top,foot
        # Draw the silhouette once. Shared semi-transparent strip edges leave hatch marks.
        top,bottom=zip(*(edge(i/36.) for i in range(37)))
        contour=list(top)+list(reversed(bottom))
        shade=int((6.+5.*m37.cos(a))*lift)
        cv.polygon((252-shade,242-shade,221-shade,opacity),contour)
        for i in range(1,len(contour)):
            cv.line((175,130,88,int(opacity*.66)),contour[i-1],contour[i],1)

    class Accent37(Panel311):
        def __init__(self,n,base):
            super(Accent37,self).__init__(book_ids[n-1],base,[])
            self.n=n
        def render(self,width,height,st,at):
            out=renpy.Render(1280,720)
            out.blit(renpy.render(self.rest,1280,720,st,at),(0,0))
            n=self.n
            t=time36(n)
            if t is None:return out
            if n==133:leaf37(out,t)
            elif n in (149,150,156,159):
                # Short, low gusts disappear at the sand line.
                cv=out.canvas()
                x0,y0={149:(553,314),150:(194,342),156:(675,336),159:(625,318)}[n]
                for i in range(21):
                    u=(t-.16-.071*i)/1.44
                    if not 0.<u<1.:continue
                    x=round(x0+(i*61)%275-173*u*u)
                    y=round(y0+(i*29)%20-(5+i%13)*4*u*(1.-u))
                    alpha=int((56+i%4*20)*m37.sin(m37.pi*u))
                    cv.line((189,137,75,alpha),(x,y),(x+1+i%5,y),1+(i%6==0))
            if t<(1.73 if n==133 else 3.1):renpy.redraw(self,.028)
            return out

    def install37():
        for n,(_,_,span) in lens37.items():
            pg=book_ids[n-1]
            bg=plate_files[plate_ids[pg]]
            base=scenes34.get(pg) or renpy.displayable(bg)
            if n in (133,149,150,156,159):base=Accent37(n,base)
            if n in (145,146,147):
                # Hold the previous lamps instead of switching straight to the next drawing.
                def globe37(count):
                    parts=[(0,0),"plates/EX02-047.png"]
                    anchors=[(1025,325,756,152),(850,275,707,106),(645,257,640,86),(437,267,573,106),(230,328,524,151)]
                    for j,(cx,by,px,py) in enumerate(anchors[:count]):
                        parts.extend([(px-11,py-40),Transform(art34[161+j],crop=(cx-11,by-40,22,42))])
                    return Composite((1280,720),*parts)
                if n==145:
                    frames=[layers34(stage34[145][0][1]),globe37(0),globe37(1)]
                    times=[0.,1.35,1.57]
                else:
                    first=1 if n==146 else 3
                    frames=[globe37(first+j) for j in range(3)]
                    times=[0.,.36,1.59]
                final34[pg]=frames[-1]
                base=Page35(n,frames,times,frames[-1],.21)
            scene=Transform(base,mesh=True,shader="pp37.atlas",function=Watch37(n),
                            u_sheet37=(634.,220.,1.,0.),u_cue37=(float(n),0.,0.,0.))
            tag="atlas37p"+str(n)
            renpy.image("plate "+tag,scene)
            plate_files[tag]=bg
            plate_ids[pg]=tag
            waits35[n]=max(span+.21,waits35.get(n,0.))
        for n in range(133,161):
            before,after=book_ids[n-2:n]
            tags=plate_ids[before],plate_ids[after]
            if n in (140,141,144,146,147,155,158):continue
            if tags not in plate_fades:plate_fades.append(tags)
            page_fades18[(after,)+tags]={133:.28,137:.16,142:.41,143:.63,145:.41,148:.45,149:.74,150:.54,151:.31,154:.44,157:.14,159:.39,160:.46}.get(n,.28)
        for n,g in [(133,.72),(137,.58),(138,.67),(139,.56),(140,.40),(141,.30),
                    (150,.45),(151,.72),(152,.9),(154,.63),(155,.53),(156,.37),
                    (157,.46),(158,.58),(159,.94)]:
            bed_curve36[book_ids[n-1]]=g
        beat35.update({133:.93,137:.48,157:1.32})
        pan35.update({133:-.07,137:-.12,157:.23})
    exit37={book_ids[141]:.91,book_ids[148]:1.17,book_ids[156]:.54}
    attack37={tracks11[zones11[book_ids[n-1]]]:seconds for n,seconds in [(133,1.17),(144,1.62),(151,1.38)]}
    install37()
