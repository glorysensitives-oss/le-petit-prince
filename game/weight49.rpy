# A49. Kinematic cues in normalized page seconds. All art comes from the existing project.
init 5 python:
    register48("grip49","""
        vec2 p=pt48;
        if(p.x<519. && p.y<308.){
            // Clear the old hand from the paper. The lever and rails are a fixed plate.
            float rim=239.2-.080*(p.x-285.);
            float cap=length((p-vec2(264.,271.))/vec2(26.5,32.5));
            float above=1.-smoothstep(rim-1.,rim+.7,p.y);
            vec4 paper=texture2D(tex0,vec2(600.+.5*p.x,7.+.46*p.y)/dim48);
            float clear=above*smoothstep(.94,1.04,cap)*(1.-smoothstep(459.,487.,p.x));
            gl_FragColor=mix(gl_FragColor,paper,clear);
            // Restore the two short areas where the original fingers touch the handle.
            float contactZone=max(1.-smoothstep(11.,16.,abs(p.x-385.)),1.-smoothstep(8.,12.,abs(p.x-427.)));
            vec4 grain=texture2D(tex0,(p+vec2(0.,15.))/dim48);
            grain.rgb*=mix(.72,1.,smoothstep(rim-.1,rim+2.,p.y));
            gl_FragColor=mix(gl_FragColor,grain,contactZone*smoothstep(rim-.9,rim+.1,p.y)*(1.-smoothstep(rim+5.,rim+9.,p.y)));
            // Approach, index contact, then the remaining fingers curl around the wood.
            float in49=smoothstep(.10,.53,t48);
            float close49=smoothstep(.39,.81,t48);
            vec2 elbow=vec2(47.,51.);
            float rot=-.112*(1.-in49)+.037*close49;
            vec2 v=elbow+mat2(cos(rot),-sin(rot),sin(rot),cos(rot))*(p-elbow);
            vec2 knuckle=vec2(331.,143.);
            float joint=smoothstep(288.,348.,v.x)*smoothstep(118.,174.,v.y);
            float bend=joint*(.204*close49+.077*smoothstep(.55,.82,t48));
            vec2 q=knuckle+mat2(cos(bend),-sin(bend),sin(bend),cos(bend))*(v-knuckle);
            q.y-=9.*joint*close49;
            // Opposed thumb contacts the near side. No wood can follow the wrist.
            float thumb=smoothstep(236.,270.,v.x)*(1.-smoothstep(298.,327.,v.x))*smoothstep(187.,219.,v.y);
            q.x-=4.*thumb*close49;
            q.y-=6.*thumb*close49;
            float tip=1.-smoothstep(2.,16.,abs(q.x-385.));
            float edge=236.7-.08*(q.x-285.)+7.6*tip;
            edge+=3.1*(1.-smoothstep(6.,22.,abs(q.x-291.)));
            edge-=min(16.,.016*pow(max(0.,282.-q.x),2.));
            edge-=min(5.,.059*pow(max(0.,q.x-300.),2.))*(1.-smoothstep(307.,327.,q.x));
            edge-=6.*smoothstep(427.,440.,q.x);
            float mask=(1.-smoothstep(edge-1.3,edge+.25,q.y))*(1.-smoothstep(455.,462.,q.x));
            mask*=1.-smoothstep(234.,239.,q.y)*smoothstep(302.,315.,q.x)*(1.-smoothstep(368.,376.,q.x));
            mask*=1.-smoothstep(208.,228.,q.y)*(1.-smoothstep(228.,248.,q.x));
            vec4 hand=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
            float matter=smoothstep(.019,.103,.985-hand.r+.57*(.919-hand.b));
            gl_FragColor=mix(gl_FragColor,hand,mask*matter);
            float shadow=exp(-.005*(p.y-rim-4.)*(p.y-rim-4.))*smoothstep(264.,301.,p.x)*(1.-smoothstep(419.,459.,p.x));
            gl_FragColor.rgb*=1.-.085*in49*shadow;
        }
    """)

    # A small recoil in the shoulders and hands as the load reaches the end of the pull.
    register48("brace49","""
        vec2 p=pt48;
        if(p.x>477. && p.x<753. && p.y<363.){
            float u=1.-smoothstep(.16,.84,t48)+.105*smoothstep(.84,1.05,t48);
            float a=.094*u;
            vec2 pin=vec2(541.,340.);
            vec2 body=pin+mat2(cos(a),sin(a),-sin(a),cos(a))*(p-pin);
            float arm=smoothstep(484.,526.,p.x)*(1.-smoothstep(235.,300.,p.y));
            vec2 rope=p+vec2(0.,4.7*u*arm);
            vec2 q=mix(rope,body,smoothstep(499.,567.,p.x));
            // Hold the wooden upright and the ground still.
            float visible=smoothstep(488.,499.,p.x)*(1.-smoothstep(309.,344.,p.y))*(1.-smoothstep(702.,740.,p.x));
            gl_FragColor=texture2D(tex0,mix(p,q,visible)/dim48);
        }
    """)
    register48("take49","""
        vec2 p=pt48;
        if(p.x<1110. && p.y<438.){
            // The smaller hands open a fraction before the downward pull.
            float release=smoothstep(.05,.54,t48);
            float force=smoothstep(.28,.91,t48)-.08*smoothstep(.91,1.13,t48);
            float weight=smoothstep(95.,530.,p.x)*(1.-smoothstep(633.,717.,p.x));
            vec2 q=p;
            q.y-=32.*force*weight*(1.-smoothstep(288.,416.,p.y));
            q.y=abs(q.y);
            vec4 pull=texture2D(tex0,q/dim48);
            if(p.x>558. && p.y>206.){
                vec4 paper=texture2D(tex0,vec2(796.+.21*p.x,32.+.29*p.y)/dim48);
                float face=246.-.45*max(0.,q.x-605.)-1.29*max(0.,q.x-616.);
                float clear=smoothstep(face-.7,face+1.,q.y)*smoothstep(597.,600.,p.x)*smoothstep(209.,229.,p.y);
                clear=max(clear,smoothstep(643.,654.,p.x)*smoothstep(212.,234.,p.y));
                float fringe=smoothstep(254.,258.,q.y)*smoothstep(565.,573.,p.x)*(1.-smoothstep(575.,579.,p.x))*(1.-smoothstep(281.,303.,q.y));
                pull=mix(pull,paper,max(clear,fringe)*smoothstep(.0,.13,release));
                float reach=release*(1.-smoothstep(716.,1020.,p.x));
                vec2 v=p-vec2(39.,5.)*reach;
                float tipY=min(30.,max(0.,264.-v.y));
                float left=597.7+.026*tipY*tipY+.00062*tipY*tipY*tipY;
                left+=4.*smoothstep(268.,276.,v.y)+7.*smoothstep(289.,303.,v.y);
                left+=8.*smoothstep(297.,320.,v.y)*(1.-smoothstep(311.,330.,v.y));
                float near=smoothstep(left-.65,left+1.4,v.x);
                near*=smoothstep(233.,236.,v.y)+(1.-smoothstep(233.,236.,v.y))*smoothstep(664.,697.,v.x);
                near*=smoothstep(199.,219.,v.y);
                float cuffInk=smoothstep(676.,745.,p.x)*smoothstep(176.,215.,p.y);
                near=max(near,cuffInk);
                v.x+=max(0.,602.2-v.x)*.89;
                pull=mix(pull,texture2D(tex0,v/dim48),near);
            }
            gl_FragColor=pull;
        }
    """)

    # Each pose of the bucket is rendered exactly once. The wrist is sampled from
    # the other plate (packed at +760px) and composited in front of the staves.
    register48("carry49","""
        vec2 p=pt48;
        if(p.x>=760. && p.x<1240. && p.y<411.){
            gl_FragColor=texture2D(tex0,vec2((750.-(p.x-760.)*.23)/1280.,p.y/720.));
        }
        if(p.x<749. && p.y<411. && t48<3.93){
            float u=clamp((t48-1.66)/.68,0.,1.);
            float travel=smoothstep(0.,1.,u);
            float arc=sin(3.1415926*u);
            float dt=max(0.,t48-2.34);
            float damping=exp(-5.9*dt);
            float ring=sin(23.*dt)*damping;
            vec2 pivot=vec2(330.,189.);
            float scale=1.+.081*(1.-travel);
            vec2 d=vec2(129.*(1.-travel),8.*(1.-travel)-31.*arc-1.65*abs(ring));
            float rot=.044*sin(6.283185*u)*arc+.008*ring;
            vec2 q=pivot+mat2(cos(rot),-sin(rot),sin(rot),cos(rot))*(p-pivot-d)/scale;
            // A loaded wire bail trails the barrel, then swings freely about its rivets.
            float theta=.084*arc*sin(6.283185*u-.78)+.155*sin(14.3*dt)*exp(-3.98*dt);
            float handle=1.-smoothstep(159.,183.,q.y);
            q.x-=sin(theta)*(189.-q.y)*handle;
            q.y-=.5*theta*theta*(189.-q.y)*handle;
            // The water line counter-rotates. The existing sky and ripple effects
            // stay on the same surface, including after the barrel stops.
            vec2 local=q-pivot;
            float pool=1.-smoothstep(.62,.97,length(local/vec2(95.,18.)));
            q.y+=pool*(rot*local.x+(.045*arc+.063*exp(-3.7*dt)*sin(17.*dt))*local.x);
            vec4 bucket=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
            float dx=abs(q.x-330.);
            float side=105.8-.185*max(0.,q.y-195.);
            float floorY=331.-.00163*dx*dx;
            float rim=189.-23.*sqrt(max(0.,1.-pow(min(dx/106.,1.),2.)));
            float tub=(1.-smoothstep(side-1.,side+1.,dx))*smoothstep(rim-1.,rim+1.,q.y)*(1.-smoothstep(floorY-2.,floorY+1.,q.y));
            float hardware=(1.-smoothstep(5.,9.,abs(length((q-vec2(330.,183.))*vec2(1.,.99))-96.)))*(1.-smoothstep(179.,189.,q.y));
            hardware=max(hardware,(1.-smoothstep(23.,27.,dx))*(1.-smoothstep(6.,10.,abs(q.y-87.))));
            hardware=max(hardware,(1.-smoothstep(5.,10.,abs(dx-99.)))*(1.-smoothstep(9.,15.,abs(q.y-183.))));
            // Restore only the small part of stone formerly underneath the moving pail.
            vec4 paper=texture2D(tex0,vec2((590.+.27*p.x)/1280.,p.y/720.));
            float ledge=282.+.00075*(p.x-284.)*(p.x-284.);
            float sx=437.+abs(mod(p.x+22.,130.)-65.);
            float sy=p.y-ledge+290.+.29*(sx-437.);
            vec4 stone=texture2D(tex0,vec2(sx,sy)/dim48);
            vec4 sill=mix(paper,stone,smoothstep(ledge-2.,ledge+3.,p.y));
            float gone=1.-smoothstep(2.27,2.34,t48);
            float sil=108.-.17*max(0.,p.y-207.);
            float exposed=(1.-smoothstep(sil-1.,sil+4.,abs(p.x-330.)))*smoothstep(63.,74.,p.y)*(1.-smoothstep(330.,337.,p.y));
            float clearBail=(1.-smoothstep(150.,164.,p.y))*(1.-smoothstep(3.10,3.90,t48));
            gl_FragColor=mix(gl_FragColor,sill,exposed*max(gone,clearBail));
            float contact=smoothstep(2.24,2.35,t48)*(1.-smoothstep(2.38,2.81,t48));
            gl_FragColor.rgb*=1.-.096*contact*exp(-.056*abs(p.y-330.))*(1.-smoothstep(56.,91.,abs(p.x-330.)));
            gl_FragColor=mix(gl_FragColor,bucket,max(tub,hardware));
            // Forearm, palm and four visible finger contours. The little finger
            // releases first. The arm withdraws left, leaving a stationary pail.
            float off=smoothstep(2.45,3.25,t48);
            float unhook=smoothstep(2.37,2.77,t48);
            vec2 wrist=p-vec2(d.x-129.,d.y-8.)+vec2(338.*off,12.*off);
            wrist.y+=.14*(wrist.x-298.)*unhook*smoothstep(258.,345.,wrist.x);
            if(wrist.x>37. && wrist.x<459. && wrist.y>24. && wrist.y<361.){
                float x=wrist.x,y=wrist.y;
                float top= min(247.,215.+.535*(x-222.));
                top=mix(213.,top,smoothstep(232.,240.,x));
                top=mix(top,247.-.45*(x-294.),smoothstep(287.,298.,x));
                top=max(227.,top);
                float bottom=273.+.31*(x-178.)+.25*max(0.,x-279.);
                bottom+=1.5*smoothstep(285.,340.,x);
                float palm=smoothstep(top-1.7,top+1.,y)*(1.-smoothstep(bottom-1.,bottom+1.9,y))*(1.-smoothstep(344.,365.,x));
                float cuff=1.-smoothstep(1.,1.035,length((wrist-vec2(181.,240.))*vec2(.0149,.0157)));
                cuff*=1.-smoothstep(290.-.37*(x-198.),292.-.37*(x-198.),y)*smoothstep(168.,190.,x);
                cuff*=1.-smoothstep(302.,305.,y);
                cuff*=1.-smoothstep(239.,247.,x);
                float sleeve=(1.-smoothstep(157.,195.,x))*(1.-smoothstep(267.,275.,y));
                float reveal=max(palm,max(sleeve,cuff));
                vec2 f=wrist;
                // Thumb and fingers are separate capsules, clipped to the original ink.
                float thumb=length(f-vec2(clamp(x,341.,392.),239.5-.035*(x-374.)));
                float one=length(f-vec2(clamp(x,349.,441.),min(291.5,280.5+.185*(x-365.))));
                float two=length(f-vec2(clamp(x,344.,443.),min(316.,303.5+.232*(x-350.))));
                float three=length(f-vec2(clamp(x,341.,431.),333.-.00245*(x-393.)*(x-393.)));
                float four=length(f-vec2(clamp(x,345.,408.),349.-.002*(x-389.)*(x-389.)));
                reveal=max(reveal,1.-smoothstep(11.,13.,thumb));
                reveal=max(reveal,1.-smoothstep(9.6,12.,one-.034*max(0.,423.-x)));
                reveal=max(reveal,1.-smoothstep(9.6,12.,two-.031*max(0.,423.-x)));
                reveal=max(reveal,1.-smoothstep(9.,11.5,three-.034*max(0.,398.-x)));
                reveal=max(reveal,1.-smoothstep(6.,8.,four-.046*max(0.,387.-x)));
                vec4 skin=texture2D(tex0,(vec2(760.,0.)+wrist)/dim48);
                float pigment=smoothstep(.019,.093,.985-skin.r+.52*(.92-skin.b));
                float limit=299.+.54*(x-256.)-.47*max(0.,x-367.)-.29*max(0.,x-393.);
                limit+=4.8*smoothstep(376.,400.,x);
                reveal*=1.-smoothstep(limit-1.,limit+1.,y)*smoothstep(270.,316.,x);
                reveal*=1.-smoothstep(.03,.09,skin.b-skin.r+.038)*smoothstep(278.,330.,x);
                float dark=1.-smoothstep(.36,.53,skin.r);
                reveal*=1.-dark*smoothstep(206.,240.,x)*smoothstep(317.,350.,y);
                gl_FragColor=mix(gl_FragColor,skin,reveal*pigment);
            }
        }
    """)

    class GripClock49(Motion48):
        def __call__(self,tr,st,at):
            t=time36(self.n)
            if t is None:
                return super(GripClock49,self).__call__(tr,st,at)
            tr.u_time48=max(0.,t-.73)
            return .023 if tr.u_time48<self.end else None

    class Train49:
        def __call__(self,tr,st,at):
            t=time36(211)
            tr.u_moment40=(8. if t is None else max(0.,(t-1.22)/1.17),211.)
            if t is None:return .08 if not still35() and hold31.page!=book_ids[210] else None
            return .03 if t<3.64 else None

    class Drum49:
        def __call__(self,tr,st,at):
            t=time36(240)
            if t is None:
                tr.u_pull41=0.
                return .07 if not still35() and hold31.page!=book_ids[239] else None
            # Low-speed start, rope drawn through, then a little slack returns.
            tr.u_pull41=1.-1.098*ease35(max(0.,min(1.,(t-1.01)/.79)))+.098*ease35(max(0.,min(1.,(t-1.8)/.27)))
            return .025 if t<2.09 else None

