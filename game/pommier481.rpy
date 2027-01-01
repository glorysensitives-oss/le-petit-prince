# Sous le pommier. All distances refer to the supplied pictures. Positive y is down.
init 4 python:
    register48("hesitate","""
        vec2 p=pt48;
        if(p.x>212. && p.x<317. && p.y>143. && p.y<234.){
            float k=smoothstep(.16,.67,t48);
            vec2 j=vec2(238.,208.);
            float a=.31*k*smoothstep(228.,262.,p.x);
            vec2 q=j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j);
            gl_FragColor=texture2D(tex0,q/dim48);
        }
        if(p.x>1030. && p.x<1075. && p.y>278. && p.y<321.){
            vec2 j=vec2(1073.,305.);
            float a=-.37*smoothstep(.12,.53,t48)*smoothstep(286.,296.,p.y)*(1.-smoothstep(1057.,1071.,p.x));
            gl_FragColor=texture2D(tex0,(j+mat2(cos(a),sin(a),-sin(a),cos(a))*(p-j))/dim48);
        }
    """)
    register48("foot","""
        vec2 p=pt48;
        // Freeze the step just short of contact. The planted leg never moves.
        if(p.x>153. && p.x<400. && p.y>45. && p.y<318.){
            float k=smoothstep(.81,1.16,t48)-.53*smoothstep(1.22,1.81,t48);
            vec2 j=vec2(189.,120.);
            float a=.092*(1.-k)*smoothstep(63.,136.,p.y)*smoothstep(156.,207.,p.x);
            vec2 q=j+mat2(cos(a),sin(a),-sin(a),cos(a))*(p-j);
            float edge=1.-smoothstep(300.,314.,p.y);
            gl_FragColor=mix(gl_FragColor,texture2D(tex0,q/dim48),edge);
        }
        if(p.x>1056. && p.x<1126. && p.y>244. && p.y<297.){
            // Front paw slides behind the sloping root, softly re-exposing the bank.
            float u=smoothstep(.89,1.31,t48);
            vec2 q=p-vec2(42.,-12.)*u;
            float bank=1117.-1.22*(p.y-254.);
            float visible=1.-smoothstep(bank-3.,bank+4.,p.x);
            float toe=smoothstep(1056.,1063.,p.x)*smoothstep(289.,295.,p.y+.59*(p.x-1062.)+26.);
            float edge=1.-smoothstep(288.,295.,p.y);
            vec4 behind=texture2D(tex0,(p-vec2(49.,0.))/dim48);
            vec4 paw=texture2D(tex0,q/dim48);
            float ink=smoothstep(.21,.38,paw.r-paw.b);
            gl_FragColor=mix(gl_FragColor,mix(behind,paw,ink),visible*toe*edge*smoothstep(.0,.10,u));
        }
    """)
    register48("bow","""
        vec2 p=pt48;
        if(p.x<302. && p.y<300.){
            float k=smoothstep(.32,1.18,t48);
            vec2 j=vec2(165.,241.);
            float a=.21*k*(1.-smoothstep(179.,257.,p.y));
            vec2 q=j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j);
            q.y-=9.*k*(1.-smoothstep(205.,285.,p.y));
            gl_FragColor=texture2D(tex0,q/dim48);
        }
    """)
    register48("kneel","""
        vec2 p=pt48;
        if(p.x<389. && p.y<326.){
            float k=1.-smoothstep(1.13,1.73,t48)+.11*smoothstep(1.76,2.24,t48);
            vec2 j=vec2(197.,302.);
            float a=-.164*k*(1.-smoothstep(214.,298.,p.y));
            vec2 q=j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j);
            q.y+=9.*k*(1.-smoothstep(211.,314.,p.y));
            gl_FragColor=texture2D(tex0,q/dim48);
        }
        if(p.x>950. && p.x<1114. && p.y>142. && p.y<317.){
            vec2 j=vec2(1041.,304.);
            float a=-.092*(1.-smoothstep(1.61,2.37,t48))*(1.-smoothstep(279.,306.,p.y));
            a*=smoothstep(948.,981.,p.x)*(1.-smoothstep(1102.,1114.,p.x));
            a*=1.-smoothstep(1043.,1076.,p.x)*smoothstep(213.,250.,p.y);
            gl_FragColor=texture2D(tex0,(j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j))/dim48);
        }
    """)
    register48("unique","""
        vec2 p=pt48;
        if(p.x>898. && p.x<1062. && p.y>154. && p.y<332.){
            vec2 j=vec2(989.,304.);
            float a=-.157*(smoothstep(.23,.92,t48)-smoothstep(1.24,2.15,t48));
            a+=.056*(smoothstep(2.44,2.78,t48)-smoothstep(2.78,3.23,t48));
            a*=(1.-smoothstep(275.,320.,p.y))*(1.-smoothstep(1049.,1061.,p.x))*(1.-smoothstep(1019.,1040.,p.x)*smoothstep(212.,241.,p.y));
            gl_FragColor=texture2D(tex0,(j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j))/dim48);
        }
        if(p.x>1042. && p.x<1149. && p.y>174. && p.y<350.){
            vec2 j=vec2(1032.,353.);
            float lag=.0023*(349.-p.y);
            float a=.153*(smoothstep(.58+lag,1.47+lag,t48)-smoothstep(1.67+lag,2.74+lag,t48));
            a*=smoothstep(1040.,1060.,p.x)*(1.-smoothstep(1139.,1148.,p.x))*(1.-smoothstep(288.,331.,p.y));
            vec2 q=j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j);
            // Keep the ear on its own layer throughout the tail arc.
            float seam=1065.-.24*max(0.,p.y-204.);
            if(p.x>seam) gl_FragColor=texture2D(tex0,vec2(max(seam,q.x),q.y)/dim48);
        }
        if(p.x<338. && p.y<284.){
            vec2 j=vec2(206.,224.);
            float a=-.122*(smoothstep(1.23,1.94,t48)-smoothstep(2.22,3.32,t48))*(1.-smoothstep(197.,234.,p.y));
            a*=smoothstep(167.,204.,p.x);
            gl_FragColor=texture2D(tex0,(j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j))/dim48);
        }
    """)
    register48("flower","""
        vec2 p=pt48;
        if(p.x<349. && p.y<322.){
            vec2 j=vec2(193.,211.);
            float a=-.36*(1.-smoothstep(.25,1.29,t48))*(1.-smoothstep(200.,229.,p.y))*smoothstep(144.,189.,p.x);
            vec2 q=j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j);
            float hand=smoothstep(185.,213.,p.x)*smoothstep(223.,236.,p.y)*(1.-smoothstep(252.,297.,p.y));
            float u=1.-smoothstep(.76,1.64,t48);
            q-=vec2(5.,11.)*u*hand;
            gl_FragColor=texture2D(tex0,q/dim48);
        }
        if(p.x>954. && p.x<1080. && p.y>141. && p.y<270.){
            vec2 j=vec2(980.,260.);
            float a=.095*(smoothstep(1.4,1.93,t48)-smoothstep(2.06,2.68,t48))*(1.-smoothstep(231.,263.,p.y));
            gl_FragColor=texture2D(tex0,(j+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-j))/dim48);
        }
    """)

    # Original T07_02 silhouette in its own padded, transparent coordinates.
    # Two short strides. Each foot has a planted phase and an airborne phase.
    def gait481():
        body="""
            vec2 size481=vec2(1440.,1080.);
            float travel=1.-smoothstep(1.75,3.85,t48);
            float cycle=(1.-travel)*2.;
            float envelope=smoothstep(0.,.16,cycle)*(1.-smoothstep(1.84,2.,cycle));
            float bob=6.*sin(cycle*12.56637)*envelope;
            vec2 p=v_tex_coord*size481-vec2(184.*travel,bob);
            vec2 q=p;
            if(p.x>688. && p.y>548.){
                vec2 joint=vec2(695.,727.);
                float a=(-.49+.058*sin(6.28318*cycle-.84)*envelope)*smoothstep(689.,744.,p.x)*smoothstep(694.,709.,p.x+max(0.,772.-p.y)*.18);
                q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            }
            if(p.x<540.){
                vec2 joint=vec2(305.,749.);
                float a=(.059*sin(cycle*12.56637-.78)*envelope-.108*(smoothstep(3.78,4.12,t48)-smoothstep(4.18,4.56,t48)));
                a*=1.-smoothstep(229.,321.,p.x)*smoothstep(670.,754.,p.y);
                q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            }
            gl_FragColor=texture2D(tex0,q/size481);
            if(p.y>=878. || (p.x>704. && q.x<705. && p.y>778.)) gl_FragColor=vec4(0.);
            if(p.x>265. && p.x<743. && p.y>776. && p.y<879.){
                float bottom=803.+3.*sin((p.x-375.)*.028);
                float torso=1.-smoothstep(bottom-2.,bottom+1.,p.y);
                gl_FragColor*=torso;
        """
        # x / knee height / sole / sample limits / phase offset in cycles
        for x,knee,y,lo,hi,phase in [(333,786,840,299,346,.5),(627,792,840,591,648,.14),(365,789,845,346,385,0.),(686,790,841,651,705,.64)]:
            body+="""
                {
                    float phase=fract(cycle+%f);
                    float air=smoothstep(.51,.99,phase);
                    float dx=(phase-.25-air)*92.*envelope;
                    float lift=23.*sin(3.14159*clamp((phase-.51)/.48,0.,1.))*envelope;
                    vec2 l=p-vec2(%f,%f);
                    float w=clamp((l.y+4.)/(%f-lift-bob),0.,1.);
                    vec2 foot=p-vec2(dx*w,-(lift+bob)*w);
                    float split481=clamp((foot.y-820.)/20.,0.,1.)*5.;
                    vec4 ink=texture2D(tex0,foot/size481);
                    float inside=step(%f-split481,foot.x)*(1.-step(%f-split481,foot.x));
                    ink*=inside*smoothstep(790.,801.,foot.y);
                    gl_FragColor=ink+gl_FragColor*(1.-ink.a);
                }
            """%(phase,x,knee,y-knee,lo,hi)
        return body+"""
            }
        """
    register48("steps",gait481())
    register48("resting","""
        vec2 size481=vec2(1440.,1080.);
        vec2 p=v_tex_coord*size481;
        if(p.x>688. && p.y>548.){
            vec2 joint=vec2(695.,727.);
            float a=(-.49+.11*smoothstep(.14,1.46,t48))*smoothstep(689.,744.,p.x)*smoothstep(694.,709.,p.x+max(0.,772.-p.y)*.18);
            vec2 q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            gl_FragColor=texture2D(tex0,q/size481);
            if(p.x>704. && p.y>778. && q.x<705.) gl_FragColor=vec4(0.);
        }
        if(p.x<540.){
            vec2 joint=vec2(305.,749.);
            float a=-.19*smoothstep(.12,1.54,t48)*(1.-smoothstep(229.,321.,p.x)*smoothstep(670.,754.,p.y));
            vec2 q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            gl_FragColor=texture2D(tex0,q/size481);
        }
    """)

