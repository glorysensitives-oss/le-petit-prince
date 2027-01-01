# A52 / Demain, un an déjà. Reuse the last pose of P247 without resetting it.
init 8 python:
    register48("year52","""
        vec2 p=pt48;
        if(p.x>514. && p.x<810. && p.y<220.){
            float t=t48;
            float lift=smoothstep(1.32,2.61,t)-.44*smoothstep(3.09,3.93,t);
            vec2 joint=vec2(681.,134.);
            float a=-.154*lift*smoothstep(622.,668.,p.x)*(1.-smoothstep(118.,147.,p.y));
            vec2 q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            float lag=clamp((664.-p.x)/100.,0.,1.);
            float cloth=lag*smoothstep(68.,94.,p.y)*(1.-smoothstep(141.,168.,p.y));
            q.y+=cloth*6.7*(smoothstep(.56*lag,.99+.56*lag,t)-smoothstep(1.2+.48*lag,2.78+.48*lag,t));
            vec2 gaze=q-vec2(722.4,115.7);
            q-=vec2(1.5,-1.5)*smoothstep(1.09,1.52,t)*(1.-smoothstep(2.7,3.4,t))*(1.-smoothstep(3.,7.,length(gaze)));
            vec4 ink=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
            vec2 lip=q-vec2(718.2,134.);
            float say=smoothstep(.28,.53,t)-smoothstep(.58,.92,t)+.77*(smoothstep(2.34,2.64,t)-smoothstep(2.75,3.13,t));
            ink.rgb=mix(ink.rgb,vec3(.56,.31,.19),say*(1.-smoothstep(.69,1.18,length(vec2(lip.x/2.88,(lip.y+.32*lip.x)/1.38)))));
            gl_FragColor=ink;
        }
    """)
    register48("morning52","""
        vec2 p=pt48;
        if(p.x>678. && p.x<1120. && p.y<369.){
            float t=t48;
            float u=1.-smoothstep(.24,1.33,t);
            vec2 joint=vec2(979.,178.);
            float a=.098*u*(1.-smoothstep(131.,272.,p.y));
            vec2 q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            // Head comes down into the pilot's field of view. Leave both heels fixed.
            q.y+=min(0.,q.y)*-1.;
            q.y+=5.2*smoothstep(920.,1012.,p.x)*sin(3.7*t)*smoothstep(52.,75.,p.y)*(1.-smoothstep(110.,144.,p.y));
            gl_FragColor=texture2D(tex0,q/dim48);
        }
    """)
    # Reveal the existing impressions in decreasing size, with no added path.
    def prints52():
        shader="""
            vec2 p=pt48;
            if(p.x>399. && p.x<1000. && p.y>269. && p.y<338.){
        """
        for i,(x,y,r) in enumerate([(436,284,14),(500,300,14),(553,301,12),(610,316,13),(661,313,11),(706,322,11),(742,316,10),(778,320,10),(810,311,9),(845,312,9),(869,302,9),(897,303,8),(920,295,8),(941,298,7),(960,291,6),(979,292,6)]):
            wait=2.02+i*.184-.0037*i*i
            shader+="""
                {
                    vec2 d=p-vec2(%f,%f);
                    float inside=1.-smoothstep(.78,1.10,length(vec2(d.x/%f,(d.y-d.x*.133)/4.65)));
                    if(inside>0.){
                        vec4 clean=texture2D(tex0,(p+vec2(0.,8.))/dim48);
                        gl_FragColor=mix(gl_FragColor,clean,inside*(1.-smoothstep(%f,%f,t48)));
                    }
                }
            """%(x,y,r,wait,wait+.19)
        return shader+"}"
    register48("prints52",prints52())
    register48("quiet52","""
        vec2 p=pt48;
        if(p.x>414. && p.x<574. && p.y<227.){
            vec2 q=p;
            float a=smoothstep(.35,1.4,t48)-smoothstep(1.79,3.75,t48);
            q.y+=4.5*a*smoothstep(500.,551.,p.x);
            q.x-=1.65*a*smoothstep(165.,192.,p.y);
            vec4 ink=texture2D(tex0,q/dim48);
            float cheek=length((q-vec2(472.,99.))/vec2(10.,7.));
            ink.rgb*=1.-vec3(.016,.216,.208)*smoothstep(1.28,2.62,t48)*(1.-smoothstep(.07,1.,cheek));
            gl_FragColor=ink;
        }
    """)
    register48("rouge52","""
        // The hand remains at the lips. Only the eyes move. The narrator is guessing.
        vec2 p=pt48;
        float t=t48;
        vec2 q=p;
        float look=smoothstep(1.75,2.15,t)-.45*smoothstep(3.39,3.90,t);
        float eyes=min(length(p-vec2(903.,154.)),length(p-vec2(946.,159.)));
        q-=vec2(-2.35,3.34)*look*(1.-smoothstep(7.,14.,eyes));
        float sleeve=smoothstep(987.,1085.,q.x)*smoothstep(211.,247.,q.y)*(1.-smoothstep(303.,344.,q.y));
        q.y+=sleeve*4.2*sin(3.3*t)*(1.-smoothstep(3.27,4.22,t));
        vec4 portrait=texture2D(tex0,q/dim48);
        float red=smoothstep(1.44,2.86,t)-.23*smoothstep(3.26,4.10,t);
        float flush=1.-smoothstep(.05,1.17,length((q-vec2(962.,178.))/vec2(27.,17.)));
        flush+=.54*(1.-smoothstep(.06,1.,length((q-vec2(899.,174.))/vec2(9.,11.))));
        flush+=.49*(1.-smoothstep(.07,1.,length((q-vec2(995.,177.))/vec2(11.,9.))));
        float pigment=.91+.09*sin(.85*q.x+.23*q.y)*sin(.56*q.y);
        portrait.rgb*=1.-vec3(.015,.263,.23)*red*flush*pigment;
        gl_FragColor=portrait*(1.-smoothstep(309.,406.,p.y));
    """)
    register48("evening52","""
        vec2 p=pt48;
        float t=t48;
        if(p.x>821. && p.x<1044. && p.y>62. && p.y<244.){
            // The forearm rotates around the seam at the bent elbow. A smaller
            // counter-rotation at the wrist keeps the palm open.
            float lift=smoothstep(.27,1.38,t)-.235*smoothstep(1.49,2.15,t)+.16*smoothstep(2.63,3.20,t)-.37*smoothstep(3.47,4.36,t);
            vec2 elbow=vec2(872.,212.);
            float a=.568*(1.-lift)*smoothstep(846.,900.,p.x)*(1.-smoothstep(202.,238.,p.y));
            vec2 q=elbow+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-elbow);
            vec2 wrist=vec2(907.,155.);
            float b=-.19*(1.-lift)*smoothstep(887.,926.,q.x);
            q=wrist+mat2(cos(b),-sin(b),sin(b),cos(b))*(q-wrist);
            gl_FragColor=texture2D(tex0,q/dim48);
        }
        if(p.x>610. && p.x<821. && p.y<212.){
            float turn=smoothstep(1.48,2.22,t)-smoothstep(2.96,3.80,t);
            float a=.095*turn*(1.-smoothstep(124.,158.,p.y))*smoothstep(690.,724.,p.x);
            vec2 pivot=vec2(761.,150.);
            vec2 q=pivot+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-pivot);
            q.y+=4.4*(1.-smoothstep(635.,725.,p.x))*sin(3.4*t)*smoothstep(138.,165.,p.y)*(1.-smoothstep(188.,208.,p.y));
            gl_FragColor=texture2D(tex0,q/dim48);
        }
    """)

    class WaterSteps52(Motion48):
        def __call__(self,tr,st,at):
            t=time36(252)
            if t is None:return super(WaterSteps52,self).__call__(tr,st,at)
            # The sound file is not stretched. Slow reading delays its start only.
            lead=beat35[252]*scale35()-level35["audio/A25_F08_06_v01.wav"][3]
            tr.u_time48=min(self.end,t*scale35()-lead+.39)
            return .019 if tr.u_time48<self.end else None

    register48("steps52","""
        vec2 p=pt48;
        float t=t48;
        if(p.x>61. && p.x<352. && p.y>64. && p.y<401.){
            // Contacts at .615, 1.69 and 2.815, on the three original water pulses.
            float u=smoothstep(.06,.615,t);
            float v=smoothstep(.72,1.69,t);
            float w=smoothstep(1.81,2.815,t);
            float left=u+w;
            float right=v;
            float stepL=sin(3.14159*u)+sin(3.14159*w);
            float stepR=sin(3.14159*v);
            float swing=stepL-stepR;
            float travel=smoothstep(.02,.80,t)+smoothstep(.68,1.91,t)+smoothstep(1.76,3.07,t);
            float rise=stepL+stepR;
            float follow=sin(8.4*max(0.,t-2.80))*exp(-2.9*max(0.,t-2.80));
            vec2 move=vec2(-10.6*travel+1.49*swing,-4.7*travel-2.81*rise+.82*follow);
            vec2 q=p-move;
            vec2 lf=vec2(-12.4*u-17.4*w,-7.6*u-8.2*w-10.2*stepL);
            vec2 rf=vec2(-21.6*right,-10.*right-9.4*stepR);
            // Split below the knee. Compute both inverse maps before
            // compositing, so each planted heel keeps its own coordinates.
            float thigh=smoothstep(231.,291.,q.y);
            vec2 leftMid=mix(move,.5*(move+lf)+vec2(-3.1,-2.1)*stepL,thigh);
            vec2 rightMid=mix(move,.5*(move+rf)+vec2(-2.8,-1.6)*stepR,thigh);
            vec2 l=p-mix(leftMid,lf,smoothstep(291.,339.,q.y));
            vec2 r=p-mix(rightMid,rf,smoothstep(279.,332.,q.y));
            float separate=smoothstep(293.,315.,q.y);
            float border=204.-2.*smoothstep(285.,317.,q.y);
            float side=smoothstep(border-12.,border+12.,.5*(l.x+r.x));
            vec2 leg=mix(l,r,side*(1.-separate));
            r=mix(leg,r,separate);
            float edge=mix(1.,1.-smoothstep(border-.6,border+.6,leg.x),separate);
            // The canteen and its leather strap swing out from the hand,
            // lagging behind the wrist once the last foot has landed.
            vec2 joint=vec2(227.,194.);
            float a=.106*swing-.031*follow;
            vec2 carried=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(q-joint);
            vec2 handle=vec2(240.,252.);
            float s=.163*(sin(3.14159*smoothstep(.13,.89,t))-sin(3.14159*smoothstep(.92,1.96,t))+sin(3.14159*smoothstep(2.01,3.07,t)))+.085*follow;
            float angle=s*smoothstep(249.,266.,carried.y);
            carried=handle+mat2(cos(angle),-sin(angle),sin(angle),cos(angle))*(carried-handle);
            float front=smoothstep(215.,232.,q.x)*smoothstep(167.,214.,q.y);
            float rear=(1.-smoothstep(172.,187.,q.x))*smoothstep(154.,194.,q.y)*(1.-smoothstep(242.,261.,q.y));
            vec2 back=vec2(181.,172.);
            float a2=-.127*swing;
            vec2 other=back+mat2(cos(a2),-sin(a2),sin(a2),cos(a2))*(q-back);
            float split=smoothstep(215.,233.,q.y);
            vec2 source=mix(leg,carried,front*(1.-split));
            source=mix(source,other,rear);
            float head=.081*smoothstep(2.06,3.26,t)*(1.-smoothstep(125.,150.,q.y));
            vec2 neck=vec2(214.,144.);
            source=mix(source,neck+mat2(cos(head),-sin(head),sin(head),cos(head))*(q-neck),1.-smoothstep(131.,151.,q.y));
            // Uncover only the flexible, painted silhouette. The child, the
            // ridge line and the well remain in their original positions.
            vec4 picture=texture2D(tex0,source/dim48);
            float hue=max(0.,picture.r-picture.b-.082);
            float mask=1.-smoothstep(.874,.944,picture.r-.68*hue);
            float bounds=smoothstep(139.,149.,source.x)*(1.-smoothstep(257.,264.,source.x))*smoothstep(91.,100.,source.y)*(1.-smoothstep(369.,373.,source.y));
            float cut=231.-7.*smoothstep(243.,279.,source.y);
            mask*=bounds*edge*(1.-split*smoothstep(cut-1.,cut+1.,source.x)*(1.-smoothstep(311.,334.,source.y)));
            mask*=1.-smoothstep(231.,237.,source.x)*smoothstep(315.,334.,source.y);
            vec4 shoe=texture2D(tex0,r/dim48);
            float sm=smoothstep(284.,293.,q.y)*smoothstep(border-.6,border+.6,r.x)*(1.-smoothstep(221.,224.,r.x)+smoothstep(326.,339.,r.y)*smoothstep(221.,224.,r.x))*(1.-smoothstep(225.,227.,r.x))*(1.-smoothstep(353.,356.,r.y));
            sm*=1.-smoothstep(.88,.937,shoe.r);
            vec4 flask=texture2D(tex0,carried/dim48);
            float gap=231.-7.*smoothstep(243.,279.,carried.y);
            float ink=flask.r-.68*max(0.,flask.r-flask.b-.082);
            float fm=split*smoothstep(gap-1.,gap+1.,carried.x)*(1.-smoothstep(257.,260.,carried.x))*(1.-smoothstep(314.,316.,carried.y))*(1.-smoothstep(.873,.924,ink));
            // Keep the pale sand strokes out of the moving silhouettes.
            mask*=1.-smoothstep(196.,200.,source.x)*smoothstep(357.,363.,source.y);
            mask*=1.-smoothstep(285.,288.,source.y)*(1.-smoothstep(298.,302.,source.y))*(1.-smoothstep(181.,185.,source.x));
            fm*=1.-(1.-smoothstep(232.,235.,carried.x))*smoothstep(295.,299.,carried.y)*smoothstep(.78,.888,ink);
            float change=smoothstep(.00,.10,t);
            vec2 copy=vec2(93.+.43*(p.x-202.),p.y);
            copy.y+=smoothstep(221.,256.,p.y)*(1.-smoothstep(269.,299.,p.y))*9.;
            copy.y-=smoothstep(261.,287.,p.y)*(1.-smoothstep(302.,346.,p.y))*clamp(2.+.078*(p.x-153.),0.,12.);
            vec4 clean=texture2D(tex0,copy/dim48);
            float old=smoothstep(134.,150.,p.x)*(1.-smoothstep(257.,289.,p.x))*smoothstep(86.,100.,p.y)*(1.-smoothstep(371.,380.,p.y));
            old=max(old,smoothstep(119.,170.,p.x)*(1.-smoothstep(288.,334.,p.x))*smoothstep(327.,346.,p.y)*(1.-smoothstep(371.,380.,p.y)));
            vec4 base=mix(gl_FragColor,clean,old*change);
            vec2 shadow=p-vec2(224.,356.)-move;
            float dim=(1.-smoothstep(0.,1.,length(vec2(shadow.x/70.,(shadow.y+.081*shadow.x)/8.))))*.149;
            base.rgb*=1.-dim*change;
            gl_FragColor=mix(mix(mix(base,shoe,sm),picture,mask),flask,fm);
        }
    """)

