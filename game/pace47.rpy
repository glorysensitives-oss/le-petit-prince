# Pages remain dismissible. Times are on the normalized page clock, not audio playback rates.
init 32 python:
    levels47={'audio/A47_11.wav': (-54.5, -20.35, 0.0, 0.875, 1.56), 'audio/A47_181.wav': (-45.07, -31.02, 0.0, 0.675, 1.38), 'audio/A47_210.wav': (-48.92, -25.0, 0.0, 0.725, 2.96), 'audio/A47_12.wav': (-35.77, -22.79, 0.0, 0.725, 3.76), 'audio/A47_86.wav': (-51.42, -25.96, 0.0, 1.775, 3.2), 'audio/A47_211.wav': (-38.84, -20.54, 0.0, 0.225, 2.85), 'audio/A47_12s.wav': (-38.32, -22.88, 0.0, 0.875, 4.96), 'audio/A47_86s.wav': (-53.08, -25.96, 0.0, 2.125, 4.22), 'audio/A47_211s.wav': (-38.88, -20.54, 0.0, 0.225, 3.76), 'audio/A47_275s.wav': (-42.45, -17.0, 0.0, 0.325, 3.9)}
    slow47={12,86,211,275}
    def clip47(n,original):
        if not still35() and persistent.pace35=="slow" and n in slow47:
            return "audio/A47_"+str(n)+"s.wav"
        return original
    def wait47():
        # Begin M16 only once the second cough has given way to the desert.
        if book_id!=book_ids[11] or still35() or preferences.get_mute("sfx") or preferences.get_volume("sfx")<=.01:
            return False
        if state10.page!=book_ids[10] and not (state10.page==book_id and book_id in ledger33().heard10):
            return False
        t=time36(12)
        return (state10.page==book_ids[10]) if t is None else t<2.61
    def tail47(i,forward):
        if not forward or still35():return .12
        return {12:.39,86:.31,181:.28,210:.24,211:.33,239:.25,275:.31}.get(i,.12)

    def install47():
        for path,metrics in levels47.items():
            level35[path]=metrics
            action_gain35[path]=1.
        for n in (11,12,86,181,210,211):
            fx10[book_ids[n-1]]="A47_"+str(n)
            pan35[n]=0.
        # Initial lead plus the actual transient. Slow takes preserve the pitch of the source.
        beat35.update({11:1.36,12:1.195,86:2.135,181:2.94,210:1.68,211:.655,239:1.82,275:1.06})
        pan35.update({239:-.13,275:0.})
        action_gain35["audio/A32_W36_04_v01.wav"]=.2818
        for n,g in [(83,.31),(84,.43),(85,.61),(86,.82),(181,.78),(182,.62),(210,.78),(239,.85),(270,.024)]:
            bed_curve36[book_ids[n-1]]=g
        for n,s in [(12,1.42),(78,1.58),(181,1.93),(211,1.74),(239,1.92),(275,2.08)]:
            attack37[tracks11[zones11[book_ids[n-1]]]]=s
        for n,s in [(82,.5),(87,.77),(211,.54),(239,.62)]:
            exit37[book_ids[n-1]]=s

        # Let the two engine beats play against the empty wing before revealing the pilot.
        pg=book_ids[11]
        rest=final34[pg]
        wing=plate_files[plate_ids[pg]]
        stage34[12]=[(0.,(wing,())),(1.56,stage34[12][-1][1])]
        scene=Page35(12,[layers34((wing,())),rest],[0.,1.56],rest,.55)
        scenes34[pg]=scene
        renpy.image("plate "+plate_ids[pg],scene)
        for n,at in [(182,1.38),(238,1.84),(239,2.06),(270,2.08),(273,2.64),(275,1.15)]:
            k=book_ids[n-1]
            view=scenes34[k]
            assert isinstance(view,Page35) and len(view.cuts)==2
            view.cuts=[0.,at]
            stage34[n]=[(0.,stage34[n][0][1]),(at,stage34[n][1][1])]
        for n,sec in {11: 3.4, 12: 5.34, 77: 3.72, 78: 4.61, 79: 3.34, 80: 3.23, 81: 3.96, 82: 4.85, 83: 5.34, 84: 3.04, 85: 4.41, 86: 5.78, 87: 3.55, 180: 4.11, 181: 4.53, 182: 3.36, 210: 5.05, 211: 4.58, 238: 4.92, 239: 4.68, 270: 5.97, 271: 4.87, 272: 6.38, 273: 5.54, 274: 4.87, 275: 5.92}.items():
            waits35[n]=max(waits35.get(n,0.),sec)
    install47()
