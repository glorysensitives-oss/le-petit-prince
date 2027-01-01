# A58. Four memories. All times refer to the normalized reading clock.
init 13 python:
    register48("cup58","""
        vec2 p=pt48;
        float t=t48;
        // Fingertips meet porcelain. The saucer line stays on the table.
        float draw=smoothstep(.48,1.48,t)-.09*smoothstep(1.48,1.91,t);
        float reach=smoothstep(573.,853.,p.x)*(1.-smoothstep(972.,1065.,p.x));
        reach*=smoothstep(303.,353.,p.y)*(1.-smoothstep(429.,442.,p.y));
        vec2 q=p;
        q.x+=reach*22.5*draw;
        q.y+=3.2*reach*sin(3.141593*draw)*(1.-smoothstep(385.,419.,p.y));
        float release=smoothstep(1.52,2.33,t);
        float knuckle=1.-smoothstep(23.,78.,length(p-vec2(800.,380.)));
        q.x+=knuckle*6.*release;
        q.y+=knuckle*4.6*release;
        float rest=1.-smoothstep(20.,92.,length(p-vec2(461.,391.)));
        q.x+=rest*5.7*draw;
        float breathe=smoothstep(.35,1.17,t)-smoothstep(1.17,2.45,t);
        float shoulder=smoothstep(142.,258.,q.x)*(1.-smoothstep(511.,642.,q.x));
        q.y+=3.8*shoulder*breathe*smoothstep(119.,196.,q.y)*(1.-smoothstep(280.,358.,q.y));
        vec2 neck=vec2(409.,189.);
        float a=.092*smoothstep(.77,2.48,t)*smoothstep(322.,383.,p.x)*(1.-smoothstep(504.,585.,p.x))*(1.-smoothstep(165.,260.,p.y));
        vec2 h=neck+mat2(cos(a),-sin(a),sin(a),cos(a))*(q-neck);
        q=mix(q,h,smoothstep(0.,54.,p.y));
        gl_FragColor=texture2D(tex0,q/dim48);
    """)

    register48("fatigue58","""
        vec2 p=pt48;
        float t=t48;
        float listener=smoothstep(2.81,4.10,t)-.34*smoothstep(4.12,5.75,t);
        vec2 q=p;
        float other=smoothstep(706.,861.,p.x)*(1.-smoothstep(247.,447.,p.y));
        q+=other*vec2(20.,-8.)*listener;
        float nod=smoothstep(3.44,4.94,t)-.24*smoothstep(5.06,5.88,t);
        float drop=smoothstep(3.27,4.58,t);
        float breath=smoothstep(3.22,3.88,t)-smoothstep(4.,5.38,t);
        float left=smoothstep(209.,337.,p.x)*(1.-smoothstep(658.,728.,p.x));
        q.y+=left*(4.6*breath-4.1*drop)*smoothstep(34.,155.,p.y)*(1.-smoothstep(324.,447.,p.y));
        vec2 neck=vec2(523.,232.);
        float turn=left*(1.-smoothstep(204.,331.,p.y))*smoothstep(0.,83.,p.y)*.105*nod;
        q=neck+mat2(cos(turn),-sin(turn),sin(turn),cos(turn))*(q-neck);
        float close58=smoothstep(3.74,4.05,t)-smoothstep(4.47,4.92,t);
        float eyeY=180.1+.311*(q.x-594.);
        vec4 ink=texture2D(tex0,q/dim48);
        if(q.x>578. && q.x<659. && abs(q.y-eyeY)<16.){
            float off=q.y-eyeY;
            float dx=min(abs(q.x-596.),abs(q.x-646.)*1.26);
            float lid=close58*(1.-smoothstep(5.2,10.9,dx));
            float hide=lid*smoothstep(-.5,2.3,off)*(1.-smoothstep(9.,12.,off));
            vec4 skin=texture2D(tex0,(q+vec2(0.,10.2-off*.43))/dim48);
            ink=mix(ink,skin,hide);
        }
        gl_FragColor=ink;
    """)

    register48("grass58","""
        vec2 p=pt48;
        float t=t48;
        float drift=smoothstep(.06,.84,t)-1.29*smoothstep(.84,1.57,t)+.29*smoothstep(1.57,2.23,t);
        vec2 q=p;
        float blade=smoothstep(101.,178.,p.x)*(1.-smoothstep(320.,390.,p.x))*smoothstep(139.,188.,p.y)*(1.-smoothstep(222.,282.,p.y));
        q-=vec2(8.,10.)*blade*drift;
        vec4 paper=texture2D(tex0,q/dim48);
        float grey=(1.-smoothstep(.04,2.21,t))*(1.-smoothstep(30.,451.,p.y));
        paper.rgb*=mix(vec3(1.),vec3(.825,.894,.984),grey);
        gl_FragColor=paper;
    """)
    register48("dawn58","""
        vec2 p=pt48;
        float t=t48;
        float edge=1257.-1490.*smoothstep(1.31,4.89,t);
        float cool=(1.-smoothstep(edge-380.,edge+333.,p.x))*(1.-smoothstep(4.,5.2,t));
        float horizon=1.-smoothstep(257.,451.,p.y);
        gl_FragColor.rgb*=mix(vec3(1.),vec3(.879,.917,.997),cool*horizon);
    """)

    register48("catch58","""
        vec2 p=pt48;
        float touch=1.-smoothstep(.35,1.054,t48);
        float press=smoothstep(.91,1.061,t48)-.56*smoothstep(1.061,1.22,t48);
        // Index fingertip reaches the lower lip of the latch.
        float pad=1.-smoothstep(9.,57.,length(p-vec2(636.,341.)));
        float finger=pad*smoothstep(318.,332.,p.y);
        vec2 q=p+vec2(7.,-10.)*touch*finger;
        q.y+=3.8*press*pad;
        q.y-=6.7*touch*smoothstep(312.,521.,p.x)*(1.-smoothstep(560.,610.,p.x))*smoothstep(228.,310.,p.y)*(1.-smoothstep(376.,421.,p.y));
        float brass=1.-smoothstep(9.,22.,length(p-vec2(665.,319.)));
        q.y+=brass*5.4*press;
        gl_FragColor=texture2D(tex0,q/dim48);
    """)

    register48("sash58","""
        vec2 p=pt48;
        float t=t48;
        float pull=smoothstep(1.39,3.52,t)-.034*smoothstep(3.52,3.95,t);
        // Left-hand casement pivots at the jamb. Preserve the width of the
        // stile and the hand as the glass foreshortens in perspective.
        float theta=.731*pull;
        float shift=482.*(1.-cos(theta));
        float edge=658.-shift;
        float u=clamp((p.x-170.)/(edge-170.),0.,1.);
        float glass=170.+488.*u/(1.+.062*sin(theta)*(1.-u));
        float rim=smoothstep(479.-shift,570.-shift,p.x);
        float grip=smoothstep(345.-shift*.20,526.-shift*.62,p.x);
        float depth=u*sin(theta);
        vec2 q=vec2(mix(max(p.x,glass),p.x+shift,max(rim,grip)),p.y);
        if(p.x<170.)q.x=p.x;
        q.y=204.+(q.y-204.)/(1.+.079*depth);
        float cloth=smoothstep(99.,252.,p.x)*(1.-smoothstep(299.,384.,p.x))*smoothstep(119.,256.,p.y);
        q.y-=cloth*9.*pull;
        float hinge=1.-smoothstep(405.,425.,p.y);
        vec4 paint=texture2D(tex0,q/dim48);
        float outer=edge+13.5*(1.-smoothstep(8.,16.,abs(q.y-319.)));
        float sill=405.+.063*(658.-p.x);
        vec2 sky=vec2(694.+.97*(666.-p.x),p.y-3.);
        sky.y=3.+.951*p.y;
        vec4 beyond=texture2D(tex0,sky/dim48);
        if(beyond.r>.56 && p.y<250.)beyond=texture2D(tex0,(sky+vec2(6.,2.))/dim48);
        beyond=mix(beyond,gl_FragColor,smoothstep(670.,697.,p.x));
        float openSky=smoothstep(outer-1.,outer+.6,p.x);
        vec4 view=mix(paint,beyond,openSky);
        float oldFrame=(1.-smoothstep(669.,699.,p.x))*(1.-smoothstep(sill-4.,sill,p.y));
        vec4 result=mix(gl_FragColor,view,max(hinge*(1.-openSky),oldFrame));
        // Pick out only existing stars as the distant bells answer.
        float d1=length(p-vec2(906.,194.));
        float d2=length(p-vec2(1106.,186.));
        float d3=length(p-vec2(772.,168.));
        float shine=(smoothstep(1.71,2.09,t)-smoothstep(2.19,3.09,t))*(1.-smoothstep(1.,6.,d1));
        shine+=(smoothstep(2.37,2.87,t)-smoothstep(2.96,3.86,t))*(1.-smoothstep(1.,5.,d2));
        shine+=(smoothstep(3.17,3.59,t)-smoothstep(3.74,4.96,t))*(1.-smoothstep(1.,4.,d3));
        result.rgb=mix(result.rgb,vec3(1.,.936,.736),shine*.82);
        gl_FragColor=result;
    """)

    class Nib58(Motion48):
        def __call__(self,tr,st,at):
            t=time36(276)
            if t is None:return super(Nib58,self).__call__(tr,st,at)
            # The same recorded pencil stroke plays at both reading speeds.
            tr.u_time48=min(self.end,max(0.,1.34+(t-1.34)*scale35()))
            return .018 if tr.u_time48<self.end else None

    register48("stroke58","""
        vec2 p=pt48;
        float t=t48;
        if(p.x>207. && p.x<714. && p.y<285.){
            float along=smoothstep(.951,1.767,t);
            float up=1.-smoothstep(.66,.972,t);
            float stop=smoothstep(1.765,1.883,t);
            vec2 tip=vec2(234.+72.*along,184.7-25.3*along+18.1*along*along-9.3*up);
            tip=mix(tip,vec2(309.,173.),stop);
            vec2 offset=tip-vec2(309.,173.);
            // Use a rigid nib and grip; the wrist takes up the change in reach.
            vec2 q=p-offset*(1.-smoothstep(441.,674.,p.x));
            float diagonal=104.+1.091*(p.x-276.);
            float edge=1.-smoothstep(.2,1.28,abs(p.y-diagonal));
            vec4 paper=texture2D(tex0,vec2(754.+.47*p.x,33.+.65*p.y)/dim48);
            paper.rgb-=edge*.068;
            vec4 base=gl_FragColor;
            float old=smoothstep(306.,309.,p.x)*(1.-smoothstep(666.,701.,p.x));
            old*=1.-smoothstep(177.,183.,p.y-.33*max(0.,p.x-325.));
            base=mix(base,paper,old);
            // Reveal only the surviving arc of graphite, never bridge the gap.
            
            float line=(1.-smoothstep(-.3,1.,p.x-tip.x))*(1.-up);
            float eraser=smoothstep(228.,233.,p.x)*(1.-smoothstep(306.,309.,p.x))*smoothstep(165.,174.,p.y)*(1.-smoothstep(186.,191.,p.y));
            base=mix(base,texture2D(tex0,vec2(p.x-12.,p.y-31.)/dim48),eraser*(1.-line));
            vec4 hand=texture2D(tex0,vec2(q.x,max(0.,q.y))/dim48);
            float under=173.5-.474*(q.x-309.);
            float pencil=(1.-smoothstep(under-.13,under+1.53,q.y))*smoothstep(308.,309.3,q.x);
            pencil*=smoothstep(171.-.94*(q.x-309.),173.-.94*(q.x-309.),q.y);
            float fingers=smoothstep(344.,360.,q.x)*(1.-smoothstep(183.,194.,q.y-.344*max(0.,q.x-382.)));
            float grip=max(fingers,pencil);
            grip=max(grip,smoothstep(360.,382.,q.x)*(1.-smoothstep(180.,195.,q.y)));
            grip=max(grip,smoothstep(540.,580.,q.x));
            grip*=1.-smoothstep(.872,.955,hand.g)*(1.-smoothstep(410.,562.,q.x));
            gl_FragColor=mix(base,hand,grip);
        }
    """)

    register48("pause58","""
        vec2 p=pt48;
        float away=smoothstep(2.49,3.29,t48);
        // A slight withdrawal leaves the open line untouched on the page.
        float lift=away*8.;
        vec2 q=p-vec2(.58*lift,-lift);
        float under=217.-.454*(p.x-525.);
        float old=smoothstep(519.,523.,p.x)*(1.-smoothstep(under+3.,under+6.,p.y));
        old*=1.-smoothstep(731.,770.,p.x);
        old*=smoothstep(196.-1.26*(p.x-525.),205.-1.26*(p.x-525.),p.y);
        float diagonal=89.+1.11*(p.x-428.);
        vec4 paper=texture2D(tex0,vec2(807.+.27*p.x,39.+.79*p.y)/dim48);
        paper.rgb-=.094*(1.-smoothstep(.22,1.42,abs(p.y-diagonal)));
        vec4 result=mix(gl_FragColor,paper,old);
        float lip=217.-.454*(q.x-525.);
        float front=smoothstep(522.,524.,q.x)*(1.-smoothstep(lip+.9,lip+2.9,q.y));
        front*=smoothstep(210.-1.32*(q.x-525.),213.-1.32*(q.x-525.),q.y);
        front=max(front,smoothstep(557.,579.,q.x)*(1.-smoothstep(lip-7.,lip+3.,q.y)));
        vec4 nib=texture2D(tex0,q/dim48);
        front*=1.-smoothstep(.913,.969,nib.g);
        gl_FragColor=mix(gl_FragColor,mix(result,nib,front),smoothstep(.0,.18,away));
    """)

