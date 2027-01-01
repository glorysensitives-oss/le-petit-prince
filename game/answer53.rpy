# A53 / La réponse derrière le mur. All pivots in book pixels.
init 9 python:
    # Two independent knees, one seated drawing. Hold the same angle across the page boundary.
    knees53="""
        if(p.y>238. && p.x>718. && p.x<973.){
            vec2 pivot=vec2(819.,252.);
            float a=near53*smoothstep(263.,298.,p.y);
            vec2 u=pivot+mat2(cos(a),sin(a),-sin(a),cos(a))*(p-pivot);
            vec2 hinge=vec2(861.,249.);
            float b=far53*smoothstep(259.,290.,p.y);
            vec2 v=hinge+mat2(cos(b),sin(b),-sin(b),cos(b))*(p-hinge);
            vec4 front=texture2D(tex0,u/dim48);
            vec4 back=texture2D(tex0,v/dim48);
            // Leave the palm and hip planted on the stone.
            float split=smoothstep(254.,261.,p.y)*smoothstep(758.,783.,p.x);
            front*=smoothstep(754.,761.,u.x);
            front*=1.-smoothstep(838.,841.,u.x)*smoothstep(254.,260.,u.y);
            back*=smoothstep(838.,841.,v.x);
            gl_FragColor=mix(gl_FragColor,front+(1.-front.a)*back,split);
        }
    """
    register48("knees53","""
        vec2 p=pt48;
        float t=t48;
        float near53=.385-.622*smoothstep(1.06,1.61,t)+.621*smoothstep(1.61,2.29,t)-.492*smoothstep(2.29,2.97,t)+.292*smoothstep(2.97,3.68,t);
        float far53=.033-.160*smoothstep(1.17,1.83,t)+.205*smoothstep(1.83,2.49,t)-.119*smoothstep(2.49,3.18,t)+.056*smoothstep(3.18,3.74,t);
    """+knees53)
    register48("settle53","""
        vec2 p=pt48;
        float t=t48;
        float near53=.184+.232*smoothstep(.04,.68,t);
        float far53=.015*(1.-smoothstep(.05,.58,t));
    """+knees53)

    # Wrist, shoulder, ear, closed hand. The wind drops as he listens.
    def upper53(name,controls):
        register48(name,"""
            vec2 p=pt48;
            float t=t48;
            float nod=0.,arm=0.,cloth=0.,grip=0.,air=0.;
            """+controls+"""
            if(p.y<259. && p.x>687. && p.x<944.){
                vec2 neck=vec2(786.,153.);
                float a=nod*smoothstep(752.,779.,p.x)*(1.-smoothstep(144.,171.,p.y));
                vec2 q=neck+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-neck);
                float edge=1.-smoothstep(741.,777.,p.x);
                q.y+=cloth*edge*smoothstep(124.,146.,p.y)*(1.-smoothstep(165.,187.,p.y));
                vec2 shoulder=vec2(790.,171.);
                float r=arm*smoothstep(787.,818.,p.x)*smoothstep(148.,163.,p.y)*(1.-smoothstep(215.,230.,p.y));
                q=shoulder+mat2(cos(r),-sin(r),sin(r),cos(r))*(q-shoulder);
                float hand=smoothstep(799.,822.,p.x)*smoothstep(203.,222.,p.y)*(1.-smoothstep(231.,239.,p.y));
                q.x+=grip*hand*(p.x-813.)*.145;
                q.y+=grip*hand*2.75;
                q.y+=air*smoothstep(744.,776.,p.x)*(1.-smoothstep(797.,822.,p.x))*(1.-smoothstep(179.,228.,p.y));
                gl_FragColor=texture2D(tex0,q/dim48);
            }
        """)
    upper53("raise53","""
        arm=.09-.165*smoothstep(.76,1.03,t);
    """)
    upper53("point53","""
        arm=-.112*(1.-smoothstep(1.10,1.58,t))+.069*smoothstep(1.62,2.64,t);
        nod=.087*smoothstep(1.29,2.24,t);
        cloth=5.*sin(2.85*(t-1.1))*smoothstep(1.10,1.54,t)*(1.-smoothstep(2.,3.,t));
    """)
    upper53("lower53","""
        arm=.069+.049*smoothstep(.06,.56,t);
        nod=.087+.23*smoothstep(.04,.61,t);
    """)
    upper53("wrist53","""
        arm=-.104+.181*smoothstep(.56,1.13,t);
        nod=-.124*(1.-smoothstep(.56,1.17,t));
    """)
    upper53("listen53","""
        nod=.163*smoothstep(1.38,2.49,t)-.075*smoothstep(3.13,3.97,t);
        cloth=6.2*sin(3.61*(t-1.17))*smoothstep(1.17,1.64,t)*(1.-smoothstep(1.85,2.77,t));
        air=1.4*smoothstep(1.18,1.79,t)-2.6*smoothstep(1.79,3.19,t);
    """)
    upper53("ask53","""
        nod=.088+.063*smoothstep(.1,.64,t);
        air=-1.2+2.7*smoothstep(.14,.72,t);
        grip=.72*smoothstep(.33,.77,t);
    """)
    upper53("close53","""
        grip=.31+.69*smoothstep(1.21,1.72,t)-.54*smoothstep(2.26,3.31,t);
        nod=.045*smoothstep(1.15,1.79,t)-.099*smoothstep(1.79,2.92,t);
        air=2.6*smoothstep(1.1,1.6,t)-3.2*smoothstep(1.6,2.69,t);
    """)
    upper53("turn53","""
        grip=.46+.43*smoothstep(1.04,1.29,t);
        nod=-.054-.34*smoothstep(1.11,1.73,t)+.07*smoothstep(1.73,2.54,t);
        air=-.6+3.54*smoothstep(1.04,1.53,t)-2.97*smoothstep(1.53,2.19,t);
        cloth=4.*sin(6.*(t-1.12))*smoothstep(1.12,1.59,t)*(1.-smoothstep(1.65,2.61,t));
    """)

    # Small transparent mesh. Use the watercolour all the way round the return
    # bend. Distance along the coil determines when the tapered tip passes.
    renpy.register_shader("pp53.coil",glsl=100,variables="""
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
        uniform float u_coil53;
    """,fragment_300="""
        vec2 size53=vec2(160.,76.);
        float t53=u_coil53;
        vec2 p53=v_tex_coord*size53-vec2(8.,22.);
        float enter53=smoothstep(1.04,1.38,t53);
        float hide53=smoothstep(1.33,1.44,t53);
        float slip53=smoothstep(1.36,2.61,t53);
        float lift53=smoothstep(.07,.71,t53)-smoothstep(.91,1.29,t53);
        p53.x-=19.*(1.-enter53);
        p53.y+=13.*lift53*(1.-smoothstep(3.,31.,p53.x))*(1.-smoothstep(12.,28.,p53.y));
        p53.y+=sin(p53.x*.095+8.6*t53)*smoothstep(23.,55.,p53.x)*(.96*lift53+2.*sin(3.14159*slip53));
        float along53=(p53.y<28.)?p53.x:230.-p53.x;
        if(p53.x>103.)along53=115.+8.*atan(p53.y-27.7,max(.01,p53.x-103.));
        float limit53=216.-218.*slip53;
        vec2 uv53=p53;
        float neck53=(1.-smoothstep(13.,27.,p53.x))*(1.-smoothstep(19.,28.,p53.y));
        uv53.x+=hide53*10.*neck53;
        uv53.y+=hide53*neck53*max(0.,7.2-abs(p53.x-8.)*.60);
        float mid53=19.5-2.*smoothstep(54.,83.,p53.x)+2.*smoothstep(94.,105.,p53.x);
        mid53-=15.*(1.-smoothstep(4.,26.,p53.x));
        if(p53.y>=28.)mid53=37.-2.*smoothstep(85.,106.,p53.x);
        float taper53=1.-smoothstep(0.,34.,limit53-along53);
        uv53.y+=(p53.y-mid53)*taper53*2.4*(1.-smoothstep(89.,105.,p53.x))*smoothstep(0.,.18,slip53);
        // Keep inverse samples on their own side of the loop. A thin tip
        // cannot pick up the opposite strand when its width approaches zero.
        if(p53.x<103.){
            if(p53.y<28.)uv53.y=min(27.,uv53.y);
            else uv53.y=max(29.,uv53.y);
        }
        vec4 ink53=texture2D(tex0,clamp((uv53+vec2(8.,22.))/size53,vec2(0.),vec2(1.)));
        gl_FragColor=ink53*smoothstep(-.5,1.,p53.x)*smoothstep(0.,3.,limit53-along53);
    """)
    class Coil53:
        def __init__(self,start):self.start=start
        def __call__(self,tr,st,at):
            t=0. if still35() else max(0.,clock11.monotonic()-self.start)/scale35()
            tr.u_coil53=t
            return .018 if not still35() and t<2.62 else None
    class Exit53(renpy.Displayable):
        def __init__(self,start,**kwargs):
            super(Exit53,self).__init__(**kwargs)
            self.start=start
            body=Transform(ready14["snake_wall"],crop=(330,873,420,142),xysize=(118,40))
            sheet=Composite((160,76),(8,22),Transform(body,xzoom=-1.))
            self.coil=Transform(sheet,mesh=True,shader="pp53.coil",function=Coil53(start),u_coil53=0.)
        def visit(self):return [self.coil]
        def render(self,width,height,st,at):
            r=renpy.Render(1280,425)
            if not renpy.is_skipping() and not renpy.in_rollback():
                if still35() or clock11.monotonic()-self.start<2.63*scale35():
                    r.blit(renpy.render(self.coil,160,76,st,at),(950,321))
            return r

    register48("reach53","""
        vec2 p=pt48;
        float t=t48;
        float extend=smoothstep(.07,.73,t);
        vec2 q=p;
        float upper=1.-smoothstep(188.,217.,p.y);
        float palm=smoothstep(460.,610.,p.x)*(1.-smoothstep(666.,710.,p.x))*smoothstep(125.,157.,p.y)*(1.-smoothstep(258.,287.,p.y));
        q.x+=(23.-34.*extend)*palm;
        q.y+=mix(5.,13.,upper)*palm*(1.-1.34*extend);
        float lean=smoothstep(312.,422.,p.x)*(1.-smoothstep(483.,545.,p.x))*(1.-smoothstep(159.,267.,p.y));
        q.x+=lean*(5.-14.*extend);
        q.y-=lean*3.8*extend;
        float child=smoothstep(708.,766.,p.x)*(1.-smoothstep(839.,894.,p.x))*(1.-smoothstep(158.,241.,p.y));
        float fall=smoothstep(.27,.86,t);
        q+=vec2(22.,-14.)*child*fall;
        gl_FragColor=texture2D(tex0,q/dim48);
    """)
    register48("brace53","""
        vec2 p=pt48;
        float t=t48;
        float load=18.*smoothstep(.77,1.07,t)-11.*smoothstep(1.07,1.49,t)+2.*smoothstep(1.5,1.96,t);
        float child=smoothstep(383.,549.,p.x)*(1.-smoothstep(710.,749.,p.x));
        float planted=1.-smoothstep(267.,356.,p.y);
        vec2 q=p;
        q.y-=load*child*planted;
        q.x+=child*planted*(11.*smoothstep(.78,1.16,t)+6.*smoothstep(1.42,2.07,t));
        float head=smoothstep(417.,500.,p.x)*(1.-smoothstep(595.,626.,p.x))*(1.-smoothstep(114.,184.,p.y));
        q.y-=head*(5.4*smoothstep(.96,1.28,t)-2.5*smoothstep(1.28,1.92,t));
        float shoes=smoothstep(445.,475.,p.x)*(1.-smoothstep(526.,556.,p.x))*smoothstep(297.,345.,p.y);
        q.x+=shoes*(12.*smoothstep(.85,1.21,t)-9.*smoothstep(1.21,1.73,t));
        q.y-=shoes*load*.38;
        gl_FragColor=texture2D(tex0,q/dim48);
    """)
    # No extra percussion. Each small tug draws the folds into the same fist.
    register48("pulse53","""
        float t=t48;
        vec2 p=pt48;
        float beat=0.;
        for(int i=0;i<4;i++){
            float d=t-(2.63+float(i)*.435);
            beat+=smoothstep(-.061,.042,d)-smoothstep(.042,.226,d);
        }
        float hold=smoothstep(2.19,2.69,t)-.36*smoothstep(4.11,4.91,t);
        vec2 dif=p-vec2(565.,161.);
        float fold=1.-smoothstep(22.,252.,length(dif));
        vec2 q=p+dif*fold*(.115*hold+.032*beat);
        float wrist=(1.-smoothstep(703.,1056.,p.x))*smoothstep(309.,555.,p.x)*(1.-smoothstep(262.,412.,p.y));
        q+=wrist*vec2(-12.*hold-1.9*beat,5.4*hold+3.1*beat);
        gl_FragColor=texture2D(tex0,q/dim48);
    """)