init 35 python:
    def load49():
        def showpage(n,scene):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            scenes34[pg]=scene
            renpy.image("plate "+plate_ids[pg],scene)
        hand="trial25/hand_lever_v01.png"
        open49=rig48(hand,211,"grip49",.88)
        pose=Composite((1280,720),(250,7),Transform(art34[253],zoom=.39))
        moving=Transform(pose,mesh=True,shader="pp48.lever",function=GripClock49(211,1.55),u_time48=-1.)
        cabin=Composite((1280,720),(0,0),art34[271],(0,0),moving)
        action=Page35(211,[open49,cabin],[0.,.87],final34[book_ids[210]],0.)
        showpage(211,Transform(action,mesh=True,shader="pp40.paper",function=Train49(),u_moment40=(8.,211.)))
        beat35[211]=1.385
        waits35[211]=5.31
        for i,card in enumerate(picks48):
            if card[0]==211:picks48[i]=(211,hand,"握紧扳杆","Le levier")
        pull=rig48(art34[312],240,"brace49",1.07)
        drum=Transform(art34[313],mesh=True,shader="pp41.pulley",function=Drum49(),u_pull41=0.)
        showpage(240,Page35(240,[pull,drum],[0.,.96],final34[book_ids[239]],.10))
        take=rig48(art34[314],242,"take49",1.12)
        wet=Transform(art34[315],mesh=True,shader="pp41.sky",function=Sky41(False),u_sky41=(8.,0.))
        rise=rig48(wet,242,"bucket",2.05)
        dock=Transform(final34[book_ids[241]],mesh=True,shader="pp41.sky",function=Sky41(True),u_sky41=(8.,1.))
        packed=Composite((1280,720),(0,0),dock,(760,0),Transform(art34[315],crop=(0,0,480,410)))
        setdown=rig48(packed,242,"carry49",4.02)
        showpage(242,Page35(242,[take,rise,setdown],[0.,1.05,1.66],final34[book_ids[241]],0.))
    load49()
