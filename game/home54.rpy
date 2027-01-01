# A54 / Plus loin. Drawings supplied with the book. All local joints use book pixels.
init 10 python:
    register48("home54","""
        vec2 p=pt48;
        vec2 q=p;
        float t=t48;
        float speak=smoothstep(.24,.47,t)-smoothstep(.54,.77,t)+.83*(smoothstep(.78,.97,t)-smoothstep(1.03,1.25,t));
        float look=smoothstep(.39,1.25,t);
        vec2 pivot=vec2(705.,211.);
        float a=-.097*look*smoothstep(631.,664.,p.x)*(1.-smoothstep(184.,223.,p.y));
        q=pivot+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-pivot);
        vec2 lip=q-vec2(660.,173.);
        float voice=1.-smoothstep(.33,1.,length(lip/vec2(10.,8.)));
        q.y-=voice*speak*.41*lip.y;
        float breath=smoothstep(.27,1.18,t);
        float weight=smoothstep(419.,524.,p.x)*(1.-smoothstep(622.,647.,p.x))*(1.-smoothstep(147.,244.,p.y));
        q+=weight*vec2(4.8,-2.3)*breath;
        float fingers=smoothstep(541.,576.,p.x)*(1.-smoothstep(617.,678.,p.x))*smoothstep(247.,277.,p.y)*(1.-smoothstep(302.,331.,p.y));
        q+=vec2(5.1,5.8)*fingers*smoothstep(.88,1.57,t);
        gl_FragColor=texture2D(tex0,q/dim48);
    """)

    # A single continuous gesture bridges the page turn. No reset at page 260.
    def surprise54(name,clock):
        register48(name,"""
            vec2 p=pt48;
            vec2 q=p;
            """+clock+"""
            float realise=smoothstep(1.75,2.39,t);
            float settle=smoothstep(2.65,3.69,t);
            float lift=realise-.57*settle;
            float turn=smoothstep(4.12,4.96,t);
            float dip=smoothstep(4.03,4.91,t);
            vec2 neck=vec2(464.,172.);
            float head=smoothstep(337.,395.,p.x)*(1.-smoothstep(604.,636.,p.x))*(1.-smoothstep(146.,252.,p.y));
            float a=(-.056*realise+.041*settle+.024*turn)*head;
            q=neck+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-neck);
            q+=head*vec2(5.5*lift-6.*turn,2.9*lift);
            // The eyes find the child's face slightly before the head moves.
            vec2 eye=q-vec2(547.,115.);
            vec2 farEye=q-vec2(601.,123.);
            float focus=smoothstep(1.54,1.84,t)-.65*smoothstep(3.,3.81,t);
            float brow=1.-smoothstep(.45,1.,length((q-vec2(554.,78.))/vec2(41.,18.)));
            float outer=1.-smoothstep(.33,1.,length((q-vec2(618.,88.))/vec2(12.,18.)));
            q.y+=lift*(6.3*brow+3.2*outer);
            q-=vec2(2.,-1.1)*focus*((1.-smoothstep(6.,12.,length(eye)))+.58*(1.-smoothstep(4.,9.,length(farEye))));
            // A softly parted mouth, then speech fails him.
            vec2 mouth=q-vec2(552.,189.);
            float lips=1.-smoothstep(.42,1.,length(mouth/vec2(22.,15.)));
            q.y+=lips*(mouth.y-.11*mouth.x)*(.82-realise*.94+.85*settle);
            // Keep the child's hand anchored at the sleeve as the arm rises.
            float reach=.44*smoothstep(2.69,3.98,t)+.56*turn;
            vec2 joint=vec2(534.,393.);
            float arm=smoothstep(330.,412.,p.x)*(1.-smoothstep(475.,555.,p.x))*smoothstep(167.,225.,p.y)*(1.-smoothstep(346.,405.,p.y));
            arm*=1.-smoothstep(453.,499.,p.x)*(1.-smoothstep(216.,264.,p.y));
            float angle=-.132*reach*arm;
            q=joint+mat2(cos(angle),-sin(angle),sin(angle),cos(angle))*(q-joint);
            q+=arm*vec2(13.,38.)*reach;
            float child=smoothstep(604.,672.,p.x)*(1.-smoothstep(839.,937.,p.x))*(1.-smoothstep(262.,369.,p.y));
            q+=child*vec2(16.*dip+7.*turn,5.*turn-3.9*lift);
            gl_FragColor=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
        """)
    surprise54("news54","float t=min(4.,t48);")
    surprise54("arms54","float t=4.+t48;")

    # Their foreheads and the supporting elbow settle together. The scarf follows.
    register48("embrace54","""
        vec2 p=pt48;
        vec2 q=p;
        float t=t48;
        float close54=smoothstep(.84,1.61,t);
        float rest54=smoothstep(1.65,2.67,t);
        float shared=smoothstep(377.,484.,p.x)*(1.-smoothstep(726.,779.,p.x))*(1.-smoothstep(241.,363.,p.y));
        float boy=smoothstep(539.,647.,p.x);
        q.y+=shared*(-7.4+11.2*close54-5.4*rest54);
        q.x+=shared*(boy-.43)*(-13.8+20.7*close54-2.8*rest54);
        float hold=smoothstep(425.,474.,p.x)*(1.-smoothstep(504.,578.,p.x))*smoothstep(135.,180.,p.y)*(1.-smoothstep(216.,271.,p.y));
        q+=hold*vec2(-6.5,-4.7)*(1.-smoothstep(1.,1.81,t));
        float touch=smoothstep(638.,669.,p.x)*(1.-smoothstep(698.,721.,p.x))*smoothstep(253.,286.,p.y)*(1.-smoothstep(315.,353.,p.y));
        q+=touch*vec2(6.,6.)*smoothstep(1.4,2.22,t);
        float silk=smoothstep(676.,736.,p.x)*(1.-smoothstep(745.,767.,p.x))*smoothstep(237.,289.,p.y);
        q+=silk*vec2(3.,10.)*sin(4.7*(t-.9))*smoothstep(.83,1.27,t)*(1.-smoothstep(1.43,2.59,t));
        gl_FragColor=texture2D(tex0,q/dim48);
    """)

    register48("hands54","""
        vec2 p=pt48;
        vec2 q=p;
        float t=t48;
        float first=smoothstep(2.68,3.43,t);
        float second=smoothstep(2.97,3.91,t);
        float ease=smoothstep(4.06,5.18,t);
        float draw=first*.41+second*.59;
        float body=smoothstep(303.,408.,p.x)*(1.-smoothstep(621.,715.,p.x))*(1.-smoothstep(242.,337.,p.y));
        q.y+=body*(4.7*draw-7.6*ease);
        float left=smoothstep(371.,430.,p.x)*(1.-smoothstep(492.,508.,p.x))*smoothstep(155.,188.,p.y)*(1.-smoothstep(228.,277.,p.y));
        float right=smoothstep(507.,524.,p.x)*(1.-smoothstep(562.,652.,p.x))*smoothstep(183.,213.,p.y)*(1.-smoothstep(245.,288.,p.y));
        float reachL=first-.22*ease;
        float reachR=second-.16*ease;
        q+=vec2(-10.4,-4.1)*reachL*left+vec2(11.,-6.8)*reachR*right;
        float cheek=smoothstep(501.,553.,p.x)*(1.-smoothstep(624.,689.,p.x))*(1.-smoothstep(158.,211.,p.y));
        vec2 neck=vec2(555.,198.);
        float angle=-.073*cheek*draw;
        q=neck+mat2(cos(angle),-sin(angle),sin(angle),cos(angle))*(q-neck);
        q+=vec2(3.6,-3.3)*cheek*draw;
        gl_FragColor=texture2D(tex0,q/dim48);
    """)

    # Reverse angle, looking past the two heads. Keep the painted star in place.
    register48("beyond54","""
        vec2 p=pt48;
        vec2 q=p;
        float t=t48;
        float lift=smoothstep(.29,1.58,t);
        float wind=smoothstep(.51,1.43,t)-smoothstep(1.52,2.37,t);
        float pilot=(1.-smoothstep(91.,212.,p.x))*(1.-smoothstep(166.,226.,p.y));
        q.y+=pilot*(9.*lift+4.*wind);
        q.x+=pilot*4.7*wind;
        float curls=smoothstep(206.,263.,p.y)*(1.-smoothstep(301.,391.,p.y))*(1.-smoothstep(186.,279.,p.x));
        q.y+=curls*(13.*lift+9.*wind*smoothstep(94.,227.,p.x));
        q.x+=curls*4.*lift;
        vec4 color=texture2D(tex0,q/dim48);
        float glint=(1.-smoothstep(4.,15.,length(p-vec2(816.,109.))))*smoothstep(.7,1.69,t);
        color.rgb-=glint*max(vec3(0.),vec3(.98,.88,.68)-color.rgb)*vec3(.30,.32,.43);
        // The single star passes out of this view before it enters the reverse shot.
        float veil=(1.-smoothstep(12.,22.,length(p-vec2(816.,109.))))*smoothstep(1.77,2.06,t);
        if(veil>0.)color=mix(color,texture2D(tex0,(p+vec2(22.,0.))/dim48),veil);
        gl_FragColor=color;
    """)
    register48("look54","""
        vec2 p=pt48;
        float t=t48;
        float lift=smoothstep(2.57,3.73,t);
        float relax=smoothstep(3.76,4.51,t);
        vec2 neck=vec2(570.,153.);
        float a=(-.202+.235*lift-.033*relax)*(1.-smoothstep(139.,161.,p.y));
        vec2 q=neck+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-neck);
        float lag=smoothstep(580.,611.,p.x);
        float tail=lag*smoothstep(142.,155.,p.y)*(1.-smoothstep(167.,179.,p.y));
        q.y+=tail*6.7*sin(4.3*(t-2.58)-.48*lag)*smoothstep(2.5,3.12,t)*(1.-smoothstep(3.31,4.56,t));
        float air=smoothstep(2.43,3.38,t)-smoothstep(3.46,4.59,t);
        q.y+=air*2.56*(1.-smoothstep(180.,264.,p.y));
        float arm=smoothstep(172.,234.,p.y)*(1.-smoothstep(268.,284.,p.y));
        q.x-=air*arm*(4.*smoothstep(591.,605.,p.x)-2.7*(1.-smoothstep(538.,551.,p.x)));
        gl_FragColor=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
    """)