init 44 python:
    def install58():
        def stage(n,frames,cuts,fade,wait):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(wait,waits35.get(n,0.))
            obj=Page35(n,frames,cuts,final34[pg],fade)
            scenes34[pg]=obj
            renpy.image("plate "+plate_ids[pg],obj)
        desk,friend=scenes34[book_ids[272]].parts
        stage(273,[rig48(desk,273,"cup58",2.54),rig48(friend,273,"fatigue58",5.92)],[0.,2.64],.74,6.23)
        empty=final34[book_ids[271]]
        dawn=final34[book_ids[273]]
        stage34[274]=[(0.,stage34[272][-1][1]),(1.92,stage34[274][-1][1])]
        stage(274,[rig48(empty,274,"grass58",2.37),rig48(dawn,274,"dawn58",5.28)],[0.,1.92],.96,5.83)
        catch,window=scenes34[book_ids[274]].parts
        stage(275,[rig48(catch,275,"catch58",1.32),rig48(window,275,"sash58",5.09)],[0.,1.15],.18,6.06)
        pen,tip=scenes34[book_ids[275]].parts
        track=Transform(pen,mesh=True,shader="pp48.stroke58",function=Nib58(276,1.94),u_time48=-1.)
        beat35[276]=1.34
        stage34[276]=[(0.,stage34[276][0][1]),(2.06,stage34[276][-1][1])]
        stage(276,[track,rig48(tip,276,"pause58",3.38)],[0.,2.06],.14,5.04)
    install58()
