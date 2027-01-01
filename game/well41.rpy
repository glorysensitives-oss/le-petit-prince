# The well. The same clock drives the drawing, the sound and automatic reading.
init 26 python:
    picks41=[
        (239,241,art34[312],"井醒了","Le puits se réveille"),
        (242,244,"a31/A30_W06_02_v01.png","水的滋味","Le goût de l’eau"),
        (245,247,"plates/A25_V27_05_v01.png","还欠一幅画","Le dessin promis"),
        (248,252,"a311/A31_W10_05_v01.png","明天傍晚","Demain soir")]
    # Follow the wood grain around the axle and move the two rope runs in opposite directions.
    # Sampling stays inside the wooden face. The axle, bracket and outer rim stay fixed.
    renpy.register_shader("pp41.pulley",glsl=100,variables="""
        uniform sampler2D tex0;
        uniform float u_pull41;
        varying vec2 v_tex_coord;
    """,fragment_300="""
        vec2 size41=vec2(1280.,720.);
        vec2 p41=v_tex_coord*size41;
        vec2 d41=p41-vec2(439.,193.);
        float a41=u_pull41*.395;
        float c41=cos(a41), s41=sin(a41);
        float band41=smoothstep(465.,482.,p41.x)*(1.-smoothstep(512.,525.,p41.x));
        band41*=smoothstep(138.,154.,p41.y)*(1.-smoothstep(204.,230.,p41.y));
        vec2 spin41=mat2(c41,s41,-s41,c41)*d41-d41;
        float left41=(1.-smoothstep(6.,11.,abs(p41.x-369.)))*smoothstep(266.,298.,p41.y);
        float right41=(1.-smoothstep(6.,11.,abs(p41.x-549.)))*smoothstep(238.,279.,p41.y);
        float travel41=(right41-left41)*(1.-smoothstep(357.,402.,p41.y));
        vec2 delta41=band41*spin41+vec2(0.,32.*travel41*u_pull41);
        gl_FragColor=texture2D(tex0,(p41+delta41)/size41);
    """)
    # The two reflections are confined to the water, below the wooden rim.
    renpy.register_shader("pp41.sky",glsl=100,variables="""
        uniform vec2 u_sky41;
        varying vec2 v_tex_coord;
    """,fragment_300="""
        vec2 p41=v_tex_coord*vec2(1280.,720.);
        float t41=u_sky41.x;
        bool rest41=u_sky41.y>0.;
        vec2 d41=p41-(rest41?vec2(330.,195.):vec2(458.,199.));
        float pool41=1.-smoothstep(.71,1.,length(d41/vec2(94.,14.)));
        float k41=rest41?t41-2.24:t41-1.09;
        float w41=sin(.059*d41.x-7.*k41)+.51*sin(.15*d41.x+9.*k41);
        float h41=d41.y-3.8*w41*exp(-1.35*max(0.,k41));
        float line41=1.-smoothstep(.4,2.45,abs(h41));
        float next41=1.-smoothstep(.25,1.6,abs(h41-5.));
        float glint41=1.-smoothstep(2.,38.,abs(d41.x+62.-78.*k41));
        float envelope41=smoothstep(0.,.19,k41)*(1.-smoothstep(.72,1.88,k41));
        gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.,.993,.901),pool41*envelope41*glint41*(.95*line41+.63*next41));
    """)
    class Turn41:
        def __call__(self,tr,st,at):
            t=time36(240)
            u=1. if t is None else min(1.,max(0.,(t-1.03)/.87))
            tr.u_pull41=1.-u*u*(3.-2.*u)
            if t is None:return .09 if not still35() and hold31.page!=book_ids[239] else None
            return .025 if u<1. else None
    class Sky41:
        def __init__(self,rest):self.rest=rest
        def __call__(self,tr,st,at):
            t=time36(242)
            tr.u_sky41=(8. if t is None else t,float(self.rest))
            if t is None:return .09 if not still35() and hold31.page!=book_ids[241] else None
            return .032 if t<4.15 else None

    def install41():
        def v(k):return "plates/A25_V27_%02d_v01.png"%k
        def still(n):return plate_files[plate_ids[book_ids[n-1]]]
        cuts={
            239:(.25,[(0.,v(2)),(1.48,311)]),
            240:(.10,[(0.,312),(.96,313)]),
            242:(.18,[(0.,314),(1.08,315),(2.19,"plates/EX02-074.png")]),
            243:(.16,[(0.,"a31/A30_W06_03_v01.png"),(1.43,still(243))]),
            249:(.69,[(0.,41),(1.64,still(249))])}
        for n,(soft,views) in cuts.items():
            pg=book_ids[n-1]
            seq=[(sec,(key,())) for sec,key in views]
            parts=[layers34(frame) for sec,frame in seq]
            rest=parts[-1]
            if n==240:
                parts[0]=rig48(parts[0],240,"tug",1.02)
                parts[1]=Transform(parts[1],mesh=True,shader="pp41.pulley",function=Turn41(),u_pull41=0.)
            if n==242:
                for j in (1,2):
                    parts[j]=Transform(parts[j],mesh=True,shader="pp41.sky",function=Sky41(j==2),u_sky41=(8.,0.))
                parts[0]=rig48(parts[0],n,"haul",1.22)
                parts[1]=rig48(parts[1],n,"bucket",2.36)
            scene=Page35(n,parts,[sec for sec,frame in seq],rest,soft)
            stage34[n]=seq
            final34[pg]=rest
            scenes34[pg]=scene
            # Preserve the existing ring and wake cue on the bucket at 2.29 s and 2.88 s.
            tag=plate_ids[pg] if n==242 else "well41p"+str(n)
            bg=views[-1][1]
            plate_files[tag]=art34.get(bg,bg)
            plate_ids[pg]=tag
            roster14.pop(pg,None)
            renpy.image("plate "+tag,scene)
        fades=[.61,.18,.39,.20,.36,.49,.38,.27,.28,.55,.61,.55,.39,.68,.72]
        for n,fade in enumerate(fades,239):
            before,pg=book_ids[n-2:n]
            pair=plate_ids[before],plate_ids[pg]
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=fade
        well="A25_H04_04_v02"
        beds311[well]=.68
        scale_bed35[well]=.68
        for n,level in enumerate([.95,.42,1.,.48,.29,.57],239):
            pg=book_ids[n-1]
            amb10[pg]=(well,1.06)
            bed_curve36[pg]=level
            scores311.setdefault(tracks11[zones11[pg]],1.)
        attack37.update({tracks11[zones11[book_ids[238]]]:1.95,tracks11[zones11[book_ids[244]]]:1.62})
        exit37.update({book_ids[238]:.74,book_ids[244]:.93,book_ids[251]:.47})
        beat35.update({239:1.02,240:1.40,242:2.34,244:.94,247:.81,252:1.69})
        pan35.update({239:-.14,240:-.29,242:-.33,244:-.16,247:.12,252:-.10})
        waits35.update({239:2.85,240:3.19,241:2.64,242:4.65,243:3.12,244:3.05,245:2.21,246:2.83,247:2.72,248:3.05,249:3.83,250:2.98,251:3.14,252:4.24})
    install41()