init 40 python:
    def install54():
        def stage(n,parts,wait,fade=0.):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(waits35.get(n,0.),wait)
            view=Page35(n,[img for sec,img in parts],[sec for sec,img in parts],final34[pg],fade)
            scenes34[pg]=view
            renpy.image("plate "+plate_ids[pg],view)
        held,news=scenes34[book_ids[258]].parts
        embrace,hands=scenes34[book_ids[259]].parts
        shoulder=scenes34[book_ids[260]].parts[0]
        stage(259,[(0.,rig48(held,259,"home54",1.67)),(1.43,rig48(news,259,"news54",4.))],4.47,.19)
        # The pilot's reaction is held across the turn. A dissolve would
        # briefly mix the unposed face into the moving eyes and raised hand.
        same=(plate_ids[book_ids[258]],plate_ids[book_ids[259]])
        if same in plate_fades:plate_fades.remove(same)
        page_fades18.pop((book_ids[259],)+same,None)
        stage(260,[(0.,rig48(news,260,"arms54",1.)),(.91,rig48(embrace,260,"embrace54",2.69)),(2.62,rig48(hands,260,"hands54",5.21))],5.56)
        dusk,actors=stage34[261][-1][1]
        name,x,y,z=actors[0]
        boy=Composite((1280,720),(x,y),Transform(name,zoom=z))
        sky=Composite((1280,720),(0,0),Transform(dusk,xysize=(1280,720)),(0,0),rig48(boy,261,"look54",4.64))
        stage(261,[(0.,rig48(shoulder,261,"beyond54",2.48)),(2.06,sky)],4.99,.51)
    install54()
