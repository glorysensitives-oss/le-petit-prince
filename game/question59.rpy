# A59 · Le mouton a-t-il mangé la fleur ? The two objects are an imagined
# precaution. Return to the unchanged sketch before leaving the desk.
init 14 python:
    register48("pencil59","""
        vec2 p=pt48;
        if(p.x>406. && p.x<614. && p.y>64. && p.y<255.){
            float down=smoothstep(.14,1.02,t48);
            float roll=smoothstep(.93,1.49,t48)-.08*smoothstep(1.49,1.76,t48);
            float tilt=-.236*(1.-down)+.046*sin(3.14159*roll);
            vec2 anchor=vec2(433.,219.);
            vec2 slide=vec2(15.*(1.-roll),-38.*(1.-down));
            vec2 q=anchor+mat2(cos(tilt),-sin(tilt),sin(tilt),cos(tilt))*(p-anchor-slide);
            vec4 paper=texture2D(tex0,vec2(p.x,36.+.42*(p.y-64.))/dim48);
            vec4 wood=texture2D(tex0,q/dim48);
            float ink=smoothstep(.104,.207,wood.r-wood.b);
            ink=max(ink,1.-smoothstep(.82,.943,wood.g));
            ink*=smoothstep(424.,431.,q.x)*smoothstep(148.,154.,q.y)*(1.-smoothstep(223.,228.,q.y));
            float along=clamp(dot(p-anchor-vec2(slide.x,5.),vec2(.856,-.518)),0.,109.);
            float shadow=length(p-anchor-vec2(slide.x,5.)-along*vec2(.856,-.518));
            paper.rgb*=1.-(.042+.079*down)*(1.-smoothstep(.8,9.-4.*down,shadow));
            gl_FragColor=mix(paper,wood,ink);
        }
    """)

    # Project the original glass, painted on its side, around the rose.
    # The lip is foreshortened independently of the long sides of the bell.
    register48("glass59","""
        vec2 p=pt48;
        float u=smoothstep(2.47,4.16,t48);
        float y=364.-65.*(1.-u);
        float x=443.+4.*(1.-u);
        vec2 d=p-vec2(x,y);
        float v=d.y/1.46;
        float r=length(d/vec2(101.,22.));
        vec2 axis=vec2(.614,.789);
        vec2 src=vec2(771.,335.)+axis*d.x*.666+vec2(-.789,.614)*v;
        vec4 raw=texture2D(tex0,clamp(src/dim48,vec2(0.),vec2(1.)));
        float lines=1.-smoothstep(.79,.951,raw.r);
        lines*=1.-smoothstep(-54.,-46.,d.y);
        float side=1.-smoothstep(.19,1.34,abs(abs(d.x)-101.));
        lines=max(lines,.55*side*smoothstep(-56.,-44.,d.y)*(1.-smoothstep(-8.,-1.,d.y)));
        lines*=.67;
        lines*=1.-smoothstep(104.,119.,abs(d.x));
        float lip=(1.-smoothstep(.18,1.21,abs(r-1.)*mix(101.,22.,smoothstep(.01,.44,abs(d.y)/22.))))*.46;
        float inside=length(vec2(d.x/99.,min(0.,d.y+171.)/98.));
        float body=(1.-smoothstep(.98,1.,inside))*(1.-smoothstep(0.,21.,d.y));
        float light=(1.-smoothstep(1.,6.,abs(d.x+83.+.04*d.y)))*smoothstep(-211.,-176.,d.y)*(1.-smoothstep(-81.,-21.,d.y));
        float a=max(max(lip,lines),.081*body+.36*light);
        vec3 tint=mix(vec3(.69,.824,.877),vec3(.47,.507,.531),max(lines,lip));
        tint=mix(tint,vec3(1.,1.,.973),min(1.,light*2.));
        gl_FragColor=vec4(tint*a,a);
    """)

    register48("crate59","""
        vec2 p=pt48-vec2(109.,34.);
        float rest=smoothstep(4.42,5.35,t48);
        float up=1.-rest;
        float baseEdge=195.-.51*max(0.,p.x-852.);
        float gap=24.*up;
        // The three holes are fixed in the side wall. Move only the lid.
        vec2 q=p+vec2(-6.*up,gap+.037*(p.x-753.)*up);
        vec4 body=texture2D(tex0,clamp(p/dim48,vec2(0.),vec2(1.)));
        vec4 lid=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
        float edge=195.-.51*max(0.,q.x-852.);
        float top=151.+.425*max(0.,672.-q.x);
        float roof=smoothstep(top-2.,top+.7,q.y)*(1.-smoothstep(edge-1.,edge+1.,q.y));
        roof*=smoothstep(614.,618.,q.x)*(1.-smoothstep(893.,897.,q.x));
        float side=smoothstep(620.,624.,p.x)*(1.-smoothstep(888.,892.,p.x));
        float soil=smoothstep(573.,682.,p.x)*(1.-smoothstep(947.,1064.,p.x))*smoothstep(295.,317.,p.y)*(1.-smoothstep(339.,376.,p.y));
        float slit=side*smoothstep(baseEdge-gap-8.,baseEdge-gap,p.y)*(1.-smoothstep(baseEdge-2.,baseEdge+2.,p.y));
        vec3 pigment=mix(vec3(.65,.511,.363),body.rgb,smoothstep(baseEdge-1.,baseEdge+1.,p.y));
        float coverage=max(max(side*smoothstep(baseEdge-.5,baseEdge+.8,p.y)*(1.-smoothstep(333.,346.,p.y)),slit),soil);
        float a=max(roof,coverage)*smoothstep(3.57,4.32,t48);
        gl_FragColor=vec4(mix(pigment,lid.rgb,roof)*a,a);
    """)

    register48("bells59","""
        vec2 p=pt48;
        float t=t48;
        float first=smoothstep(.17,.4525,t)-smoothstep(.50,1.14,t);
        float next59=smoothstep(.59,.9525,t)-smoothstep(1.03,1.59,t);
        vec2 d=p-vec2(906.,194.);
        vec2 b=p-vec2(1106.,186.);
        float star=first*(1.-smoothstep(1.,6.2,length(d)))+next59*(1.-smoothstep(.73,5.6,length(b)));
        gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.,.972,.769),.91*star);
    """)

    register48("shadow59","""
        vec2 p=pt48;
        float t=t48;
        float hesitate=smoothstep(1.74,2.59,t)-.37*smoothstep(2.87,3.72,t);
        float lift=smoothstep(2.26,3.33,t)-.24*smoothstep(3.38,4.02,t);
        float wrist=smoothstep(289.,574.,p.x)*(1.-smoothstep(744.,828.,p.x));
        wrist*=smoothstep(195.,224.,p.y)*(1.-smoothstep(310.,379.,p.y));
        vec2 q=p+vec2(9.,-2.5)*wrist*hesitate;
        float knuckle=smoothstep(644.,743.,p.x)*(1.-smoothstep(765.,791.,p.x));
        float fingertips=knuckle*smoothstep(233.,259.,p.y)*(1.-smoothstep(294.,319.,p.y));
        q.y+=7.*lift*fingertips;
        q.x+=7.*lift*fingertips;
        float shadow=smoothstep(311.,326.,p.y)*(1.-smoothstep(365.,401.,p.y))*smoothstep(527.,705.,p.x)*(1.-smoothstep(763.,827.,p.x));
        q.x+=6.*shadow*lift;
        vec4 paper=texture2D(tex0,q/dim48);
        float bar=abs(p.x-995.+1.03*(p.y-265.));
        float sheet=smoothstep(248.,278.,p.y)*(1.-smoothstep(404.,429.,p.y));
        float dusk=smoothstep(2.27,4.37,t);
        paper.rgb*=1.-.107*dusk*sheet*(1.-smoothstep(14.,34.,bar));
        gl_FragColor=paper;
    """)

    register48("question59","""
        // The stars stay at precisely the same pixels. Let the reflection
        // below the sill disappear as the music leaves the room.
        vec2 p=pt48;
        float end59=1.-smoothstep(.16,2.61,t48);
        float night=smoothstep(274.,391.,p.y)*(1.-smoothstep(406.,452.,p.y));
        float shade=1.-smoothstep(13.,44.,abs(p.x-990.+1.03*(p.y-265.)));
        float sill=1.-smoothstep(7.,32.,abs(p.y-315.-.177*(p.x-905.)));
        float pane=night*max(shade,sill)*end59*smoothstep(383.,712.,p.x)*(1.-smoothstep(1082.,1218.,p.x));
        gl_FragColor.rgb*=vec3(1.)-pane*vec3(.164,.123,.079);
    """)

