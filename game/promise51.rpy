# A51 / Le dessin promis. Existing watercolours and sprites, normalised page time.
init 7 python:
    register48("ask51","""
        vec2 p=pt48;
        float t=t48;
        if(p.x>660. && p.x<928. && p.y<224.){
            // Two beats of the question. Keep the wrist in contact with the well.
            float up=smoothstep(.19,.88,t)-.59*smoothstep(1.01,1.63,t)+.59*smoothstep(1.89,2.43,t);
            float a=-.144*(1.-up)*(1.-smoothstep(113.,148.,p.y));
            a*=1.-smoothstep(793.,834.,p.x)*smoothstep(92.,134.,p.y);
            vec2 joint=vec2(768.,154.);
            vec2 q=joint+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-joint);
            float cloth=smoothstep(805.,886.,p.x)*smoothstep(144.,152.,p.y);
            q.y-=cloth*5.9*sin(3.61*t-1.53*cloth)*(1.-smoothstep(1.92,2.97,t));
            vec4 art=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
            // The mouth follows the two phrases once. Keep the painted line at rest.
            vec2 m=q-vec2(727.5,111.7);
            float say=smoothstep(.28,.51,t)-smoothstep(.58,.94,t)
                +.73*(smoothstep(1.71,1.99,t)-smoothstep(2.14,2.53,t));
            float lip=length(vec2(m.x/3.65,(m.y-.40*m.x-.9*say)/(.56+1.34*say)));
            art.rgb=mix(art.rgb,vec3(.53,.31,.20),.86*say*(1.-smoothstep(.72,1.28,lip)));
            gl_FragColor=art;
        }
    """)
    # Return to the leather portfolio from page 11. Replay the hand motion in
    # the opposite direction, never changing the timeline of the early chapter.
    class TakePaper51(Motion48):
        def __call__(self,tr,st,at):
            t=time36(self.n)
            if t is None:return super(TakePaper51,self).__call__(tr,st,at)
            tr.u_time48=max(.25,2.55-1.69*t)
            return .024 if t<1.37 else None

    register48("sheets51","""
        // Left edge of the tree drawing is the hinge of the second sheet.
        // Resolve the projected plane in coordinates along/across the fold.
        vec2 p=pt48-vec2(198.,0.);
        p.x=abs(p.x);
        float t=t48;
        vec4 plate=texture2D(tex0,p/dim48);
        float u=smoothstep(1.61,2.92,t);
        float theta=2.84*(1.-u);
        vec2 a=vec2(714.,116.);
        vec2 along=vec2(-89.,246.);
        vec2 across=vec2(265.,47.);
        vec2 d=p-a;
        float det=across.x*along.y-along.x*across.y;
        float x=(d.x*along.y-along.x*d.y)/det;
        float y=(across.x*d.y-d.x*across.y)/det;
        // The right lower corner is 20 px farther out than the upper corner.
        float width=1.+.07*y;
        float projection51=cos(theta);
        float depth=.097*sin(theta);
        float den=projection51+x*depth;
        float s=x/(abs(den)<.0001?.0001:den);
        float v=.5+(y-.5)*(1.-s*depth);
        float edge=min(min(v,1.-v),min(s,1.+.07*v-s));
        float visible=smoothstep(-.003,.003,edge)*smoothstep(.001,.009,abs(projection51));
        if(t<2.92 && p.x>345. && p.y<441.){
            // Expose the same wash of sand, including the fixed pebble above
            // the fox, until the tree page touches the ground.
            float field=smoothstep(-.026,.002,x)*(1.-smoothstep(width+.012,width+.09,x));
            field*=smoothstep(-.028,.001,y)*(1.-smoothstep(1.01,1.095,y));
            vec2 sand=vec2(258.-.455*(p.x-620.),169.+.76*(p.y-120.));
            vec4 base=texture2D(tex0,clamp(sand/dim48,vec2(0.),vec2(1.)));
            base.rgb*=mix(vec3(1.,.979,.942),vec3(1.),smoothstep(190.,413.,p.y));
            plate=mix(plate,base,field);
            float falloff=.038+.086*sin(theta);
            float shade=smoothstep(min(0.,projection51)-falloff,min(0.,projection51),x)*(1.-smoothstep(max(0.,projection51),max(0.,projection51)+falloff,x));
            shade*=smoothstep(-.04,.04,y)*(1.-smoothstep(1.,1.09,y));
            plate.rgb*=1.-vec3(.095,.126,.167)*shade;
            if(visible>0.){
                vec2 tex=a+s*across+v*along;
                vec4 ink=texture2D(tex0,tex/dim48);
                vec3 paper=texture2D(tex0,vec2(373.+42.*s,129.+54.*v)/dim48).rgb;
                vec3 back=mix(paper,ink.rgb,.112);
                vec3 page=mix(back,ink.rgb,step(0.,projection51))*(1.-.105*sin(theta));
                page=mix(vec3(.78,.57,.34),page,smoothstep(-.002,.004,edge));
                plate.rgb=mix(plate.rgb,page,visible);
            }
            plate=mix(plate,texture2D(tex0,p/dim48),smoothstep(2.78,2.92,t));
        }
        gl_FragColor=plate;
    """)
    register48("laugh51","""
        // The sprite is a separate transparent plane. Head rotates about the
        // scarf knot and shoulders follow two brief, unequal exhalations.
        vec2 p=pt48;
        float t=t48;
        float first=smoothstep(2.93,3.22,t)-smoothstep(3.23,3.58,t);
        float second=smoothstep(3.56,3.79,t)-smoothstep(3.79,4.12,t);
        float lift=first+.58*second;
        float look=smoothstep(1.44,2.14,t)-smoothstep(2.44,2.94,t);
        float ease=smoothstep(4.03,4.53,t)-smoothstep(4.54,5.18,t);
        vec2 neck=vec2(292.,253.);
        float head=1.-smoothstep(211.,272.,p.y);
        float a=(.084*look-.124*lift+.072*ease)*head;
        vec2 q=neck+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-neck);
        q.y+=(7.5*lift-2.6*look)*(1.-smoothstep(277.,408.,p.y));
        q.x-=4.3*look*head;
        float scarf=smoothstep(333.,412.,q.x)*smoothstep(218.,249.,q.y)*(1.-smoothstep(280.,308.,q.y));
        q.y+=scarf*6.*lift;
        gl_FragColor=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)))*(1.-smoothstep(340.,422.,p.y));
    """)

    register48("put51","""
        vec2 p=pt48;
        float t=t48;
        if(p.x>544. && p.x<935. && p.y<352.){
            // Both folded papers follow the fingertip. Feed the lower ends
            // under the stationary pocket welt, preserving its inked edge.
            float slide=1.-smoothstep(.19,1.08,t);
            float lift=48.*slide;
            float seam=640.6-.560*p.x;
            float mask=smoothstep(556.,566.,p.x)*(1.-smoothstep(881.,928.,p.x));
            float pocket=1.-smoothstep(seam-3.,seam-.15,p.y);
            float hand=smoothstep(683.,727.,p.x);
            mask*=mix(pocket,1.-smoothstep(223.,247.,p.y),hand);
            float release=smoothstep(1.25,1.91,t);
            float knuckle=smoothstep(643.,682.,p.x)*(1.-smoothstep(792.,872.,p.x));
            float bend=smoothstep(94.,170.,p.y)*(1.-smoothstep(214.,233.,p.y));
            // The sleeve stays attached at the top of the page.
            vec2 q=p+vec2(0.,lift*smoothstep(0.,96.,p.y));
            q.x-=8.*release*bend*knuckle;
            q.y+=8.*release*bend*knuckle;
            // Project local paper grain down the sheet while its lower part is hidden.
            float front=640.6-.560*q.x;
            float excess=max(0.,q.y-front+4.);
            float hold=1.-smoothstep(680.,688.,q.x);
            vec4 moving=texture2D(tex0,q/dim48);
            if(excess>0. && hold>0.){
                // Continue both sheets under the lip without stretching a
                // single scanline. Occlusion is evaluated in the cloth frame.
                float edgeL=595.-.271*(q.y-251.);
                float edgeR=682.-.224*(q.y-235.);
                float line=min(q.x-edgeL,edgeR-q.x);
                vec2 uv=vec2(606.+.287*(q.x-566.),254.+.162*(q.y-260.));
                vec4 sheet=texture2D(tex0,uv/dim48);
                vec4 lining=texture2D(tex0,vec2(560.-.065*(q.x-550.),195.+(p.y-219.)*.39)/dim48);
                lining.rgb*=.956;
                vec4 back=sheet;
                back.rgb*=vec3(.975,.96,.931);
                back=mix(lining,back,smoothstep(569.,572.,q.x)*(1.-smoothstep(653.,655.,q.x)));
                vec4 continued=mix(back,sheet,smoothstep(-.55,.95,line));
                float border=max(1.-smoothstep(.2,1.55,abs(line)),(1.-smoothstep(.4,1.32,abs(q.x-570.)))*(1.-smoothstep(565.,573.,edgeL)));
                continued.rgb=mix(continued.rgb,vec3(.66,.50,.284),border*.78);
                moving=mix(moving,continued,hold*smoothstep(.0,3.5,excess));
            }
            float rim=1.-smoothstep(0.,7.,seam-p.y);
            moving.rgb*=1.-.053*rim*slide*(1.-hand);
            gl_FragColor=mix(gl_FragColor,moving,mask);
        }
    """)
    register48("tomorrow51","""
        vec2 p=pt48;
        float t=t48;
        // Eyes move first, followed by the chin. At the end the image is
        // identical to the still opening page of 'Demain'.
        if(p.x>518. && p.x<843. && p.y<217.){
            float high=1.-smoothstep(2.52,3.77,t);
            vec2 pivot=vec2(682.,136.);
            float a=-.322*high*(1.-smoothstep(112.,153.,p.y));
            a*=smoothstep(623.,675.,p.x);
            vec2 q=pivot+mat2(cos(a),-sin(a),sin(a),cos(a))*(p-pivot);
            float scarf=(1.-smoothstep(560.,665.,p.x))*smoothstep(78.,105.,p.y)*(1.-smoothstep(132.,167.,p.y));
            q.y+=scarf*5.4*sin(4.*(t-2.09)-1.65*scarf)*(1.-smoothstep(3.24,4.14,t));
            vec2 eye=q-vec2(722.4,115.7);
            float gaze=1.-smoothstep(2.21,2.66,t);
            q.y+=2.23*gaze*(1.-smoothstep(3.,7.,length(eye)));
            gl_FragColor=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
        }
    """)

