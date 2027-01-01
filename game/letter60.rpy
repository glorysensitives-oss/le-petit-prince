# A60 · Écrivez-moi. Keep the two versions of the desert in register.
init 14 python:
    register48("slopes60","""
        vec2 p=pt48;
        float t=t48;
        if(p.y>245. && p.y<448.){
            // The brush enters from two opposite edges. The lines meet
            // immediately below the star, which is already on the paper.
            float left=clamp(p.x/688.,0.,1.);
            float right=clamp((1280.-p.x)/592.,0.,1.);
            float leftTime=.49+2.97*left;
            float rightTime=1.19+2.27*right;
            float at60=mix(leftTime,rightTime,smoothstep(674.,699.,p.x));
            float grain=texture2D(tex0,vec2(p.x,p.y-216.)/dim48).b;
            float delay=.0017*(p.y-352.)+1.33*(grain-.91);
            float wash=smoothstep(at60-.34+delay,at60+.48+delay,t);
            vec4 paper=texture2D(tex0,(p-vec2(0.,199.))/dim48);
            if(abs(p.x-681.)<32.)paper=texture2D(tex0,(p-vec2(47.,199.))/dim48);
            float band=smoothstep(251.,281.,p.y)*(1.-smoothstep(406.,441.,p.y));
            gl_FragColor=mix(gl_FragColor,paper,(1.-wash)*band);
        }
    """)

    register48("trace60","""
        // An incomplete brush mark. It never resolves into a set of tracks.
        vec2 p=pt48;
        float t=t48;
        if(p.x>235. && p.x<466. && p.y>361. && p.y<451.){
            float x=clamp((p.x-289.)/126.,0.,1.);
            float grain=texture2D(tex0,vec2(p.x-70.,p.y-230.)/dim48).r;
            float reveal=smoothstep(1.37+1.04*x,2.02+1.04*x,t+1.83*(grain-.973));
            gl_FragColor*=reveal;
        }
    """)

    register48("letter60","""
        vec2 p=pt48;
        float t=t48;
        // A curl crosses the free corner. Hold the lower fold against the
        // table. The letter is deliberately blank in every reading mode.
        float lift=smoothstep(.51,1.89,t)-1.14*smoothstep(1.89,3.06,t)+.14*smoothstep(3.06,3.93,t);
        float bend=smoothstep(.92,2.15,t)-smoothstep(2.15,3.77,t);
        vec2 q=p;
        float corner=1.-smoothstep(24.,238.,length((p-vec2(128.,74.))*vec2(.92,1.15)));
        float lip=1.-smoothstep(38.,126.,length(p-vec2(135.,78.)));
        float hinge=1.-smoothstep(76.,268.,p.y);
        q.y+=hinge*(21.*lift*corner+9.2*bend*lip);
        q.x+=hinge*(9.*lift*corner-16.*bend*lip);
        float spread=smoothstep(161.,323.,p.x)*(1.-smoothstep(336.,474.,p.x));
        q.y+=spread*hinge*5.9*bend;
        vec4 sheet=texture2D(tex0,clamp(q/dim48,vec2(0.),vec2(1.)));
        float left=q.x-117.-.64*max(0.,q.y-111.);
        float edge=1.-smoothstep(1.,108.,abs(left+32.));
        float under=edge*corner*smoothstep(71.,125.,p.y)*(1.-smoothstep(-8.,5.,left));
        sheet.rgb*=1.-.147*under*max(0.,lift);
        float rim=lip*smoothstep(0.,32.,left)*(1.-smoothstep(86.,154.,q.y));
        sheet.rgb=mix(sheet.rgb,vec3(1.,.994,.963),.17*rim*bend);
        gl_FragColor=sheet;
    """)

init 46 python:
    def install60():
        base=final34[book_ids[279]]
        trace=final34[book_ids[280]]
        paper=final34[book_ids[281]]
        present59(280,[rig48(base,280,"slopes60",4.34)],[0.],6.03,0.)
        meeting=Composite((1280,720),(0,0),base,(0,0),rig48(trace,281,"trace60",3.24))
        present59(281,[meeting],[0.],6.27,0.)
        present59(282,[rig48(paper,282,"letter60",4.01)],[0.],6.88,0.)
        for n,duration in [(280,1.06),(281,0.),(282,.92)]:
            prev,pg=book_ids[n-2:n]
            pair=plate_ids[prev],plate_ids[pg]
            if n==281 and pair in plate_fades:plate_fades.remove(pair)
            page_fades18[(pg,)+pair]=duration
    install60()
