# A56 / Il m'a pris la main. Coordinates refer to the user's 1280 x 720 plates.
init 12 python:
    class Stride56(Motion48):
        def __call__(self,tr,st,at):
            t=time36(self.n)
            if t is None:return super(Stride56,self).__call__(tr,st,at)
            # Retain the spacing of the two recorded steps at both reading speeds.
            tr.u_time48=min(self.end,max(0.,2.50+(t-2.50)*scale35()))
            return .018 if tr.u_time48<self.end else None

    register48("road56","""
        vec2 p=pt48;
        float t=t48;
        if(p.x>437. && p.x<838. && p.y>34. && p.y<365. && t>1.36){
            bool small56=p.x>658.;
            float scale56=small56?.612:1.;
            float step1=small56?smoothstep(1.48,2.26,t):smoothstep(1.73,2.5125,t);
            float step2=small56?smoothstep(2.37,3.17,t):smoothstep(2.635,3.6125,t);
            float lift1=sin(3.14159*step1);
            float lift2=sin(3.14159*step2);
            float pace=step1+step2;
            float stride=small56?41.:81.;
            float fore=small56?smoothstep(1.46,3.35,t):smoothstep(1.71,3.86,t);
            float shift=stride*(.36*pace+.28*fore);
            float climb=small56?-3.5:5.5;
            vec2 body=vec2(shift,climb*fore-scale56*3.6*(lift1+lift2));
            vec2 u=p-body;
            float hip=small56?250.:224.;
            float cuff=small56?299.:308.;
            float center=small56?723.:532.;
            // Reconstruct the narrow area of uncovered sky and dune from
            // adjacent clean paper. The moon, marks in the sand and well stay put.
            float old=smoothstep(small56?662.:459.,small56?673.:482.,p.x)*(1.-smoothstep(small56?752.:577.,small56?771.:608.,p.x));
            old*=smoothstep(small56?116.:44.,small56?146.:68.,p.y)*(1.-smoothstep(small56?320.:340.,small56?329.:349.,p.y));
            vec2 sky=vec2((small56?765.:585.)+abs(p.x-center),p.y);
            if(p.y>242.) sky.x=mix(sky.x,(small56?789.:621.)+.37*(p.x-center),smoothstep(242.,276.,p.y));
            float slope=small56?-.123:.149;
            float rim=smoothstep(256.,286.,p.y)*(1.-smoothstep(312.,327.,p.y));
            sky.y+=slope*(sky.x-p.x)*rim;
            vec4 clean=texture2D(tex0,sky/dim48);
            vec4 base=mix(gl_FragColor,clean,old);
            float sx=small56?709.:500.;
            float sy=small56?307.:316.;
            vec2 boot=vec2(sx,sy);
            float cy=small56?316.:335.;
            float shadow=length((p-vec2(sx+4.,cy)-body)/vec2(48.*scale56,6.*scale56));
            base.rgb*=1.-.105*(1.-smoothstep(.12,1.,shadow));
            // Far leg. Its boot remains planted throughout the first swing.
            vec2 farFoot=vec2(stride*step2,climb*step2-scale56*13.6*lift2);
            float back=smoothstep(hip+3.,cuff-3.,u.y);
            vec2 farUV=p-mix(body,farFoot,back);
            farUV.x-=scale56*7.3*lift2*sin(3.14159*back);
            float fx=small56?729.:535.;
            float farX=farUV.x;
            float expand=1.-smoothstep(hip+13.,cuff-10.,farUV.y);
            float farLeft=fx-(small56?6.7:9.8);
            float farTop=small56?732.:540.;
            farUV.x+=expand*max(0.,farTop-farUV.x)*.67;
            vec4 other=texture2D(tex0,farUV/dim48);
            float crossed=smoothstep(.11,.68,step1-step2);
            float thigh=crossed*(1.-smoothstep(small56?281.:277.,small56?297.:296.,farUV.y));
            vec2 trouser=vec2(farX, (small56?292.:296.)+3.5+3.5*sin(farUV.y*.21));
            other=mix(other,texture2D(tex0,trouser/dim48),thigh);
            float farMask=smoothstep(farLeft-1.,farLeft+.5,farX)*(1.-smoothstep(small56?745.:562.,small56?747.:564.,farUV.x));
            farMask*=(1.-smoothstep(.88,.948,other.r-.48*max(0.,other.r-other.b-.12)));
            farMask*=1.-smoothstep(1.,3.,farX-fx-(small56?6.:10.)-13.*smoothstep(cuff-1.,cuff+4.,farUV.y));
            farMask*=smoothstep(hip,hip+8.,farUV.y)*(1.-smoothstep(small56?312.:327.,small56?314.:330.,farUV.y));
            base=mix(base,other,farMask);
            // The lead shoe rolls off its toe. Its angle settles before the
            // trailing leg leaves the ground. Do not shear both feet together.
            float roll=.74*smoothstep(.32,.97,step1)-.58*step2;
            vec2 nearFoot=vec2(stride*step1,scale56*(7.6*step1-6.2*step2-12.8*lift1)+climb*step1*.5);
            float front=smoothstep(hip+1.,cuff-4.,u.y);
            vec2 foot=p-mix(body,nearFoot,front);
            foot.x-=scale56*4.*lift1*sin(3.14159*front);
            float a=roll*smoothstep(cuff-17.,cuff+7.,foot.y);
            vec2 nearUV=boot+mat2(cos(a),sin(a),-sin(a),cos(a))*(foot-boot);
            vec4 cloth=texture2D(tex0,nearUV/dim48);
            float bound=small56?min(736.5,735.-.422*(nearUV.y-267.)):min(550.,547.-.448*(nearUV.y-245.));
            bound=max(small56?720.5:514.,bound);
            float frontMask=1.-smoothstep(bound-.22,bound+1.23,nearUV.x);
            float outside=small56?max(697.,710.-.45*(nearUV.y-269.)):max(483.,514.-.49*(nearUV.y-244.));
            outside+=scale56*10.7*smoothstep(sy+3.*scale56,sy+16.*scale56,nearUV.y);
            frontMask*=smoothstep(outside-1.9,outside+.3,nearUV.x);
            frontMask*=1.-smoothstep(.906,.955,cloth.r-.5*max(0.,cloth.r-cloth.b-.118)-.32*max(0.,.94-cloth.b));
            frontMask*=1.-smoothstep(.75,.862,cloth.g)*smoothstep(sy+4.,sy+11.,nearUV.y);
            frontMask*=1.-smoothstep(22.*scale56,31.*scale56,abs(foot.x-sx))*smoothstep(cuff,cuff+7.,foot.y);
            frontMask*=smoothstep(hip-3.,hip+5.,nearUV.y)*(1.-smoothstep(small56?319.:339.,small56?320.:341.,nearUV.y));
            base=mix(base,cloth,frontMask);
            // Both arms counter the legs. Keep the scarf a little behind the head.
            float arm=lift1-lift2;
            float side=small56?13.:18.;
            vec2 q=u;
            float left=1.-smoothstep(center-side-3.,center-side+3.,q.x);
            float right=smoothstep(center+side-2.,center+side+4.,q.x);
            float wrist=smoothstep(small56?204.:152.,small56?249.:220.,q.y);
            float loose=smoothstep(small56?12.:17.,small56?24.:30.,abs(q.x-center));
            q.x+=scale56*4.1*(left-right)*arm*wrist*loose;
            if(small56){
                q.y+=smoothstep(4.,45.,721.-q.x)*smoothstep(175.,192.,q.y)*(1.-smoothstep(206.,222.,q.y))*5.6*sin(5.3*(t-1.46))*smoothstep(1.46,1.9,t)*(1.-smoothstep(3.15,4.2,t));
            }else{
                q.x-=4.2*smoothstep(1.79,2.39,t)*(1.-smoothstep(98.,150.,q.y));
            }
            float width=small56?39.:44.;
            float upper=smoothstep(center-width-20.,center-width+1.,q.x)*(1.-smoothstep(center+width-2.,center+width+14.,q.x));
            upper*=1.-smoothstep(small56?808.:651.,small56?834.:658.,p.x);
            upper*=smoothstep(small56?121.:50.,small56?145.:68.,q.y)*(1.-smoothstep(hip+9.,hip+17.,q.y));
            gl_FragColor=mix(gl_FragColor,mix(base,texture2D(tex0,q/dim48),upper),smoothstep(1.36,1.52,t));
        }
    """)

    # The closer view is a different drawing. Split at the existing thumb
    # outline, bring both forearms in about their elbows, then share one grip.
    register48("join56","""
        vec2 p=pt48;
        float t=t48;
        float child=smoothstep(.29,1.24,t);
        float man=smoothstep(.16,1.26,t);
        float hold=smoothstep(1.21,1.73,t)-.72*smoothstep(1.73,2.57,t);
        float lean=smoothstep(.08,1.41,t)-.38*smoothstep(1.56,2.72,t);
        vec2 q=p;
        float wind=sin(5.2*t)*smoothstep(.04,.54,t)*(1.-smoothstep(2.4,3.74,t));
        float scarf=smoothstep(631.,650.,p.x)*(1.-smoothstep(653.,689.,p.x))*smoothstep(181.,198.,p.y)*(1.-smoothstep(208.,218.,p.y));
        q.y=p.y+scarf*wind*4.7;
        vec2 neck=vec2(578.,120.);
        float tilt=.098*lean*smoothstep(524.,558.,p.x)*(1.-smoothstep(116.,155.,p.y));
        q=neck+mat2(cos(tilt),-sin(tilt),sin(tilt),cos(tilt))*(q-neck);
        q.x-=lean*4.4*smoothstep(506.,556.,p.x)*(1.-smoothstep(602.,634.,p.x))*(1.-smoothstep(131.,205.,p.y));
        float distant=smoothstep(690.,723.,p.x)*smoothstep(202.,247.,p.y)*(1.-smoothstep(273.,281.,p.y));
        q.x+=distant*3.7*sin(4.6*t)*smoothstep(.06,.39,t)*(1.-smoothstep(1.7,2.82,t));
        vec4 base=texture2D(tex0,q/dim48);
        if(p.x>576. && p.x<685. && p.y>178. && p.y<279.){
            float area=smoothstep(577.,588.,p.x)*(1.-smoothstep(669.,679.,p.x));
            area*=smoothstep(186.,202.,p.y)*(1.-smoothstep(258.,276.,p.y));
            area*=1.-scarf;
            area*=1.-smoothstep(636.,652.,p.x)*(1.-smoothstep(207.,214.,p.y));
            vec2 joint=vec2(633.,234.);
            vec2 raised=p+hold*vec2(-2.7,6.8)*(1.-smoothstep(9.,57.,length(p-joint)));
            vec2 elbow=vec2(600.,192.);
            float angle=.395*(1.-man)*smoothstep(186.,219.,p.y);
            vec2 left=elbow+mat2(cos(angle),-sin(angle),sin(angle),cos(angle))*(raised-elbow);
            vec2 shoulder=vec2(679.,212.);
            float beta=-.469*(1.-child)*(1.-smoothstep(646.,678.,p.x));
            vec2 right=shoulder+mat2(cos(beta),-sin(beta),sin(beta),cos(beta))*(raised-shoulder);
            float edgeL=638.-5.8*smoothstep(223.,230.,left.y)+.75*clamp(left.y-229.,0.,9.);
            float edgeR=631.6+.79*clamp(right.y-229.,0.,9.)+8.*(1.-smoothstep(226.,229.,right.y));
            vec4 paper=texture2D(tex0,vec2(623.+(p.x-631.)*.24,260.+(p.y-226.)*.22)/dim48);
            vec4 handL=texture2D(tex0,left/dim48);
            vec4 handR=texture2D(tex0,right/dim48);
            float a=1.-smoothstep(edgeL-1.,edgeL+.4,left.x);
            a*=smoothstep(584.,593.,left.x)*(1.-smoothstep(244.,247.,left.y));
            float b=smoothstep(edgeR-.9,edgeR+.48,right.x)*smoothstep(205.,217.,right.y);
            b*=1.-(1.-smoothstep(642.,647.,right.x))*smoothstep(236.,239.,right.y);
            handR.rgb*=1.-.21*(1.-smoothstep(0.,1.3,right.x-edgeR))*smoothstep(.12,.19,handR.r-handR.b);
            handL.rgb*=1.-.2*(1.-smoothstep(0.,1.4,edgeL-left.x))*smoothstep(.12,.19,handL.r-handL.b);
            b*=1.-smoothstep(674.,682.,right.x);
            vec4 separate=mix(mix(paper,handL,a),handR,b);
            vec4 whole=texture2D(tex0,raised/dim48);
            vec4 together=mix(separate,whole,smoothstep(1.13,1.26,t));
            base=mix(base,together,area);
        }
        gl_FragColor=base;
    """)

    register48("bark56","""
        vec2 p=pt48;
        float t=t48;
        float curl=smoothstep(.13,.92,t)-.48*smoothstep(1.53,3.12,t);
        float relax=smoothstep(1.2,3.72,t);
        vec2 hand=p-vec2(600.,315.);
        float grasp=1.-smoothstep(51.,205.,length(hand));
        vec2 q=p+grasp*(vec2(-5.8,12.4)*curl-vec2(0.,9.)*relax);
        q+=(1.-smoothstep(13.,74.,length(hand)))*hand*.085*curl;
        float tail=1.-smoothstep(771.,990.,p.x);
        float gust=sin(4.3*t-tail*.89)*smoothstep(.04,.57,t)*(1.-smoothstep(3.,4.69,t));
        q.y+=tail*gust*13.9*smoothstep(746.,777.,p.x)*smoothstep(95.,136.,p.y)*(1.-smoothstep(181.,211.,p.y));
        vec4 base=texture2D(tex0,q/dim48);
        // Separate the warm bark from the cool sky inside the diagonal band.
        float line56=112.-.42*(p.x-676.);
        float region=smoothstep(558.,564.,p.x)*(1.-smoothstep(799.,805.,p.x))*(1.-smoothstep(32.,49.,abs(p.y-line56)));
        if(region>0.){
            vec2 clean=vec2(543.+.40*(p.x-558.),max(9.,p.y-37.));
            vec4 sky=texture2D(tex0,clean/dim48);
            float ink=smoothstep(.004,.052,base.r-base.b);
            base=mix(base,sky,region*max(ink,1.-smoothstep(25.,43.,abs(p.y-line56))));
        }
        float u=smoothstep(.29,4.33,t);
        float v=smoothstep(.52,4.41,t);
        float drift=sin(10.1*u)*sin(3.14159*u);
        vec2 center=vec2(677.-293.*u+36.*drift,110.+259.*v-14.*sin(4.7*u));
        float a=.43*u+.61*sin(9.6*u)*sin(3.14159*u);
        vec2 local=p-center;
        vec2 turned=mat2(cos(a),-sin(a),sin(a),cos(a))*local;
        float pitch=1.-.46*sin(6.28318*u)*sin(6.28318*u);
        vec2 piece=vec2(677.,110.)+turned/vec2(1.-.23*u,pitch);
        float middle=112.-.42*(piece.x-676.);
        float gate=smoothstep(558.,564.,piece.x)*(1.-smoothstep(799.,805.,piece.x))*(1.-smoothstep(32.,49.,abs(piece.y-middle)));
        if(gate>0.){
            vec4 art=texture2D(tex0,piece/dim48);
            float mark=smoothstep(.042,.106,art.r-art.b);
            float arm=1.-smoothstep(.092,.154,base.r-base.b);
            float depth=mix(1.,arm,smoothstep(.03,.23,u));
            float ground=1.-smoothstep(397.,431.,p.y)*smoothstep(.85,1.,u);
            base=mix(base,art,mark*gate*depth*ground);
        }
        gl_FragColor=base;
    """)

    register48("afraid56","""
        vec2 p=pt48;
        float t=t48;
        float down=smoothstep(.21,1.31,t);
        float sink=1.-down+.11*(smoothstep(1.34,1.65,t)-smoothstep(1.65,2.24,t));
        float breath=smoothstep(1.61,1.99,t)-smoothstep(2.04,2.58,t);
        float tremble=sin(18.*t)*smoothstep(1.63,2.,t)*(1.-smoothstep(2.28,2.99,t));
        float chin=1.-smoothstep(.53,2.04,t);
        vec2 q=p;
        // Weight goes onto the palm. Anchor the painted sole, fingertips and sand.
        float body=smoothstep(404.,484.,p.x)*(1.-smoothstep(681.,761.,p.x))*(1.-smoothstep(253.,359.,p.y));
        q.y+=body*(12.2*sink+3.4*breath+.76*tremble);
        q.x+=body*(6.7*sink-1.7*breath);
        vec2 anchor=vec2(590.,168.);
        float a=(-.204*chin+.047*breath+.008*tremble)*smoothstep(530.,580.,q.x)*(1.-smoothstep(163.,203.,q.y));
        q=anchor+mat2(cos(a),-sin(a),sin(a),cos(a))*(q-anchor);
        float lag=clamp((558.-p.x)/111.,0.,1.);
        q.y+=lag*smoothstep(119.,152.,p.y)*(1.-smoothstep(205.,245.,p.y))*(7.5*sink+6.6*sin(5.1*t-.79*lag)*smoothstep(.2,.72,t)*(1.-smoothstep(1.29,2.92,t)));
        float wrist=(1.-smoothstep(23.,60.,length((p-vec2(648.,242.))*vec2(1.2,.77))));
        q.x+=wrist*(3.5*breath+.89*tremble);
        float fingers=smoothstep(612.,659.,p.x)*(1.-smoothstep(686.,705.,p.x))*smoothstep(350.,378.,p.y)*(1.-smoothstep(389.,400.,p.y));
        q.x+=fingers*4.1*(smoothstep(1.19,1.85,t)-.73*smoothstep(3.43,4.43,t));
        vec4 paint=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
        // Locate the tear in the face's own coordinates, including during the nod.
        float run=smoothstep(1.87,3.74,t);
        vec2 drop=vec2(646.-12.4*run,166.5+20.8*run);
        vec2 g=q-drop;
        float alpha=smoothstep(1.59,2.19,t)*(1.-smoothstep(3.31,4.08,t));
        float trail=(1.-smoothstep(.36,1.49,abs((q.x-646.)+.596*(q.y-166.5))))*smoothstep(166.,169.,q.y)*(1.-smoothstep(drop.y-1.,drop.y+1.,q.y));
        paint.rgb=mix(paint.rgb,vec3(.97,.99,.98),.53*trail*alpha);
        paint.rgb=mix(paint.rgb,vec3(.57,.70,.74),alpha*.85*(1.-smoothstep(.52,1.,length(g/vec2(2.61,3.29)))));
        paint.rgb=mix(paint.rgb,vec3(1.,1.,.95),alpha*(1.-smoothstep(.73,1.64,length(g+vec2(.51,.89)))));
        gl_FragColor=paint;
    """)

init 42 python:
    def install56():
        def stage(n,parts,wait,fade=0.):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(wait,waits35.get(n,0.))
            scene=Page35(n,[obj for sec,obj in parts],[sec for sec,obj in parts],final34[pg],fade)
            scenes34[pg]=scene
            renpy.image("plate "+plate_ids[pg],scene)
        well,wide=scenes34[book_ids[265]].parts
        road=Transform(wide,mesh=True,shader="pp48.road56",function=Stride56(266,4.27),u_time48=-1.)
        stage(266,[(0.,well),(1.22,road)],5.36,.61)
        stage(267,[(0.,rig48(final34[book_ids[266]],267,"join56",3.79))],4.13)
        stage(268,[(0.,rig48(final34[book_ids[267]],268,"bark56",4.81))],5.12)
        stage(269,[(0.,rig48(final34[book_ids[268]],269,"afraid56",4.54))],5.17)
        # Only the adult's steps. The sound is local to this page.
        fx10[book_ids[265]]="A25_F08_03_v01"
        beat35[266]=2.5
        pan35[266]=-.16
        page_fades18[(book_ids[266],plate_ids[book_ids[265]],plate_ids[book_ids[266]])]=.29
    install56()
