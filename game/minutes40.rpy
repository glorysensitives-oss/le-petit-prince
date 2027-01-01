# XXII to XXIV. The glass, the droplet and the stars catch the light once.
init 25 python:
    picks40=[
        (211,218,"XXII",art34[264],"贴着车窗的孩子","Le nez contre la vitre"),
        (219,225,"XXIII",art34[284],"通向泉水的小路","Le chemin de la source"),
        (226,238,"XXIV","season017/A25_V26_03_v01.png","星光下的脚步","Sous les étoiles")]

    renpy.register_shader("pp40.paper",glsl=100,variables="""
        varying vec2 v_tex_coord;
        uniform vec2 u_moment40;
    """,fragment_300="""
        vec2 p40=v_tex_coord*vec2(1280.,720.);
        float t40=u_moment40.x;
        float n40=u_moment40.y;
        if(n40<212.){
            float a40=smoothstep(.27,.55,t40)*(1.-smoothstep(1.49,1.98,t40));
            float frame40=smoothstep(1059.,1064.,p40.x)*(1.-smoothstep(1134.,1139.,p40.x))*(1.-smoothstep(161.,170.,p40.y));
            float z40=abs(fract((p40.x-394.*t40-.10*p40.y)/155.)-.5);
            float lit40=(1.-smoothstep(.19,.32,z40))*smoothstep(14.,22.,p40.y)*(1.-smoothstep(115.,130.,p40.y));
            vec3 paint40=mix(vec3(.51,.58,.60),vec3(1.,.85,.54),lit40);
            gl_FragColor.rgb=mix(gl_FragColor.rgb,paint40,.68*a40*frame40);
            float desk40=1.-smoothstep(0.,1.,length((p40-vec2(1038.,292.))/vec2(180.,63.)));
            gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.,.85,.55),.34*a40*desk40*(.5+.5*cos(15.97*t40)));
        }else if(n40<230.){
            float d40=length(p40-vec2(738.+4.*t40,273.+13.*t40));
            float a40=smoothstep(.41,.83,t40)*(1.-smoothstep(1.45,1.98,t40));
            gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.,1.,.99),a40*(1.-smoothstep(1.,5.,d40)));
        }else{
            float a40=smoothstep(1.79,2.47,t40)*(1.-smoothstep(2.55,3.79,t40));
            float b40=smoothstep(2.59,3.03,t40)*(1.-smoothstep(3.1,4.32,t40));
            vec2 q40=abs(p40-vec2(933.,61.));
            vec2 r40=abs(p40-vec2(420.,132.));
            float s40=a40*(1.-smoothstep(0.,16.,q40.x+q40.y+q40.x*q40.y));
            s40+=b40*(1.-smoothstep(0.,10.,r40.x+r40.y+r40.x*r40.y));
            gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.98,.69,.21),s40*.87);
        }
    """)
    class Glance40:
        def __init__(self,n): self.n=n
        def __call__(self,tr,st,at):
            t=time36(self.n)
            if self.n==211 and t is not None:t=max(0.,(t-.49)/1.17)
            tr.u_moment40=(8. if t is None else t,float(self.n))
            if t is None:return .10 if hold31.page!=book_ids[self.n-1] and not still35() else None
            return .033 if t<(4.36 if self.n==232 else 2.03) else None

    def install40():
        # Reuse the previous page clock and keep its direct-entry and skip behaviour.
        def v25(k):return "plates/A25_V25_%02d_v01.png"%k
        shots={
            211:(0.,[(0.,stage34[211][0][1])]),
            220:(.19,[(0.,(282,())),(1.26,(v25(2),()))]),
            223:(.32,[(0.,(v25(4),())),(1.42,(284,()))]),
            224:(.55,[(0.,(285,())),(1.92,(v25(5),()))]),
            225:(0.,[(0.,(v25(6),()))]),
            232:(.46,[(0.,(291,())),(1.27,("season017/A25_V26_04_v01.png",()))])}
        for n,(soft,seq) in shots.items():
            pg=book_ids[n-1]
            parts=[layers34(frame) for sec,frame in seq]
            rest=parts[-1]
            scene=Page35(n,parts,[sec for sec,frame in seq],rest,soft) if len(parts)>1 else rest
            if n==211:
                pose=Composite((1280,720),(250,7),Transform(art34[253],zoom=.39))
                gripped=Composite((1280,720),(0,0),art34[271],(0,0),rig48(pose,n,"lever",1.55))
                scene=Page35(n,[rest,gripped],[0.,.128],rest,0.)
            if n in (211,225,232):
                scene=Transform(scene,mesh=True,shader="pp40.paper",function=Glance40(n),u_moment40=(8.,float(n)))
            stage34[n]=seq
            final34[pg]=rest
            scenes34[pg]=scene
            tag="minutes40p"+str(n)
            bg=seq[-1][1][0]
            plate_files[tag]=art34.get(bg,bg)
            plate_ids[pg]=tag
            roster14.pop(pg,None)
            renpy.image("plate "+tag,scene)
        durations=[.36,.13,.12,.10,.12,.21,.34,.44, .18,.16,.26,.18,.31,.42,.63, .49,.21,.28,.23,.32,.48,.53,.69,.33,.52,.43,.69,.81,.46]
        for n,fade in enumerate(durations,211):
            before,pg=book_ids[n-2:n]
            pair=plate_ids[before],plate_ids[pg]
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=fade
        for n,level in [(216,.85),(217,.54),(218,.27),(232,.81),(233,.48),(234,.22),(235,.37),(236,.51),(237,.73),(238,.43)]:
            bed_curve36[book_ids[n-1]]=level
        for n,seconds in [(211,.43),(216,1.19),(219,1.32),(231,1.93),(236,1.52)]:
            attack37[tracks11[zones11[book_ids[n-1]]]]=seconds
        exit37.update({book_ids[n-1]:v for n,v in [(216,.31),(219,.29),(225,.37),(236,.93),(239,.63)]})
        beat35.update({211:.36,218:1.36,219:.34,223:1.45,225:1.19,231:.91,232:1.11,234:.78,236:1.38})
        pan35.update({211:-.35,216:.29,217:.19,218:-.31,219:-.45,223:.24,225:.16,231:-.49,234:-.12,236:-.17})
        waits35.update({211:2.62,214:1.91,216:2.76,217:2.24,218:3.06,219:1.91,220:2.38,222:2.15,223:2.87,224:3.85,225:2.83,226:2.28,230:2.32,231:2.94,232:4.56,233:3.24,234:2.67,235:3.34,236:3.42,237:3.96,238:3.58})
    install40()