init 39 python:
    # Keep the entry, visibility and replay rules of snake25 and the A42 stills.
    Exit25=Exit53
    def install53():
        def wall(n,which,motion,end):
            pos=stage34[253 if motion=="settle53" else n][which][1][1][0]
            name,x,y,z=pos
            paper=Transform("plates/A23-dusk.png",xysize=(1280,720),alpha=[.65,.73,.83,.94,1.][n-253])
            body=Composite((1280,720),(x,y),Transform(name,zoom=z))
            return Composite((1280,720),(0,0),Solid("#faf6ea"),(0,0),paper,(0,0),rig48(body,n,motion,end))
        def play(n,parts,wait,fade=0.):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(waits35.get(n,0.),wait)
            scene=Page35(n,[obj for sec,obj in parts],[sec for sec,obj in parts],final34[pg],fade)
            scenes34[pg]=scene
            renpy.image("plate "+plate_ids[pg],scene)
        play(253,[(0.,scenes34[book_ids[252]].parts[0]),(1.06,wall(253,3,"knees53",3.79))],4.26,.13)
        play(254,[(0.,wall(254,3,"settle53",.74)),(.76,wall(254,2,"raise53",1.1)),(1.1,wall(254,3,"point53",3.06))],3.52)
        play(255,[(0.,wall(255,0,"lower53",.62)),(.56,wall(255,1,"wrist53",1.19)),(1.17,wall(255,2,"listen53",4.01))],4.74)
        play(256,[(0.,wall(256,0,"ask53",.78)),(.77,wall(256,1,"ask53",1.21)),(1.21,wall(256,2,"close53",3.35))],4.06)
        play(257,[(0.,wall(257,0,"turn53",2.69))],3.57)
        play(258,[(0.,rig48(art34[321],258,"reach53",.87)),(.81,rig48(art34[322],258,"brace53",2.26)),(2.14,rig48(art34[323],258,"pulse53",5.))],5.29)
    install53()