init 34 python:
    def stage481():
        for n,times,names,end in [
            (183,[0.,.8],["hesitate","foot"],1.91),
            (184,[0.,1.16],["bow","kneel"],2.39),
            (185,[0.],["unique"],3.36),
            (186,[0.],["flower"],2.71),
            (187,[0.,1.58,2.49],[None,"steps","steps"],4.59),
            (188,[0.,1.71],["resting","prone"],1.68)]:
            pulls37.pop(n,None)
            pg=book_ids[n-1]
            parts=[]
            seq=stage34[n] if n!=188 else (stage34[n][0],stage34[n][-1])
            for (_,frame),name in zip(seq,names):
                if name=="prone":
                    bg,actors=frame
                    part=layers34((bg,(actors[0],("season017/A25_T07_04_v01.png",816,179,.211))))
                elif not name:
                    part=layers34(frame)
                elif n in (187,188):
                    bg,actors=frame
                    actor,(fox,x,y,z)=actors
                    under=layers34((bg,(actor,)))
                    pad=Composite((1440,1080),(0,0),fox)
                    walk=Transform(rig48(pad,n,name,end),zoom=z)
                    part=Composite((1280,720),(0,0),under,(x,y),walk)
                else:
                    part=rig48(layers34(frame),n,name,end)
                parts.append(part)
            scene=Page35(n,parts,times,final34[pg],0.)
            scenes34[pg]=scene
            renpy.image("plate "+plate_ids[pg],scene)
            waits35[n]=max(waits35[n],end+.19)
        picks48.insert(3,(183,final34[book_ids[184]],"放轻脚步","À pas légers"))
    stage481()