init 37 python:
    def promise51():
        def stage(n,shots,times,duration):
            pg=book_ids[n-1]
            pulls37.pop(n,None)
            waits35[n]=max(waits35.get(n,0.),duration)
            if pg not in final34:final34[pg]=renpy.displayable(plate_files[plate_ids[pg]])
            seq=Page35(n,shots,times,final34[pg],0.)
            scenes34[pg]=seq
            renpy.image("plate "+plate_ids[pg],seq)
        stage(245,[rig48("a311/A31_W10_01_v01.png",245,"ask51",3.03)],[0.],3.41)
        wallet=Transform("plates/A25_V01_06_v01.png",mesh=True,shader="pp48.fold",function=TakePaper51(246,1.37),u_time48=-1.)
        paper=rig48("plates/A25_V27_05_v01.png",246,"sheets51",3.05)
        def portrait(name):
            # Face, shoulders, and paper are separate planes. Preserve alpha
            # so that the original ground wash continues behind the reader.
            img="images/characters/prince/prince_"+name+".png"
            actor=Composite((1280,720),(-228,-60),Transform(img,zoom=1.4))
            return Composite((1280,720),(0,0),paper,(0,0),rig48(actor,246,"laugh51",5.23))
        stage(246,[wallet,portrait("calm_rightdown"),portrait("joy"),portrait("calm_rightdown")],[0.,1.34,2.94,4.59],5.62)
        fx10[book_ids[245]]="FX_paper"
        beat35[246]=.69
        pan35[246]=-.12
        stage(247,[rig48("a31/A30_W06_04_v01.png",247,"put51",1.98),
            rig48("a311/A31_W10_02_v01.png",247,"tomorrow51",4.16)],[0.,2.11],4.96)
        # Separate the two paper close-ups. The final well image holds into page 248.
        before,pg=book_ids[245:247]
        page_fades18[(pg,plate_ids[before],plate_ids[pg])]=.10
    promise51()
