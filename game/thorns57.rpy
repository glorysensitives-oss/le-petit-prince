# A57 · Quatre petites épines. Times are in page seconds, including slow reading.
init 13 python:
    register48("palm57","""
        vec2 p=pt48;
        float t=t48;
        // Four fingertips release their weight at slightly different times.
        float idx=clamp((p.y-185.-.31*(p.x-690.))/112.,0.,1.);
        float reach=smoothstep(536.,766.,p.x)*(1.-smoothstep(829.,916.,p.x));
        float pressure=1.-smoothstep(.29+.41*idx,1.39+.53*idx,t);
        float bend=sin(3.14159*pressure);
        float lift=smoothstep(.71,2.11,t);
        float wrist=1.-smoothstep(18.,245.,length(p-vec2(498.,209.)));
        float tips=reach*smoothstep(118.,191.,p.y)*(1.-smoothstep(333.,383.,p.y));
        vec2 q=p+tips*vec2(24.*pressure+3.7*bend,-8.*pressure+6.*bend);
        q+=wrist*vec2(6.1*lift,6.7*lift-2.3*bend);
        q.y+=smoothstep(60.,272.,p.x)*(1.-smoothstep(397.,566.,p.x))*(1.-smoothstep(127.,281.,p.y))*6.3*lift;
        vec4 paper=texture2D(tex0,q/dim48);
        // The narrow ochre shadow under the fingers grows lighter.
        float shade=1.-smoothstep(0.,51.,abs(p.y-309.-.15*(p.x-578.)));
        paper.rgb*=1.-.042*(1.-lift)*shade*reach;
        gl_FragColor=paper;
    """)

    register48("bloom57","""
        vec2 p=pt48;
        if(p.x>399. && p.x<647. && p.y<375.){
            float t=max(0.,t48-2.08);
            float gust=smoothstep(.22,1.41,t)-1.36*smoothstep(1.41,2.64,t)+.36*smoothstep(2.64,3.92,t);
            float sway=1.-smoothstep(167.,357.,p.y);
            vec2 q=p-vec2(14.,-2.3)*gust*sway;
            float petal=-.099*gust*(1.-smoothstep(164.,221.,q.y));
            vec2 pivot=vec2(519.,175.);
            q=pivot+mat2(cos(petal),-sin(petal),sin(petal),cos(petal))*(q-pivot);
            float leaf=smoothstep(535.,567.,q.x)*smoothstep(278.,294.,q.y)*(1.-smoothstep(313.,322.,q.y));
            q.y+=leaf*4.6*sin(5.3*t)*smoothstep(.3,.86,t)*(1.-smoothstep(2.1,3.65,t));
            vec4 pigment=texture2D(tex0,q/dim48);
            vec2 dew=q-vec2(464.,154.5);
            float light=sin(3.14159*smoothstep(1.37,2.52,t));
            pigment.rgb=mix(pigment.rgb,vec3(1.,.99,.94),light*.68*(1.-smoothstep(.5,2.9,length(dew))));
            gl_FragColor=pigment;
        }
    """)

    register48("sole57","""
        vec2 p=pt48;
        float t=t48;
        // Swing the ankle forward, then transfer weight to the ball of the foot.
        float swing=smoothstep(.19,1.33,t);
        float land=smoothstep(1.26,1.76,t);
        float a=.105*(1.-swing)-.091*sin(3.14159*swing)+.135*land;
        vec2 heel=vec2(572.,356.);
        vec2 travel=vec2(-99.,-41.)*(1.-swing);
        travel.y-=13.*sin(3.14159*swing);
        vec2 q=heel+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-heel-travel);
        // In the original painting the shadow and the shoe share one layer.
        // Keep the bank of sand fixed. Sample paper from beside the boot.
        float bottom=366.-.119*(p.x-568.)-.00037*pow(max(p.x-620.,0.),2.);
        bottom-=.0026*pow(max(p.x-739.,0.),2.);
        bottom=max(bottom,283.);
        bottom=mix(bottom,296.-.18*max(0.,p.x-456.),1.-smoothstep(544.,554.,p.x));
        float old=smoothstep(239.,283.,p.x)*(1.-smoothstep(856.,870.,p.x))*(1.-smoothstep(bottom-3.,bottom+9.,p.y));
        vec2 clean=vec2(1049.+.37*(p.x-544.),min(p.y,211.)+.31*max(0.,p.y-211.));
        vec4 base=mix(gl_FragColor,texture2D(tex0,clean/dim48),old);
        // Continue the thin shadow under the lifted heel, fading towards the toe.
        float sand=smoothstep(496.,549.,p.x)*(1.-smoothstep(616.,752.,p.x))*smoothstep(309.,339.,p.y)*(1.-smoothstep(354.,369.,p.y));
        float offset=max(0.,p.x-529.);
        vec2 sandUV=vec2(526.-.47*offset,p.y-.16*offset+.22*max(0.,p.x-580.));
        base=mix(base,texture2D(tex0,sandUV/dim48),sand);
        float penumbra=length((p-vec2(678.+travel.x,347.+.17*travel.y))/vec2(158.,14.+7.*(1.-land)));
        base.rgb*=1.-(.066+.119*land)*(1.-smoothstep(0.,1.,penumbra));
        float rim=361.-.119*(q.x-568.)-.00039*pow(max(q.x-620.,0.),2.);
        rim-=.00282*pow(max(q.x-739.,0.),2.)+2.*max(0.,q.x-846.);
        rim=mix(rim,293.-.30*max(0.,q.x-447.),1.-smoothstep(553.,561.,q.x));
        float ink=(1.-smoothstep(rim-3.,rim+1.,q.y))*smoothstep(222.,325.,q.x)*(1.-smoothstep(854.,858.,q.x));
        vec4 shoe=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
        ink*=1.-smoothstep(.872,.947,shoe.g)*smoothstep(242.,293.,q.y);
        ink*=1.-smoothstep(345.,354.,p.y)*smoothstep(676.,817.,p.x);
        ink*=1.-smoothstep(0.,2.6,q.y-354.+.159*(q.x-584.))*smoothstep(623.,657.,q.x);
        ink*=1.-smoothstep(342.,355.,q.y)*(1.-smoothstep(560.,569.,q.x));
        ink*=1.-smoothstep(268.,286.,q.y)*(1.-smoothstep(554.,561.,q.x))*smoothstep(472.,523.,q.x);
        base=mix(base,shoe,ink);
        // One fine, advancing dash near the ankle. No screen flash.
        float ray=smoothstep(1.84,2.22,t);
        float dx=p.x-501.;
        float dy=p.y-(287.-.31*dx-.0041*dx*dx);
        float length57=119.*ray;
        float trace=smoothstep(-11.,2.,dx)*(1.-smoothstep(length57-6.,length57+1.,dx));
        trace*=smoothstep(length57-81.,length57-46.,dx)*sin(3.14159265*ray);
        base.rgb=mix(base.rgb,vec3(.93,.63,.046),trace*(1.-smoothstep(.95,2.9,abs(dy))));
        base.rgb=mix(base.rgb,vec3(1.,.91,.39),trace*(1.-smoothstep(.42,1.15,abs(dy+.49))));
        gl_FragColor=base;
    """)

    # Coordinates in the supplied 720 px transparent profile. Extend its canvas
    # before rasterization so the shoulder can pass beyond the original edges.
    renpy.register_shader("pp57.body",glsl=100,variables="""
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
        uniform vec4 u_pose57;
    """,fragment_300="""
        vec2 sheet=vec2(1152.,864.);
        vec2 pad=vec2(0.,88.);
        vec2 spot=v_tex_coord*sheet-pad;
        float phase=u_pose57.x;
        float bend=u_pose57.y;
        float loose=u_pose57.z;
        float gust=u_pose57.w;
        // Hold the forward toe in the sand after the weight transfers.
        vec2 pivot=vec2(410.,667.);
        vec2 foot=pivot+vec2(0.,26.*smoothstep(0.,.285,phase));
        float shin=1.671*phase-.057*bend;
        float thigh=1.661*phase+.056*bend;
        float spine=1.267*phase+.117*bend;
        float neck=1.32*phase+.152*bend-.022*gust;
        mat2 leg=mat2(cos(shin),-sin(shin),sin(shin),cos(shin));
        mat2 femur=mat2(cos(thigh),-sin(thigh),sin(thigh),cos(thigh));
        mat2 chest=mat2(cos(spine),-sin(spine),sin(spine),cos(spine));
        mat2 skull=mat2(cos(neck),-sin(neck),sin(neck),cos(neck));
        vec2 knee=vec2(337.,522.);
        vec2 hip=vec2(345.,368.);
        vec2 collar=vec2(342.,242.);
        vec2 k=foot+(knee-pivot)*leg;
        vec2 h=k+(hip-knee)*femur;
        vec2 c=h+(collar-hip)*chest;
        vec2 lower=pivot+leg*(spot-foot);
        vec2 upper=knee+femur*(spot-k);
        vec2 trunk=hip+chest*(spot-h);
        vec2 face=collar+skull*(spot-c);
        vec2 q=mix(lower,upper,1.-smoothstep(494.,547.,upper.y));
        q=mix(q,trunk,1.-smoothstep(343.,403.,trunk.y));
        q=mix(q,face,1.-smoothstep(218.,258.,face.y));
        // Sleeve lags at the elbow. Near ground contact the weight pulls
        // the wrist forward, then the last movement is in the cloth.
        float arm=(1.-smoothstep(331.,372.,q.x))*smoothstep(261.,321.,q.y)*(1.-smoothstep(465.,509.,q.y));
        q.x-=arm*smoothstep(290.,435.,q.y)*(-11.*bend+4.*loose);
        float tip=smoothstep(9.,78.,339.-q.x)*smoothstep(210.,241.,q.y)*(1.-smoothstep(276.,311.,q.y));
        q.y+=tip*(13.*gust+28.*bend-16.*loose);
        float settle=smoothstep(.81,1.,phase)*(1.-loose);
        q.x+=tip*(5.*loose-19.*settle);
        q.y-=tip*19.*settle;
        // As weight comes onto the ankle, let the trouser hem lie on the sand.
        q.x-=smoothstep(488.,614.,q.y)*(1.-smoothstep(638.,675.,q.y))*smoothstep(343.,402.,q.x)*17.*smoothstep(.86,1.,phase);
        vec4 figure=texture2D(tex0,clamp((q+pad)/sheet,vec2(0.),vec2(1.)));
        float edge=1.-smoothstep(691.,696.,spot.y);
        gl_FragColor=figure*edge;
    """)

    def pose57(t):
        # Use the angular acceleration integrated for A44. Slow the last
        # sweep enough to see the shoulder arrive and the scarf settle.
        u=max(0.,min(1.,(t-.38)/3.05))
        z=u*(len(arc_table44)-1)
        i=int(z)
        j=min(i+1,len(arc_table44)-1)
        gravity=(arc_table44[i]+(arc_table44[j]-arc_table44[i])*(z-i))/arc_table44[-1]
        phase=.52*gravity+.48*ease35(u)
        bend=sand44.sin(sand44.pi*phase)
        loose=ease35((t-3.11)/.32)-ease35((t-3.43)/.66)
        return (phase,bend,loose,0.)

    class Body57(Motion48):
        def __call__(self,tr,st,at):
            t=time36(self.n)
            if t is None:
                tr.u_pose57=(0.,0.,0.,0.)
                return .05 if not still35() else None
            if self.n==271:
                tr.u_pose57=(0.,0.,0.,sand44.sin(4.15*(t-2.56))*ease35((t-2.56)/.52)*(1.-ease35((t-3.17)/1.29)))
            else:tr.u_pose57=pose57(t)
            return .018 if t<self.end else None

    register48("sand57","""
        vec2 p=pt48;
        float u=smoothstep(.98,3.47,t48);
        float reach=22.+142.*u*u;
        float a=length((p-vec2(637.+reach*.47,320.))/vec2(reach*.69,2.6+1.6*u));
        float b=length((p-vec2(630.+17.*smoothstep(.36,1.77,t48),320.))/vec2(23.,3.9));
        gl_FragColor.rgb*=1.-.152*(1.-smoothstep(.04,1.,b))-.115*(1.-smoothstep(.13,1.,a));
    """)

