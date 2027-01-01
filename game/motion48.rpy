# All coordinates refer to the original 1280 x 720 plate. The engine runs the
# gesture clock only while the corresponding say statement owns the page.
init 3 python:
    class Motion48:
        def __init__(self,n,end):
            self.n=n
            self.end=end
        def __call__(self,tr,st,at):
            t=time36(self.n)
            tr.u_time48=-1. if t is None else min(self.end,t)
            if t is None:
                return .05 if not still35() and hold31.page!=book_ids[self.n-1] else None
            if hold31.waiting65:return .11
            return .024 if t<self.end else None
    def rig48(img,n,name,end):
        return Transform(img,mesh=True,shader="pp48."+name,function=Motion48(n,end),u_time48=-1.)

    def register48(name,body):
        renpy.register_shader("pp48."+name,glsl=100,variables="""
            uniform sampler2D tex0;
            varying vec2 v_tex_coord;
            uniform float u_time48;
        """,fragment_300="""
            vec2 dim48=vec2(1280.,720.);
            vec2 pt48=v_tex_coord*dim48;
            float t48=u_time48;
            if(t48>=0.){
            """+body+"""
            }
        """)

    register48("fold","""
        vec2 p=pt48-vec2(350.,0.);
        if(p.x>92. && p.y<340.){
            // The leather welt stays in front of the paper. Fingers, paper and wrist
            // travel together after the free corner has turned about the top edge.
            float slide=smoothstep(1.39,2.32,t48)-.075*smoothstep(2.32,2.60,t48);
            float welt=min(214.+.272*(p.x-105.),252.+.037*(p.x-257.));
            float edge=1.-smoothstep(welt-2.,welt+1.,p.y);
            float wrist=1.-smoothstep(657.,884.,p.x);
            float pocket=mix(edge,1.,smoothstep(400.,436.,p.x));
            float paper=smoothstep(118.,151.,p.x)*pocket;
            vec2 q=p-vec2(-11.,24.)*slide*wrist;
            vec4 moved=texture2D(tex0,(vec2(350.,0.)+vec2(q.x,max(0.,q.y)))/dim48);
            // Keep both shoulders of the leather opening on the stationary layer.
            paper*=mix(1.,smoothstep(128.,150.,q.x),smoothstep(175.,191.,p.y));
            gl_FragColor=mix(gl_FragColor,moved,paper);
            // Perspective foreshortening of the triangular paper flap. The fold
            // edge stays put and the back face loses light near the vertical.
            float u=smoothstep(.31,1.34,t48);
            vec2 a=vec2(158.,173.), axis=normalize(vec2(165.,-24.));
            vec2 normal=vec2(-axis.y,axis.x);
            vec2 d=q-a;
            float x=dot(d,axis),y=dot(d,normal);
            float angle=2.86*(1.-u);
            float h=68.*cos(angle)/(1.-.13*sin(angle));
            float f=y/(abs(h)<.01?.01:h);
            float side=min(x-29.*f,164.-x-135.*f);
            float cover=smoothstep(-.6,.65,side)*smoothstep(-.35,.8,abs(h)-abs(y))*step(0.,f);
            if(x>0. && x<165. && u<1.){
                float shade=sin(angle)*exp(-abs(y-6.)*.064);
                gl_FragColor.rgb*=1.-.102*shade*edge;
                vec3 tint=texture2D(tex0,(vec2(350.,0.)+a+axis*(8.+.79*x)+normal*(6.+38.*clamp(f,0.,1.)))/dim48).rgb;
                tint*=vec3(1.,.997,.989)*(1.-.115*sin(angle));
                float ink=1.-smoothstep(.4,1.9,min(side,abs(h)-abs(y)));
                tint=mix(tint,vec3(.73,.53,.31),.52*ink);
                gl_FragColor.rgb=mix(gl_FragColor.rgb,tint,cover*edge*(1.-smoothstep(.90,1.,u)));
            }
        }
    """)
    register48("bell","""
        // Keep the glass rigid. The rear arm pivots at the shoulder, the nearer
        // forearm follows the wrist and the knees and head remain planted.
        vec2 p=pt48-vec2(380.,0.);
        if(p.x>113. && p.x<398. && p.y>102. && p.y<398.){
            float u=smoothstep(.34,1.17,t48)-.09*smoothstep(1.17,1.51,t48)
                +.043*smoothstep(1.64,2.13,t48)-.953*smoothstep(2.76,3.89,t48);
            float arm=1.-smoothstep(244.,353.,p.x);
            float nearer=smoothstep(229.,252.,p.y)*(1.-smoothstep(282.,300.,p.x));
            float bone=max(arm,nearer);
            float roof=mix(145.,196.,smoothstep(220.,269.,p.x));
            float zone=smoothstep(113.,122.,p.x)*(1.-smoothstep(293.,329.,p.y)*smoothstep(275.,320.,p.x));
            zone*=smoothstep(roof-38.,roof-9.,p.y);
            // Above the rim use full travel, under the rim reveal untouched paper.
            float rise=27.*u*bone*zone;
            vec2 q=p+vec2(3.2*u*bone*zone,rise);
            float bottom=369.+10.*sqrt(max(0.,1.-pow(clamp(abs(p.x-203.)/68.,0.,1.),2.)));
            float area=smoothstep(123.,132.,p.x)*(1.-smoothstep(273.,280.,p.x));
            if(p.y>307.){
                vec2 bg=vec2(p.x+852.,p.y);
                bg.y=p.y+10.+.079*(p.x-150.)+.85*sin(.042*p.x);
                vec3 free=texture2D(tex0,bg/dim48).rgb;
                float reveal=smoothstep(bottom+.7,bottom+2.1,q.y);
                float ground=smoothstep(381.,390.,p.y);
                vec3 glass=texture2D(tex0,(q+vec2(380.,0.))/dim48).rgb;
                float shade=.058*exp(-.037*(p.y-375.)*(p.y-375.));
                vec3 composite=mix(glass,free*(1.-shade),reveal);
                gl_FragColor.rgb=mix(gl_FragColor.rgb,composite,area*(1.-ground)*smoothstep(0.,2.,rise));
            }else{
                gl_FragColor=texture2D(tex0,(q+vec2(380.,0.))/dim48);
            }
        }
    """)
    register48("ears","""
        vec2 p=pt48-vec2(904.,170.);
        vec2 base=vec2(106.,168.);
        if(p.y>54. && p.y<176. && p.x>56. && p.x<200.){
            float u=smoothstep(1.61,2.29,t48)-smoothstep(2.36,2.92,t48);
            float v=smoothstep(2.63,2.98,t48)-smoothstep(3.0,3.38,t48);
            vec2 d=p-base;
            float a=(.158*u-.067*v)*(1.-smoothstep(172.,199.,p.x))*(1.-smoothstep(134.,162.,p.y));
            float c=cos(a),s=sin(a);
            vec2 q=base+mat2(c,s,-s,c)*d;
            gl_FragColor=texture2D(tex0,(q+vec2(904.,170.))/dim48);
        }
    """)
    register48("peek","""
        vec2 p=pt48-vec2(810.,70.);
        if(p.x>128. && p.x<357. && p.y>65. && p.y<301.){
            float u=1.-smoothstep(.12,1.04,t48)+.14*smoothstep(1.33,1.78,t48)-.14*smoothstep(1.9,2.47,t48);
            float shoulder=1.-smoothstep(215.,274.,p.y);
            float tip=1.-smoothstep(242.,286.,p.x);
            float clear=smoothstep(94.,112.,p.y);
            vec2 d=vec2(30.,5.)*(shoulder*tip*clear*u);
            float a=.094*u*tip*clear*shoulder;
            vec2 q=p-vec2(222.,216.)-d;
            q=vec2(222.,216.)+mat2(cos(a),sin(a),-sin(a),cos(a))*q;
            gl_FragColor=texture2D(tex0,(q+vec2(810.,70.))/dim48);
        }
    """)
    register48("lever","""
        // The railworker is the original closed-grip pose. Work in its source
        // pixels: the steel rod rotates around its axle; shoes and bolts stay put.
        vec2 p=(pt48-vec2(250.,7.))/.39-vec2(170.,160.);
        if(p.x>-50. && p.x<780. && p.y>-62. && p.y<860.){
            float u=smoothstep(.16,.655,t48)-.044*smoothstep(.655,.749,t48)+.044*smoothstep(.749,.94,t48);
            float load=.12*smoothstep(.0,.19,t48)-.12*smoothstep(.19,.37,t48);
            float a=.252*u-.018*load;
            vec2 pin=vec2(109.,770.);
            vec2 grip=vec2(276.,476.);
            float c=cos(a),s=sin(a);
            vec2 delta=mat2(c,-s,s,c)*(grip-pin)-(grip-pin);
            vec2 hold=grip+delta;
            // Inverse rotation around the pin. Blend into the translated grip
            // above the shaft and into the fixed pedestal below it.
            vec2 rod=pin+mat2(c,s,-s,c)*(p-pin);
            float wrist=smoothstep(182.,420.,p.y)*(1.-smoothstep(331.,588.,p.x));
            float bend=.133*u+.018*load-.02*smoothstep(.95,1.44,t48);
            vec2 hip=vec2(415.,514.);
            vec2 chest=hip+mat2(cos(bend),sin(bend),-sin(bend),cos(bend))*(p-hip);
            vec2 q=mix(chest,p-delta,wrist);
            float shaft=smoothstep(hold.y+17.,hold.y+59.,p.y)*(1.-smoothstep(247.,362.,p.x));
            q=mix(q,rod,shaft);
            q=mix(q,p,smoothstep(515.,729.,p.y)*(1.-shaft));
            q=mix(q,p,smoothstep(709.,745.,p.y));
            gl_FragColor=texture2D(tex0,((q+vec2(170.,160.))*.39+vec2(250.,7.))/dim48);
        }
    """)
    register48("tug","""
        // Two feet brace against the sand. Lean into the rope before the closeup.
        vec2 p=pt48-vec2(300.,0.);
        if(p.x>188. && p.x<440. && p.y<360.){
            float amount=1.-smoothstep(.14,.92,t48);
            float angle=.057*amount;
            vec2 feet=vec2(241.,341.);
            float c=cos(angle),s=sin(angle);
            vec2 q=feet+mat2(c,s,-s,c)*(p-feet);
            // The taut diagonal runs through the post and into the upper fist.
            float joint=smoothstep(190.,198.,p.x);
            vec2 rope=vec2(p.x,p.y+1.7*amount*joint);
            vec2 body=mix(rope,q,smoothstep(201.,271.,p.x));
            float mask=joint*(1.-smoothstep(312.,346.,p.y))*(1.-smoothstep(388.,422.,p.x));
            gl_FragColor=texture2D(tex0,(mix(p,body,mask)+vec2(300.,0.))/dim48);
        }
    """)
    register48("haul","""
        // Transfer of weight: the adult's closed hands pull down as the smaller
        // hands let go, moving clear of the taut rope.
        vec2 p=pt48;
        if(p.x<1094. && p.y<437.){
            float u=smoothstep(.12,.90,t48);
            float open=smoothstep(.04,.61,t48);
            float load=smoothstep(77.,525.,p.x)*(1.-smoothstep(605.,728.,p.x));
            float adult=1.-smoothstep(231.,329.,p.y)*smoothstep(596.,643.,p.x);
            vec2 q=p;
            q.y-=26.*u*load*adult*(1.-smoothstep(279.,409.,p.y));
            float clear=smoothstep(599.,648.,p.x)*smoothstep(219.,277.,p.y)*(1.-smoothstep(680.,988.,p.x));
            q.x-=14.*open*clear;
            q.y+=5.*open*clear;
            q.y=max(0.,q.y);
            gl_FragColor=texture2D(tex0,q/dim48);
        }
    """)
    register48("bucket","""
        // The near edge of the well occludes the vertical travel of the pail.
        // Sample the full arch, knot and water together, without moving the masonry.
        vec2 p=pt48;
        if(p.x<616. && p.y<378.){
            float u=smoothstep(1.02,2.04,t48);
            float down=70.*(1.-u);
            float sway=4.*sin(3.14159*u);
            float rim=359.-.00073*(p.x-430.)*(p.x-430.);
            float front=1.-smoothstep(rim-3.,rim+1.,p.y);
            float dx=abs(p.x-459.);
            float lip=118.-max(0.,p.y-down-200.)*.172;
            float head=1.-smoothstep(lip-2.,lip+3.,dx);
            float arm=smoothstep(33.,314.,p.x);
            vec2 q=p-vec2(sway,down)*arm;
            q.y=abs(q.y);
            float fore=1.-smoothstep(259.+.28*(p.x-142.)+down*arm,283.+.28*(p.x-142.)+down*arm,p.y);
            float left=mix(fore,1.,smoothstep(265.,344.,p.x));
            float right=mix(1.-smoothstep(571.,577.,p.x),head,smoothstep(237.,268.,q.y)*step(450.,p.x));
            float mask=front*left*right;
            vec4 raised=texture2D(tex0,q/dim48);
            gl_FragColor=mix(gl_FragColor,raised,mask);
        }
    """)

init 33 python:
    def install48():
        global picks48
        pulls37.pop(82,None)
        pg=book_ids[10]
        still=plate_files[plate_ids[pg]]
        final34[pg]=renpy.displayable(still)
        scenes34[pg]=rig48(still,11,"fold",2.7)
        renpy.image("plate "+plate_ids[pg],scenes34[pg])
        picks48=[
            (11,still,"折起画纸","Le pli du papier"),
            (82,final34[book_ids[81]],"举起玻璃罩","Le globe"),
            (181,final34[book_ids[181]],"树后的耳朵","Les oreilles"),
            (211,final34[book_ids[210]],"扳下铁杆","Le levier"),
            (240,art34[315],"把水提上来","Le seau d’eau")]
        waits35[242]=max(waits35[242],5.24)
    install48()