init 45 python:
    def present59(n,frames,cuts,wait,fade):
        pg=book_ids[n-1]
        pulls37.pop(n,None)
        waits35[n]=max(wait,waits35.get(n,0.))
        view=Page35(n,frames,cuts,final34[pg],fade)
        scenes34[pg]=view
        renpy.image("plate "+plate_ids[pg],view)

    def install59():
        drawing=final34[book_ids[276]]
        flower="trial25/rose_farewell_v02.png"
        thorn=Transform(flower,crop=(575,532,25,39))
        plant=Composite((1080,1080),(522,883),thorn,(0,0),flower)
        # Keep both objects on the same paper. The daydream fades back to the
        # pencil, without depicting either possible outcome of the question.
        garden=Composite((1280,720),(0,0),"plates/A05-garden.png",(-97,0),"plates/A05-garden.png",(300,94),Transform(plant,zoom=.265))
        thought=Composite((1280,720),(0,0),garden,
            (0,0),rig48("plates/A05-dome.png",277,"glass59",4.23),
            (0,0),rig48("plates/A25_V02_06_v01.png",277,"crate59",5.46))
        present59(277,[rig48(drawing,277,"pencil59",1.82),thought,drawing],[0.,1.92,6.03],7.57,.58)
        window,hand=scenes34[book_ids[277]].parts
        opened=Transform(window,mesh=True,shader="pp48.sash58",u_time48=5.09)
        present59(278,[rig48(opened,278,"bells59",1.62),rig48(hand,278,"shadow59",4.48)],[0.,1.58],5.52,.48)
        stage34[278]=[(0.,stage34[278][0][1]),(1.58,stage34[278][-1][1])]
        present59(279,[rig48(final34[book_ids[278]],279,"question59",2.7)],[0.],6.58,0.)
        for n,duration in [(277,.37),(278,.32),(279,.82)]:
            prev,pg=book_ids[n-2:n]
            page_fades18[(pg,plate_ids[prev],plate_ids[pg])]=duration
    install59()