init 43 python:
    def install57():
        profile="images/characters/prince/prince_profile.png"
        sheet=Composite((1152,864),(0,88),profile)
        empty=final34[book_ids[271]]
        def desert(n):
            sky=Transform(empty,mesh=True,shader="pp43.wash")
            floor=rig48(sky,n,"sand57",3.46) if n==272 else Transform(sky,mesh=True,shader="pp48.sand57",u_time48=0.)
            player=Transform(sheet,mesh=True,shader="pp57.body",function=Body57(n,4.49),u_pose57=(0.,0.,0.,0.))
            return Composite((1280,720),(0,0),floor,(537,105),Transform(player,zoom=.275,subpixel=True))
        def scene(n,parts,at,wait,soft,still):
            k=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(wait,waits35[n])
            frame=Page35(n,parts,[0.,at],still,soft)
            final34[k]=still
            scenes34[k]=frame
            renpy.image("plate "+plate_ids[k],frame)
        palm=scenes34[book_ids[269]].parts[0]
        bg,actors=stage34[270][-1][1]
        flower,x,y,scale=actors[0]
        # The supplied rose has three visible thorns. Take a second impression
        # of the right-facing thorn below the leaf, leaving the master intact.
        thorn=Transform(flower,crop=(575,532,25,39))
        plant=Composite((1080,1080),(522,883),thorn,(0,0),flower)
        memory=Composite((1280,720),(0,0),bg,(x,y),Transform(plant,zoom=scale))
        scene(270,[rig48(palm,270,"palm57",2.19),rig48(memory,270,"bloom57",6.08)],2.08,6.42,.77,memory)
        shoe=final34[book_ids[270]]
        scene(271,[rig48(shoe,271,"sole57",2.33),desert(271)],2.56,5.04,.32,shoe)
        # The same painted pose straddles the page turn. Only the words change.
        scene(272,[desert(272),empty],4.31,6.86,1.21,empty)
    install57()
