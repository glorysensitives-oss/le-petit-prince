# A50 / Le goût de l'eau. Original paths and still frames remain available.
# Coordinates are measured in the source illustrations at 1280x720.
init 6 python:
    register48("request50","""
        vec2 p=pt48;
        float t=t48;
        if(p.x>665. && p.x<954. && p.y<245.){
            // The child's wrist remains on the stone. He looks up before the cut.
            vec2 joint=vec2(767.,159.);
            float k=1.-smoothstep(.16,1.05,t);
            float a=-.164*k*(1.-smoothstep(126.,160.,p.y));
            vec2 q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            float freeEnd=smoothstep(808.,895.,p.x)*smoothstep(137.,150.,p.y);
            q.y-=freeEnd*6.2*sin(4.5*t-1.7*freeEnd);
            gl_FragColor=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
        }
        vec2 d=p-vec2(406.,195.);
        float inside=1.-smoothstep(.61,.98,length(d/vec2(74.,9.8)));
        float sun=1.-smoothstep(1.,23.,abs(d.x+48.-72.*t));
        gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.,.986,.93),inside*sun*.62*(1.-smoothstep(0.,2.,abs(d.y-1.1*sin(.16*d.x-4.*t)))));
    """)

    # The edge separating wood from lips is common to both independently
    # articulated actors. The paper between them comes from the same plate.
    register48("drink50","""
        vec2 p=pt48;
        float t=t48;
        if(p.x<1040. && p.y<450.){
            float reach=smoothstep(1.44,2.63,t);
            float k=1.-reach;
            float sip=smoothstep(2.71,3.43,t)-.32*smoothstep(3.63,4.18,t);
            float swallow=smoothstep(3.64,3.90,t)-smoothstep(3.94,4.34,t);
            float breathe=smoothstep(4.08,4.65,t)-smoothstep(4.66,5.12,t);
            vec2 lip=vec2(617.,195.);
            vec2 slide=vec2(-67.*k,13.*k-7.*sin(3.14159*reach)-1.45*sip);
            float a=-.153*k+.049*sip;
            mat2 inv=mat2(cos(a),-sin(a),sin(a),cos(a));
            vec2 b=lip+inv*(p-lip-slide);
            // Cup and hands are rigid. Forearms articulate between wrist and elbow.
            vec2 wrist=vec2(349.,319.);
            vec2 moved=lip+mat2(cos(a),sin(a),-sin(a),cos(a))*(wrist-lip)+slide;
            vec2 elbow=vec2(150.,293.)+vec2(-26.*k,36.*k-5.*sip);
            vec2 arm=moved-elbow;
            float hinge=atan(arm.y,arm.x)-.130;
            mat2 lower=mat2(cos(hinge),-sin(hinge),sin(hinge),cos(hinge));
            vec2 forearm=wrist+lower*(p-moved);
            forearm.x+=max(0.,349.-forearm.x)*(1.-200.7/max(length(arm),155.));
            forearm=mix(p,forearm,smoothstep(0.,117.,p.x));
            b=mix(forearm,b,smoothstep(274.,360.,b.x));
            b.y=max(0.,b.y);
            // Lag of the bail about the two side pins. Its feet stay attached.
            float bail=(1.-smoothstep(93.,149.,b.y))*smoothstep(378.,405.,b.x);
            b.x+=bail*(141.-b.y)*(.038*sin(6.28318*reach)+.028*sin(7.*max(0.,t-2.63))*exp(-3.4*max(0.,t-2.63)));
            // Restrict counter-motion of the sky to the inside of the elliptical rim.
            vec2 v=b-vec2(505.,170.);
            v.y-=.194*v.x;
            float pool=1.-smoothstep(.55,.99,length(v/vec2(98.,15.)));
            float ripple=(.36+1.6*sin(3.14159*reach)+.56*sip)*sin(.082*v.x-6.2*t);
            b.y+=pool*(ripple+a*v.x*.28);
            vec4 bucket=texture2D(tex0,clamp(b/dim48,vec2(0.),vec2(1.)));
            float sweep=1.-smoothstep(1.5,34.,abs(v.x+80.-135.*reach));
            float streak=1.-smoothstep(.5,2.6,abs(v.y+2.+ripple));
            bucket.rgb=mix(bucket.rgb,vec3(1.,.992,.93),.58*pool*sweep*streak);
            // Head follows the last part of the lift. A small movement of the
            // throat travels down towards the scarf after the sip.
            vec2 neck=vec2(733.,260.);
            float head=1.-smoothstep(1.80,2.63,t);
            float turn=-.080*head+.023*sip;
            vec2 delta=vec2(20.*head-1.53*sip,1.20*sip);
            vec2 f=neck+mat2(cos(turn),-sin(turn),sin(turn),cos(turn))*(p-neck-delta);
            f=mix(f,p,smoothstep(220.,282.,p.y));
            float wave=1.-smoothstep(2.,18.,abs(p.y-239.-34.*smoothstep(3.65,4.33,t)));
            f.x+=3.2*swallow*wave*(1.-smoothstep(9.,42.,abs(p.x-686.-.98*(p.y-240.))));
            f.y-=1.8*swallow*(1.-smoothstep(15.,52.,length(p-vec2(653.,228.))));
            f.y+=2.3*breathe*smoothstep(702.,804.,p.x)*smoothstep(229.,285.,p.y)*(1.-smoothstep(350.,402.,p.y));
            vec4 face=texture2D(tex0,clamp(f/dim48,vec2(0.),vec2(1.)));
            // Reveal the original closed lashes as the lid descends.
            float eye=1.-smoothstep(2.12,2.57,t);
            vec2 e=f-vec2(652.,157.);
            if(abs(e.x)<16. && abs(e.y)<11. && eye>.0){
                float erase=(1.-smoothstep(9.,14.,abs(e.x)))*(1.-smoothstep(3.5,7.8,abs(e.y-1.)));
                vec3 skin=texture2D(tex0,(f+vec2(0.,11.))/dim48).rgb;
                face.rgb=mix(face.rgb,skin,erase*smoothstep(0.,.68,eye));
                float oval=length((e+vec2(1.7,1.5*eye))/vec2(2.45,1.+4.25*eye));
                face.rgb=mix(face.rgb,vec3(.51,.325,.188),eye*(1.-smoothstep(.79,1.22,oval)));
            }
            vec2 y=vec2(b.y,f.y);
            vec2 cut=vec2(608.3)+4.05*smoothstep(vec2(169.),vec2(180.),y)
                +5.0*smoothstep(vec2(190.),vec2(196.),y)-2.8*smoothstep(vec2(196.),vec2(203.),y)
                +.8*smoothstep(vec2(204.),vec2(211.),y);
            float edgeB=cut.x-.294*clamp(b.y-210.,0.,68.);
            float edgeF=cut.y-.8*smoothstep(211.,219.,f.y)+1.9*smoothstep(222.,232.,f.y);
            float cover=1.-smoothstep(edgeB-.92,edgeB+.64,b.x);
            float child=smoothstep(edgeF-.95,edgeF+.43,f.x);
            vec4 paper=texture2D(tex0,vec2((1066.+.15*p.x)/1280.,p.y/720.));
            vec4 back=mix(paper,bucket,cover);
            float join=smoothstep(.92,1.,reach)*smoothstep(176.,182.,f.y)*(1.-smoothstep(209.,214.,f.y));
            back=mix(back,bucket,join*(1.-smoothstep(617.,620.,b.x)));
            gl_FragColor=mix(back,face,child);
        }
    """)

    register48("gift50","""
        vec2 p=pt48;
        float t=t48;
        if(p.x<1080. && p.y<444.){
            float rest=smoothstep(.05,.94,t);
            float k=1.-rest;
            float dt=max(0.,t-.94);
            float settle=sin(dt*14.)*exp(-4.15*dt);
            float drift=sin(3.14159*rest);
            vec2 lip=vec2(603.,196.);
            float a=.152*k-.012*settle;
            vec2 shift=vec2(69.*k,-2.*k-11.*drift+3.1*settle);
            vec2 b=lip+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-lip-shift);
            // Retain the hand contact right through the small check at the wrists.
            vec2 joint=vec2(319.,321.);
            vec2 fore=lip+mat2(cos(a),sin(a),-sin(a),cos(a))*(joint-lip)+shift;
            vec2 arm=fore-vec2(135.+44.*k,328.-28.*k);
            float angle=atan(arm.y,arm.x)+.038;
            vec2 band=joint+mat2(cos(angle),-sin(angle),sin(angle),cos(angle))*(p-fore);
            band.x+=max(0.,319.-band.x)*(1.-184./max(162.,length(arm)));
            band=mix(p,band,smoothstep(1.,125.,p.x));
            b=mix(band,b,smoothstep(218.,335.,b.x));
            float bail=1.-smoothstep(124.,179.,b.y);
            b.x+=bail*(177.-b.y)*(.074*drift+.077*exp(-2.69*dt)*sin(12.*dt));
            vec2 v=b-vec2(479.,194.);
            float pool=1.-smoothstep(.7,.99,length(v/vec2(112.,18.)));
            float wave=.058*v.x*drift+.036*v.x*sin(11.2*dt)*exp(-1.65*dt);
            wave+=2.*sin(v.x*.09-6.2*dt)*exp(-1.15*dt);
            b.y+=pool*wave;
            vec4 vessel=texture2D(tex0,clamp(b/dim48,vec2(0.),vec2(1.)));
            // One streak of reflected morning light moves across the water, then rests.
            float sun=smoothstep(.95,2.50,t)*(1.-smoothstep(3.19,4.34,t));
            float light=1.-smoothstep(4.,57.,abs(v.x+86.-143.*smoothstep(1.03,3.86,t)));
            float line=1.-smoothstep(.35,2.6,abs(v.y+wave+1.5+.017*v.x));
            float echo=1.-smoothstep(.4,1.8,abs(v.y+wave-4.8));
            vessel.rgb=mix(vessel.rgb,vec3(1.,.99,.92),pool*light*sun*(.82*line+.43*echo));
            // Open the eye as the weight leaves the mouth. Pivot at the scarf.
            float head=1.-smoothstep(.10,.92,t);
            float breath=smoothstep(.94,1.51,t)-smoothstep(1.6,2.32,t);
            float turn=-.041*head+.013*breath;
            vec2 neck=vec2(818.,273.);
            vec2 f=neck+mat2(cos(turn),-sin(turn),sin(turn),cos(turn))*(p-neck+vec2(13.*head,0.));
            f=mix(f,p,smoothstep(242.,304.,p.y));
            f.y+=2.85*breath*smoothstep(763.,837.,p.x)*smoothstep(260.,298.,p.y)*(1.-smoothstep(356.,408.,p.y));
            vec4 face=texture2D(tex0,clamp(f/dim48,vec2(0.),vec2(1.)));
            vec2 e=f-vec2(750.,148.);
            float closed=1.-smoothstep(.35,.77,t);
            if(abs(e.x)<14. && abs(e.y)<10. && closed>.0){
                vec3 skin=texture2D(tex0,(f+vec2(0.,13.))/dim48).rgb;
                float lid=1.-smoothstep(.61,1.,length(e/vec2(8.,9.)));
                face.rgb=mix(face.rgb,skin,closed*lid);
                float lash=abs(e.y-2.1+.032*e.x*e.x);
                face.rgb=mix(face.rgb,vec3(.54,.361,.23),closed*(1.-smoothstep(.36,1.35,lash))*(1.-smoothstep(7.,10.,abs(e.x))));
            }
            // Rebuild the tiny section of chin under the painted bead when it breaks free.
            float free=smoothstep(1.54,1.65,t);
            vec2 c=f-vec2(704.7,234.3);
            if(abs(c.x)<11. && c.y>-26. && c.y<14.){
                float edge=length((f-vec2(723.,213.))*vec2(.95,1.))-21.4;
                float ink=1.-smoothstep(.18,1.65,abs(edge));
                float area=(1.-smoothstep(6.,10.,abs(c.x)))*smoothstep(-25.,-19.,c.y)*(1.-smoothstep(6.,10.,c.y));
                vec3 page=texture2D(tex0,(f-vec2(32.,0.))/dim48).rgb;
                vec3 shade=texture2D(tex0,(f+vec2(16.,-14.))/dim48).rgb;
                vec3 patch=mix(shade,page,smoothstep(-.65,.85,edge));
                patch=mix(patch,vec3(.67,.47,.305),ink);
                face.rgb=mix(face.rgb,patch,area*free);
            }
            vec4 paper=texture2D(tex0,vec2((1078.+.148*p.x)/1280.,p.y/720.));
            gl_FragColor=mix(mix(paper,vessel,1.-smoothstep(616.,639.,b.x)),face,smoothstep(654.,677.,f.x));
            // A short free fall. Use the original blue pigments; fade only below the drawing.
            float fall=max(0.,t-1.61);
            vec2 d=p-vec2(705.9-3.*fall,232.4+13.*fall+798.*fall*fall);
            if(t>=1.54 && fall<.56 && abs(d.x)<10. && abs(d.y)<15.){
                float elong=1.+.28*exp(-10.*fall)*cos(30.*fall);
                vec2 uv=d*vec2(sqrt(elong),1./elong);
                float rr=length(uv/vec2(6.15,6.65));
                vec3 dye=texture2D(tex0,(vec2(704.7,234.7)+uv*vec2(.93,.86))/dim48).rgb;
                dye=mix(dye,vec3(.69,.79,.825),.54*smoothstep(.64,1.,rr));
                float shine=1.-smoothstep(.15,1.6,length(uv-vec2(-1.9,-1.45)));
                dye=mix(dye,vec3(.998,.984,.932),shine);
                gl_FragColor.rgb=mix(gl_FragColor.rgb,dye,free*(1.-smoothstep(.84,1.11,rr))*(1.-smoothstep(355.,410.,p.y)));
            }
            // Warm only the lit edge of hair, cheek and reflected sky. Paper remains white.
            float dawn=smoothstep(1.28,3.57,t);
            float tint=(1.-smoothstep(55.,240.,length((p-vec2(765.,96.))*vec2(1.,1.12))))*smoothstep(.115,.34,gl_FragColor.r-gl_FragColor.b);
            gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.,.927,.68),.126*tint*dawn+.041*pool*dawn);
        }
    """)

init 36 python:
    def water50():
        ask=rig48("a31/A30_W06_03_v01.png",243,"request50",1.44)
        drink=rig48("a31/A30_W06_02_v01.png",243,"drink50",5.14)
        morning=rig48("plates/A25_V27_04_v01.png",244,"gift50",4.36)
        for n,parts,cuts,hold in [(243,[ask,drink],[0.,1.43],5.67),(244,[morning],[0.],4.91)]:
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(hold,waits35.get(n,0.))
            if pg not in final34:final34[pg]=renpy.displayable(plate_files[plate_ids[pg]])
            scene=Page35(n,parts,cuts,final34[pg],0.)
            scenes34[pg]=scene
            renpy.image("plate "+plate_ids[pg],scene)
        # Restrict the between-page dissolve to avoid showing two bucket outlines.
        before,pg=book_ids[242:244]
        page_fades18[(pg,plate_ids[before],plate_ids[pg])]=.10
    water50()
