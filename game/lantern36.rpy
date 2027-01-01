# A36. Original full-resolution pages, rendered on the book clock.
init 21 python:
    import math as math36
    renpy.register_shader("pp36.pigment", glsl=100, variables="""
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
        uniform vec4 u_sheet36;
        uniform vec4 u_ink36;
    """, fragment_300="""
        vec2 size36=vec2(1280.,720.);
        vec2 p36=(v_tex_coord*size36-u_sheet36.xy)/u_sheet36.z+u_sheet36.xy;
        vec4 paper36=texture2D(tex0,p36/size36);
        float t36=u_sheet36.w;
        vec2 d36=p36-u_ink36.xy;
        float power36=u_ink36.z;
        float kind36=u_ink36.w;
        if (kind36>0. && kind36<3.) {
            // Preserve the pen lines. Tint only the glass and a narrow area around the wick.
            float s36=kind36==2.?1.47:1.;
            d36/=s36;
            float pool36=1.-smoothstep(4.,24.,length(d36*vec2(1.08,1.)));
            vec3 cool36=vec3(dot(paper36.rgb, vec3(.3,.59,.11)))*vec3(.91,.945,.99);
            float cold36=1.-smoothstep(8.,26.,length(d36));
            paper36.rgb=mix(paper36.rgb,cool36,cold36*(1.-power36)*.83);
            if (kind36==2.) {
                // The unlit, painted wick stays visible under the snuffer.
                float mask36=(1.-smoothstep(2.6,4.9,length(d36*vec2(1.,.62))))*(1.-power36);
                vec3 side36=texture2D(tex0,(p36-vec2(10.,0.))/size36).rgb;
                float grey36=dot(side36,vec3(.30,.59,.11));
                paper36.rgb=mix(paper36.rgb,mix(side36,vec3(.91,.945,.99)*grey36,.83),mask36);
            }
            paper36.rgb=mix(paper36.rgb, vec3(1.,.775,.305),pool36*power36*.47);
            float h36=clamp((5.-d36.y)/13.,0.,1.);
            float x36=d36.x-h36*h36*(1.33*sin(5.3*t36)+.61*sin(9.*t36));
            float w36=3.85*sin(3.14159*pow(h36,.72))*(1.-.29*h36);
            float body36=(1.-smoothstep(w36-.63,w36+.63,abs(x36)))*smoothstep(.002,.08,h36)*(1.-smoothstep(.91,1.,h36));
            paper36.rgb=mix(paper36.rgb,mix(vec3(.91,.485,.095),vec3(1.,.98,.79),1.-smoothstep(.6,2.7,length(vec2(x36,d36.y*.66-1.4)))),body36*power36);
        } else if (kind36==3.) {
            // A single wandering reflection, confined to the shoulder of the bell jar.
            float ring36=abs(length(d36)-60.);
            float a36=atan(d36.y,d36.x);
            float arc36=1.-smoothstep(.01,.26,abs(a36-(-2.93+1.5*power36)));
            paper36.rgb=mix(paper36.rgb,vec3(1.,.996,.94),arc36*(1.-smoothstep(.4,3.4,ring36))*sin(3.14159*power36));
        } else if(kind36==4.) {
            // The watch is seen edge-on, so light follows its narrow brass rim.
            float k36=power36;
            float dot36=length(p36-vec2(984.-49.*k36,82.+98.*k36));
            paper36.rgb=mix(paper36.rgb,vec3(1.,.962,.744),.84*(1.-smoothstep(1.,10.,dot36))*sin(3.14159*k36));
        }
        gl_FragColor=paper36;
    """)

    # (focus x/y, start and end magnification, seconds). The frame never leaves the page.
    lens36={
        79:(693,188,1.07,1.,2.15),80:(866,217,1.,1.055,1.95),
        81:(687,276,1.,1.085,2.25),82:(542,221,1.12,1.,3.0),
        83:(504,243,1.,1.16,3.28),84:(504,243,1.16,1.12,2.06),
        85:(504,243,1.12,1.,2.78),123:(458,142,1.,1.06,1.74),
        124:(568,221,1.055,1.,2.2),125:(576,200,1.12,1.,2.43),
        126:(586,192,1.,1.05,2.3),127:(907,203,1.,1.14,2.72),
        128:(584,158,1.11,1.,2.72),129:(491,230,1.,1.067,2.14),
        130:(493,153,1.,1.085,2.34),131:(485,223,1.08,1.,2.73),
        132:(350,154,1.26,1.,3.62)}
    # Local centre, mode and time of extinction or ignition.
    wicks36={123:(439,64,'out',.77),125:(521,149,'in',1.21),
             126:(425,79,'lit',0),128:(417,65,'lit',0),
             129:(443,75,'lit',0),130:(441,71,'out',1.58),
             131:(389,78,'dark',0),132:(345,112,'in',1.14)}
    def time36(n):
        if still35() or hold31.page!=book_ids[n-1] or hold31.entered is None:
            return None
        if hold31.waiting65:return 0.
        return max(0.,(clock11.monotonic()-hold31.entered)/scale35())

    class Light36(Panel311):
        def __init__(self,n,base,prior=None):
            super(Light36,self).__init__(book_ids[n-1],base,[])
            self.n=n
            self.prev=prior
            self.smoke=Transform(good29['E02_02'],xysize=(134,134)) if n==124 else None
        def visit(self):
            return [z for z in (self.rest,self.prev,self.smoke) if z is not None]
        def render(self,width,height,st,at):
            n=self.n
            t=time36(n)
            if t is None:
                if hold31.page!=self.page and not still35():renpy.redraw(self,.09)
                return renpy.render(self.rest,1280,720,st,at)
            out=renpy.Render(1280,720)
            cue={83:1.64,84:.94,85:1.57}.get(n,0.)
            # A parent shader can update without invalidating its cached child.
            if t<cue:renpy.redraw(self,.12 if hold31.waiting65 else max(.012,(cue-t)*scale35()))
            if self.smoke is not None and t<2.35:renpy.redraw(self,.034)
            layer=self.prev if t<cue else self.rest
            out.blit(renpy.render(layer,1280,720,st,at),(0,0))
            if self.smoke is not None and .18<t<2.31:
                u=(t-.18)/2.13
                a=ease35(min(1.,u*4))*ease35(min(1.,(1-u)*1.6))
                translucent35(out,renpy.render(self.smoke,134,134,st,at),a,(501+int(9*u*u),144-int(22*u)))
            return out

    class PageClock36:
        def __init__(self,n):
            self.n=n
        def __call__(self,tr,st,at):
            n=self.n
            current=time36(n)
            x,y,start,end,span=lens36[n]
            t=10. if current is None else min(7.,current)
            zoom=camera37(n,current,span)
            ink=(0.,0.,0.,0.)
            if n in wicks36:
                cx,cy,rule,when=wicks36[n]
                level=ease35(max(0.,min(1.,(t-when)/.36)))
                if rule=='out':level=1.-level
                if rule=='dark':level=0.
                if current is not None:
                    level*=.93+.045*math36.sin(t*4.5)+.025*math36.sin(t*9.2)
                ink=(float(cx),float(cy),level,2. if n==125 else 1.)
            if n==82:ink=(574.,236.,max(0.,min(1.,(t-.40)/1.54)),3.)
            if n==127:ink=(0.,0.,max(0.,min(1.,(t-.56)/1.75)),4.)
            tr.u_sheet36=(float(x),float(y),zoom,t)
            tr.u_ink36=ink
            # During prediction or entry the say callback may not have started yet.
            if current is None:return .13 if not still35() and hold31.page!=book_ids[n-1] else None
            if hold31.waiting65:return .11
            if t<max(2.4,span):return .028
            if t<7. and n in wicks36:return .065
            return None

    def install36():
        roses=[]
        for n in (83,84,85):
            path,xy,z=current14(book_ids[n-1])[0]
            roses.append((path,xy,z))
        roses.insert(0,(ready14["rose_wait"],(397,96),.265))
        for n,(x,y,start,end,span) in lens36.items():
            pg=book_ids[n-1]
            bg=plate_files[plate_ids[pg]]
            base=renpy.displayable(bg)
            prior=None
            if 83<=n<=85:
                def compose(rose):
                    f,pos,zoom=rose
                    return Composite((1280,720),(0,0),bg,pos,Transform(f,zoom=zoom))
                base=compose(roses[n-82])
                prior=compose(roses[n-83])
                roster14.pop(pg,None)
            tag="light36p"+str(n)
            cue=Light36(n,base,prior)
            scene=Transform(cue,mesh=True,shader="pp36.pigment",function=PageClock36(n),u_sheet36=(640.,180.,1.,0.),u_ink36=(0.,0.,0.,0.))
            if n==82:scene=rig48(scene,82,"bell",4.02)
            final34[pg]=base
            scenes34[pg]=scene
            plate_ids[pg]=tag
            plate_files[tag]=bg
            renpy.image("plate "+tag,scene)
            waits35[n]=span+.26
        for n in list(range(79,88))+list(range(123,134)):
            before,after=book_ids[n-2:n]
            tags=plate_ids[before],plate_ids[after]
            if n in (84,85):continue
            if tags not in plate_fades:plate_fades.append(tags)
            page_fades18[(after,)+tags]={82:.39,83:.48,86:.26,124:.15,125:.16,128:.32,131:.41,132:.5}.get(n,.26)
        for pg in book_ids[82:86]:
            amb10[pg]=("AMB_air",.86)
            scores311.setdefault(tracks11[zones11[pg]],1.)
        beds311.setdefault("AMB_air",.72)
        beat35.update({82:1.17,125:1.02,132:1.28})
        pan35.update({82:-.09,125:.12,132:-.32})
    bed_curve36={book_ids[n-1]:g for n,g in [(83,.39),(84,.56),(85,.68),(86,.93),(124,.62),(127,.58),(130,.73),(131,.41)]}
    install36()
