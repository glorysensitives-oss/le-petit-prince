# A55 / Les grelots du rire. Reuse the four drawings from W08 and the A43 recordings.
init 11 python:
    class Cue55(Motion48):
        # Audio is never time-stretched. Preserve intervals within each laugh
        # even when the reader has chosen the slower pace.
        def __call__(self,tr,st,at):
            t=time36(self.n)
            if t is None:return super(Cue55,self).__call__(tr,st,at)
            at55=beat35[self.n]
            tr.u_time48=min(self.end,max(0.,at55+(t-at55)*scale35()))
            return .017 if tr.u_time48<self.end else None

    # Shoulder lift, a turn of the head, then only the loose end of the scarf.
    body55="""
        vec2 p=pt48;
        vec2 q=p;
        vec2 neck=vec2(574.,157.);
        float hinge=1.-smoothstep(141.,165.,p.y);
        float a=tilt*hinge;
        q=neck+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-neck);
        q.y+=rise*(1.-smoothstep(174.,238.,p.y));
        q.x+=lean*(1.-smoothstep(174.,247.,p.y));
        float tail=smoothstep(589.,620.,p.x)*smoothstep(147.,162.,p.y)*(1.-smoothstep(179.,195.,p.y));
        q.y+=tail*wind;
    """
    def quiet55(name,move):
        register48(name,"float t=t48;"+move+body55+"""
            vec2 gaze=q-vec2(567.,126.);
            float eyes=1.-smoothstep(11.,18.,length(gaze));
            q.x+=eyes*look*1.31;
            q.y+=eyes*look*.73;
            gl_FragColor=texture2D(tex0,q/dim48);
        """)
    quiet55("before55","""
        float u=smoothstep(.16,.85,t);
        float tilt=-.089*u;
        float rise=2.5*u;
        float lean=-2.1*u;
        float look=smoothstep(.13,.47,t);
        float wind=3.2*sin(t*4.);
    """)
    quiet55("after55","""
        float u=1.-smoothstep(1.73,2.81,t);
        float tilt=-.14*u;
        float rise=-1.6*u+1.5*sin(5.4*(t-1.73))*u;
        float lean=-3.8*u;
        float look=u;
        float wind=4.5*sin(5.9*(t-1.67))*(1.-smoothstep(1.93,3.21,t));
    """)

    def laugh55(name,move):
        register48(name,"float t=t48;"+move+"""
            float tilt=.109-.167*rock-.055*puff;
            float rise=5.4*puff-1.7*rock;
            float lean=-3.*rock;
            float wind=5.6*sin(9.*(t-.14))*rock;
        """+body55+"""
            vec2 mouth=q-vec2(593.,124.8);
            float lip=1.-smoothstep(.38,1.,length(mouth/vec2(8.5,7.5)));
            q.y+=lip*(mouth.y+.31*mouth.x)*(.52-.69*puff);
            float elbow=smoothstep(596.,618.,p.x)*(1.-smoothstep(636.,654.,p.x))*smoothstep(169.,201.,p.y)*(1.-smoothstep(218.,249.,p.y));
            q.x-=3.05*elbow*puff;
            gl_FragColor=texture2D(tex0,q/dim48);
        """)
    laugh55("chuckle55","""
        float first=smoothstep(1.087,1.251,t)-smoothstep(1.251,1.371,t);
        float next55=smoothstep(1.348,1.424,t)-smoothstep(1.424,1.62,t);
        float puff=first+.76*next55;
        float rock=smoothstep(1.02,1.33,t)-.55*smoothstep(1.43,1.84,t);
    """)
    laugh55("again55","""
        float puff=smoothstep(.804,1.013,t)-smoothstep(1.02,1.31,t);
        float rock=smoothstep(.68,1.097,t)-.61*smoothstep(1.13,1.58,t);
    """)

    def palm55(name,move):
        register48(name,"float t=t48;"+move+body55+"""
            vec2 pivot=vec2(542.,205.);
            float a2=bend*(1.-smoothstep(206.,225.,p.y))*(1.-smoothstep(531.,554.,p.x))*smoothstep(146.,165.,p.y);
            vec2 hand=pivot+mat2(cos(a2),-sin(a2),sin(a2),cos(a2))*(p-pivot);
            float up=(1.-smoothstep(531.,556.,p.x))*smoothstep(142.,169.,p.y)*(1.-smoothstep(212.,241.,p.y));
            q+=hand-p;
            q.y+=up*offer;
            vec2 mouth=q-vec2(562.,143.);
            q.y-=mouth.y*talk*.46*(1.-smoothstep(3.,7.,length(mouth)));
            gl_FragColor=texture2D(tex0,q/dim48);
        """)
    palm55("offer55","""
        float u=smoothstep(.58,1.46,t);
        float v=smoothstep(1.79,2.48,t);
        float lower=smoothstep(2.87,3.83,t);
        float tilt=.143*u-.102*lower;
        float rise=2.3*u-1.8*v;
        float lean=2.*u;
        float wind=5.*sin(4.2*(t-.63))*(1.-smoothstep(1.45,3.27,t));
        float bend=-.27+.41*u-.091*lower;
        float offer=-4.+9.2*u-3.*lower;
        float talk=.5+.49*sin(13.*t)*smoothstep(.62,1.,t)*(1.-smoothstep(3.1,3.72,t));
    """)
    palm55("inhale55","""
        float u=smoothstep(.04,.61,t);
        float tilt=.041-.129*u;
        float rise=.5+2.8*u;
        float lean=2.-4.*u;
        float wind=2.6*u;
        float bend=.049-.27*u;
        float offer=2.2-7.*u;
        float talk=.44*(1.-u);
    """)

    # The hand and the pulley use the same travel curve. The wheel coasts
    # a fraction of a turn after the hand relaxes.
    haul55="""
        float t=t48;
        float reach=smoothstep(.06,.68,t);
        float pull=smoothstep(.74,1.47,t);
        float settle=smoothstep(1.53,2.23,t);
    """
    register48("haul55",haul55+"""
        float tilt=.09*reach-.12*pull+.084*settle;
        float rise=3.36*reach-5.78*pull+2.42*settle;
        float lean=3.42*reach-4.2*pull;
        float wind=4.*sin(4.9*t)*smoothstep(.15,.7,t)*(1.-smoothstep(1.5,2.49,t));
    """+body55+"""
        // grip above, open palm below. Keep the cuffs apart at the closest point.
        float fore=(1.-smoothstep(521.,549.,p.x))*smoothstep(138.,161.,p.y)*(1.-smoothstep(194.,216.,p.y));
        float hand=(1.-smoothstep(521.,549.,p.x))*smoothstep(201.,216.,p.y)*(1.-smoothstep(235.,250.,p.y));
        q+=vec2(4.6*reach-3.2*pull,11.*reach-18.2*pull+4.21*settle)*fore;
        q+=vec2(-2.1*reach+4.*pull,2.1*reach-4.26*pull+8.1*settle)*hand;
        gl_FragColor=texture2D(tex0,q/dim48);
    """)
    register48("pulley55",haul55+"""
        vec2 p=pt48;
        float travel=pull+.056*sin(7.*max(0.,t-1.47))*(1.-settle);
        // Project into the plane of the wheel, then rotate the grain as
        // one surface. The support, hub and outer groove remain stationary.
        vec2 pivot=vec2(449.,205.);
        vec2 d=p-pivot;
        vec2 local=vec2(d.x/82.,(d.y+.27*d.x)/85.);
        float a=.264*travel;
        vec2 grain=mat2(cos(a),-sin(a),sin(a),cos(a))*local;
        vec2 q=pivot+vec2(82.*grain.x,85.*grain.y-.27*82.*grain.x);
        float face=smoothstep(469.,481.,p.x)*smoothstep(469.,478.,q.x);
        face*=smoothstep(138.,164.,p.y)*(1.-smoothstep(225.,255.,p.y));
        face*=1.-smoothstep(.91,1.01,length(local));
        vec4 painted=mix(gl_FragColor,texture2D(tex0,q/dim48),face);
        // Translate intact braid samples. Feather opacity, not UVs, where
        // the rope meets the groove and where the wash fades into paper.
        float strandL=1.-smoothstep(9.,14.,abs(p.x-369.));
        float strandR=1.-smoothstep(9.,14.,abs(p.x-549.));
        float slack=sin(8.*max(0.,t-1.23))*(1.-smoothstep(1.47,2.59,t));
        float sides=strandR*smoothstep(236.,266.,p.y)-strandL*smoothstep(267.,291.,p.y);
        float side=sign(sides);
        vec2 line55=p+vec2(side*1.44*slack,-side*21.6*travel);
        float ends=1.-smoothstep(352.,395.,p.y);
        gl_FragColor=mix(painted,texture2D(tex0,line55/dim48),abs(sides)*ends);
    """)
    # Star and sky are already painted on the water layer. Refract only the
    # water inside the lip. Scale the vertical axis for the oblique view.
    register48("pool55","""
        vec2 p=pt48;
        if(p.x>234. && p.x<430. && p.y>172. && p.y<213.){
            float t=max(0.,t48-2.91);
            vec2 delta=p-vec2(332.,193.);
            float radius=length(delta/vec2(89.,14.8));
            float pool=1.-smoothstep(.72,.98,radius);
            float crest=radius-.69*t;
            float echo=radius-.58*max(0.,t-.51);
            float wave=exp(-13.*crest*crest)*sin(22.*crest);
            wave+=.52*exp(-16.*echo*echo)*sin(25.*echo)*smoothstep(.51,.73,t);
            float energy=smoothstep(.0,.21,t)*(1.-smoothstep(1.04,2.49,t));
            float ripple=wave*pool*energy;
            vec2 q=p+vec2(3.6*sin(delta.y*1.28-t*6.4),1.81)*ripple;
            vec4 col=texture2D(tex0,q/dim48);
            col.rgb+=vec3(.045,.056,.054)*ripple;
            gl_FragColor=col;
        }
    """)