init 38 python:
    def year52():
        def stage(n,parts,at,seconds,fade=0.):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(waits35.get(n,0.),seconds)
            if pg not in final34:final34[pg]=renpy.displayable(plate_files[plate_ids[pg]])
            view=Page35(n,parts,at,final34[pg],fade)
            scenes34[pg]=view
            renpy.image("plate "+plate_ids[pg],view)
        def still(n):return plate_files[plate_ids[book_ids[n-1]]]
        stage(248,[rig48(still(248),248,"year52",4.02)],[0.],4.44)
        stage(249,[rig48(art34[41],249,"morning52",2.34),rig48(still(249),249,"prints52",4.23)],[0.,1.64],4.88,.69)
        wide=rig48(still(250),250,"quiet52",3.82)
        # The existing transparent portrait enters like a marginal illustration.
        portrait=Composite((1280,720),(495,-36),Transform("a29/A25_T03_04_v01.png",zoom=.865))
        inset=Composite((1280,720),(0,0),wide,(0,0),rig48(portrait,250,"rouge52",4.27))
        stage(250,[wide,inset],[0.,.89],4.68,.59)
        stage(251,[rig48(still(251),251,"evening52",4.42)],[0.],4.95)
        pilot=Transform(still(252),mesh=True,shader="pp48.steps52",function=WaterSteps52(252,4.15),u_time48=-1.)
        stage(252,[pilot],[0.],4.93)
    year52()