init 41 python:
    class Bells55(Panel311):
        # Use the original watercolour stars. The first note strikes just
        # before the well has finished dissolving into view.
        def __init__(self,n,scene,marks):
            super(Bells55,self).__init__(book_ids[n-1],final34[book_ids[n-1]],[])
            self.n=n
            self.scene=scene
            self.marks=[(start,x,y,z,Transform("a29/A25_E04_0%d_v01.png"%kind,xysize=(z,z))) for start,x,y,z,kind in marks]
        def visit(self):
            return [self.rest,self.scene]+[item[-1] for item in self.marks]
        def render(self,width,height,st,at):
            t=time36(self.n)
            if t is None:return renpy.render(self.rest,width,height,st,at)
            out=renpy.Render(1280,720)
            out.blit(renpy.render(self.scene,width,height,st,at),(0,0))
            clock=t
            if self.n in (262,264):clock=beat35[self.n]+(t-beat35[self.n])*scale35()
            for onset,x,y,z,star in self.marks:
                if onset>0. and clock<onset:continue
                fade=1. if onset<=0. else ease35((clock-onset)/.48)
                if self.n==265:fade*=1.-ease35((t-2.32)/.65)
                if fade>0.:
                    translucent35(out,renpy.render(star,z,z,st,at),fade,(x-z//2,y-z//2))
            if t<waits35[self.n]:renpy.redraw(self,.025)
            return out

    # The pulley and reflection now follow their own lines in the water memory.
    class Recall65:
        def __init__(self,offset,end):
            self.offset=offset
            self.end=end
        def __call__(self,tr,st,at):
            if still35() or hold31.since65 is None:
                tr.u_time48=self.end
                return None
            t=max(0.,clock11.monotonic()-hold31.since65)/scale35()
            tr.u_time48=min(self.end,self.offset+t)
            return .024 if tr.u_time48<self.end else None
    def memory65(img,name,end,offset=0.):
        return Transform(img,mesh=True,shader="pp48."+name,function=Recall65(offset,end),u_time48=offset)
    def install55():
        global lift65, reflection65, serious65, offer65
        dusk=Transform("plates/A23-dusk.png",xysize=(1280,720))
        def boy(n,index,name,end,isolated=False):
            pic="a311/A31_W08_0%d_v01.png"%index
            sheet=Composite((1280,720),(388,44),Transform(pic,zoom=.52))
            if name=="haul55":
                person=memory65(sheet,name,end)
            elif n in (262,264) and index==4:
                person=Transform(sheet,mesh=True,shader="pp48."+name,function=Cue55(n,end),u_time48=-1.)
            else:person=rig48(sheet,n,name,end)
            if isolated:return person
            return Composite((1280,720),(0,0),dusk,(0,0),person)
        def play(n,frames,marks,wait,fade=0.):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(wait,waits35.get(n,0.))
            scene=Page35(n,[obj for sec,obj in frames],[sec for sec,obj in frames],final34[pg],fade)
            view=Bells55(n,scene,marks)
            scenes34[pg]=view
            renpy.image("plate "+plate_ids[pg],view)
        one=(0.,840,79,46,5)
        high=[one,(0.,415,185,30,6),(0.,1044,152,34,5)]
        play(262,[(0.,boy(262,2,"before55",1.06)),(1.045,boy(262,4,"chuckle55",1.86)),(1.81,boy(262,2,"after55",3.24))],[(1.22,840,79,46,5)],3.59)
        play(263,[(0.,boy(263,2,"before55",.63)),(.63,boy(263,3,"offer55",3.88))],[one,(1.11,415,185,30,6),(2.02,1044,152,34,5)],4.24)
        well=final34[book_ids[263]].rest
        laugh=boy(264,4,"again55",1.76)
        first=Page35(264,[boy(264,3,"inhale55",.705),laugh],[0.,.705],final34[book_ids[263]],0.)
        play(264,[(0.,first),(1.78,boy(264,2,"after55",3.24))],high+[(1.425,275,117,61,6),(1.875,626,99,39,5),(2.46,921,178,30,6),(3.08,753,218,28,5)],5.09,.37)
        # He mimes the rope on the right. The wheel on the left answers.
        wheel=Transform(art34[313],mesh=True,shader="pp43.wash")
        wheel=memory65(wheel,"pulley55",2.67)
        together=Composite((1280,720),(0,0),wheel,(0,0),Transform(dusk,mesh=True,shader="pp43.horizon"),
                          (301,0),boy(265,5,"haul55",2.55,True))
        base=final34[book_ids[264]].rest
        glint=Transform("a29/A25_E04_05_v01.png",xysize=(66,48),yzoom=-1.)
        water=Composite((1280,720),(0,0),base,(299,169),glint)
        lift65=together
        reflection65=memory65(water,"pool55",5.49,2.60)
        def portrait65(index):
            return Composite((1280,720),(0,0),dusk,(388,44),Transform("a311/A31_W08_0%d_v01.png"%index,zoom=.52),
                (817,56),Transform("a29/A25_E04_05_v01.png",xysize=(46,46)))
        serious65=portrait65(2)
        offer65=portrait65(3)
        # The gesture with the rope has already been seen. He laughs, then turns serious.
        play(265,[(0.,boy(265,4,"again55",1.76))],high,2.08)
        waits35[265]=2.08
        # Adjacent pages use the identical pose. Do not show the unposed
        # drawing between them, or flash extra stars on the page turn.
        for n in (263,264):
            before,now=book_ids[n-2:n]
            pair=plate_ids[before],plate_ids[now]
            if pair in plate_fades:plate_fades.remove(pair)
            page_fades18.pop((now,)+pair,None)
    install55()
