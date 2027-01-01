# Analyze imported PCM files once outside Ren'Py. Never rewrite source audio.
init 19 python:
    import math as math35
    level35={'score/W15_M1_demo_v01.wav': (-35.78, -19.81, 0.8, 34.95, 42.8), 'audio/FX_paper.wav': (-29.52, -19.53, 0.075, 0.4, 0.85), 'audio/FX_pencil.wav': (-32.78, -21.0, 0.075, 0.425, 1.3), 'audio/A31_W12_01_v01.wav': (-48.22, -9.0, 0.45, 0.5, 0.55), 'audio/A32_W39_01_v01.wav': (-19.93, -5.68, 0.05, 8.9, 18.675), 'audio/A25_U01_01_M16_v01.wav': (-28.55, -15.53, 0.075, 19.125, 36.25), 'audio/A32_W33_01_v01.wav': (-28.65, -9.0, 0.5, 0.6, 0.7), 'audio/A32_W37_01_v01.wav': (-32.21, -21.4, 0.0, 30.1, 32.0), 'audio/A32_W33_02_v01.wav': (-26.68, -9.0, 0.825, 1.2, 1.25), 'score/M2_window_v01.wav': (-35.26, -21.52, 0.175, 34.1, 58.8), 'audio/A32_W33_03_v01.wav': (-51.15, -9.0, 0.175, 0.175, 0.225), 'audio/A25_U01_02_M17_v01.wav': (-35.73, -13.94, 0.175, 0.35, 22.3), 'audio/A32_W33_04_v01.wav': (-39.11, -9.0, 0.3, 0.325, 0.65), 'audio/A32_W33_05_v01.wav': (-35.88, -9.0, 0.175, 0.225, 0.4), 'audio/A31_W13_01_v01.wav': (-32.77, -13.15, 5.25, 6.875, 29.75), 'audio/A31_W14_01_v01.wav': (-20.29, -3.74, 0.55, 7.125, 36.125), 'audio/FX_tap.wav': (-43.22, -20.0, 0.05, 0.05, 0.125), 'audio/A31_W12_02_v01.wav': (-50.44, -9.0, 1.0, 1.05, 1.075), 'audio/A31_U01_03_M18_v01.wav': (-35.13, -16.39, 0.65, 5.2, 41.4), 'audio/A32_W37_02_v01.wav': (-32.8, -20.81, 0.0, 20.2, 30.0), 'audio/A32_W34_01_v01.wav': (-43.27, -9.0, 0.9, 0.9, 0.925), 'audio/A32_W34_02_v01.wav': (-42.1, -9.0, 0.9, 1.025, 1.05), 'audio/A31_W14_02_v01.wav': (-19.18, -3.74, 0.325, 25.05, 26.65), 'audio/A31_W13_02_v01.wav': (-31.08, -13.15, 0.0, 3.4, 28.0), 'audio/A31_W12_03_v01.wav': (-36.86, -9.0, 0.75, 0.95, 1.375), 'audio/A32_W39_02_v01.wav': (-21.23, -5.68, 0.125, 2.475, 35.925), 'audio/A31_W14_03_v01.wav': (-17.58, -5.96, 0.75, 11.225, 29.45), 'audio/FX_lay.wav': (-36.1, -20.0, 0.075, 0.075, 0.2), 'audio/A25_U02_03_M21_v01.wav': (-28.68, -16.17, 1.35, 19.275, 31.175), 'trial25/M11B_glass_v01.wav': (-31.37, -17.13, 0.575, 26.675, 37.2), 'audio/S03B_glass_v01.wav': (-61.68, -24.76, 0.675, 1.075, 1.1), 'audio/A32_W39_03_v01.wav': (-21.08, -5.68, 1.175, 42.9, 47.025), 'audio/A32_W37_03_v01.wav': (-33.36, -21.07, 0.0, 2.225, 29.0), 'score/M4_rules_v01.wav': (-33.7, -25.16, 0.05, 33.575, 49.425), 'audio/A31_W12_04_v01.wav': (-63.78, -9.0, 0.375, 1.175, 1.2), 'audio/A31_U03_02_M23_v01.wav': (-36.71, -16.29, 0.175, 0.625, 30.625), 'audio/A32_W34_03_v01.wav': (-32.2, -9.0, 0.325, 0.425, 0.55), 'audio/A32_W39_04_v01.wav': (-18.95, -8.8, 0.3, 17.275, 22.3), 'audio/A32_W37_04_v01.wav': (-33.93, -20.78, 0.0, 2.55, 31.0), 'audio/FX_cork.wav': (-37.73, -19.0, 0.075, 0.075, 1.025), 'audio/A30_W07_01_v01.wav': (-31.13, -18.0, 0.35, 0.55, 0.6), 'audio/A25_U03_03_M24_v01.wav': (-30.85, -8.83, 3.125, 22.825, 28.2), 'audio/A32_W34_04_v01.wav': (-59.0, -9.0, 0.725, 0.75, 0.775), 'audio/A25_F05_05_v02.wav': (-53.17, -17.0, 0.1, 0.1, 0.975), 'score/M07_minute.wav': (-33.01, -19.22, 0.025, 18.9, 29.025), 'audio/A32_W38_01_v01.wav': (-31.91, -14.07, 0.0, 29.6, 30.0), 'audio/A32_W34_05_v01.wav': (-47.48, -9.0, 0.4, 0.975, 1.025), 'audio/A32_W39_05_v01.wav': (-38.21, -5.68, 6.45, 6.65, 7.375), 'audio/FX_wick.wav': (-34.49, -21.0, 0.05, 0.1, 0.175), 'audio/A25_U04_01_M25_v01.wav': (-30.25, -15.88, 1.15, 2.175, 38.575), 'audio/A32_W37_05_v01.wav': (-33.1, -21.19, 0.0, 28.3, 34.0), 'audio/A32_W35_01_v01.wav': (-52.62, -9.0, 0.5, 0.5, 0.55), 'audio/A32_W35_02_v01.wav': (-46.15, -9.0, 0.25, 0.25, 0.3), 'audio/A25_U04_02_M26_v01.wav': (-29.82, -15.02, 1.125, 23.1, 39.875), 'audio/A32_W38_02_v01.wav': (-33.05, -18.05, 0.0, 9.725, 36.0), 'audio/A32_W40_01_v01.wav': (-19.66, -8.53, 1.125, 5.125, 31.525), 'audio/A32_W35_03_v01.wav': (-25.43, -12.0, 0.025, 1.225, 1.55), 'audio/A25_H02_03_v02.wav': (-43.06, -28.84, 0.0, 7.0, 31.0), 'audio/A25_U04_03_M27_v01.wav': (-37.86, -18.58, 0.3, 1.3, 4.05), 'audio/A32_W35_04_v01.wav': (-55.66, -9.0, 0.375, 0.375, 0.4), 'audio/A31_W15_01_v01.wav': (-19.1, -5.93, 0.625, 19.275, 41.275), 'audio/A31_W13_03_v01.wav': (-31.31, -19.53, 0.0, 6.475, 33.0), 'season017/A25_U05_01_M28_v01.wav': (-30.59, -14.97, 1.375, 38.25, 41.925), 'audio/A25_F06_02_v01.wav': (-44.18, -19.0, 0.175, 0.625, 0.925), 'season017/A25_U05_02_M29_v01.wav': (-30.21, -13.8, 1.275, 28.4, 36.05), 'audio/A25_F06_03_v01.wav': (-43.0, -18.0, 0.475, 0.8, 1.15), 'audio/A32_W38_03_v01.wav': (-34.26, -20.84, 0.0, 31.175, 32.0), 'audio/A25_F06_04_S05B_v01.wav': (-36.3, -21.0, 0.2, 0.8, 1.075), 'season017/A25_U05_03_M30_v01.wav': (-28.91, -15.47, 0.725, 28.25, 37.425), 'audio/A32_W35_05_v01.wav': (-36.37, -12.0, 0.225, 0.6, 1.825), 'audio/A25_F06_05_v01.wav': (-45.79, -18.0, 0.425, 0.85, 0.925), 'audio/A25_F06_06_v01.wav': (-32.16, -21.0, 0.075, 0.325, 1.225), 'audio/A32_W40_03_v01.wav': (-21.32, -5.68, 1.875, 16.6, 29.175), 'audio/AMB_air.wav': (-37.61, -24.93, 0.0, 28.7, 38.0), 'trial25/M14B_crossing_v01.wav': (-28.63, -14.97, 0.5, 26.925, 35.075), 'audio/A25_F07_01_v01.wav': (-49.07, -16.0, 0.225, 0.275, 0.325), 'audio/A25_F07_03_v01.wav': (-32.69, -19.0, 0.075, 1.1, 2.325), 'audio/A26_joint.wav': (-26.93, -14.0, 0.075, 1.1, 3.075), 'audio/A32_W40_04_v01.wav': (-23.92, -5.68, 1.0, 1.025, 12.55), 'audio/A32_W38_04_v01.wav': (-33.08, -21.55, 0.0, 7.175, 28.0), 'audio/A32_W36_01_v01.wav': (-38.7, -9.0, 0.175, 0.175, 0.25), 'audio/A32_W36_02_v01.wav': (-34.8, -9.0, 0.275, 1.025, 1.1), 'audio/A25_F07_06_v01.wav': (-43.32, -21.0, 0.075, 0.575, 1.3), 'audio/A25_U06_01_M31_v01.wav': (-29.78, -17.3, 0.25, 6.525, 32.525), 'audio/FX_box.wav': (-31.42, -19.0, 0.125, 0.225, 0.575), 'audio/A32_W36_03_v01.wav': (-33.66, -9.0, 0.45, 0.625, 0.675), 'audio/A25_F08_01_v01.wav': (-76.95, -18.0, 0.075, 0.075, 0.1), 'audio/A25_U06_02_M32_v01.wav': (-30.0, -12.79, 0.05, 9.55, 41.85), 'audio/A25_F08_02_v01.wav': (-55.41, -18.0, 0.1, 0.1, 1.025), 'audio/A25_F08_03_v01.wav': (-53.47, -18.0, 0.875, 0.9, 2.825), 'audio/A30_W07_02_v01.wav': (-35.39, -12.0, 0.5, 0.5, 0.725), 'audio/A32_W40_05_v01.wav': (-19.21, -9.62, 1.1, 11.7, 21.95), 'audio/A25_F08_04_v01.wav': (-36.18, -18.0, 0.8, 0.975, 1.3), 'audio/A32_W38_05_v01.wav': (-33.86, -18.22, 0.0, 31.625, 35.0), 'audio/A25_U06_03_M33_v01.wav': (-33.79, -9.6, 0.875, 0.975, 31.0), 'audio/A32_W36_04_v01.wav': (-29.43, -9.0, 0.375, 0.75, 0.825), 'audio/FX_rope.wav': (-31.29, -19.0, 0.15, 0.675, 1.875), 'audio/FX_water.wav': (-34.45, -19.0, 0.05, 0.175, 1.225), 'audio/A25_F08_05_v01.wav': (-35.47, -18.0, 0.45, 0.825, 1.025), 'audio/A31_W15_02_v01.wav': (-21.33, -3.74, 0.95, 10.15, 31.625), 'audio/A31_W12_05_v01.wav': (-44.93, -9.0, 0.25, 0.55, 0.625), 'audio/A25_F08_06_v01.wav': (-51.26, -18.0, 0.175, 1.3, 2.625), 'audio/A30_W07_03_v01.wav': (-41.02, -19.0, 0.45, 0.7, 1.15), 'audio/A32_W36_05_v01.wav': (-34.06, -9.0, 0.2, 0.35, 0.525), 'score/M06_wall.wav': (-35.87, -20.85, 0.3, 17.4, 26.9), 'audio/A31_W13_04_v01.wav': (-32.03, -13.15, 0.3, 33.75, 34.8), 'audio/A31_W15_03_v01.wav': (-34.61, -3.74, 0.0, 0.05, 9.575), 'audio/A31_W12_06_v01.wav': (-56.9, -9.0, 0.3, 0.3, 0.4), 'audio/A30_W07_04_v01.wav': (-29.79, -17.0, 0.2, 0.525, 0.925)}
    music_gain35={}
    action_gain35={}
    scale_bed35={}
    def gains35():
        for f,(near,peak,on,accent,off) in level35.items():
            if f in tracks11.values():
                gain=scores311.get(f,.70 if "A25_U06_03" in f else 1.)
                # Use high-activity windows, not the file duration. Keep the opening unchanged.
                if "M1_demo" not in f:
                    target=-32.7
                    if "M06_wall" in f or "W40_05" in f:target=-34.
                    wanted=10**((target-near)/20)
                    gain=min(10**((-13.7-peak)/20),max(.64*gain,min(1.22*gain,wanted)))
                music_gain35[f]=round(gain,4)
            elif f[6:-4] in fx10.values():
                old=gains25.get(f,1.)
                action_gain35[f]=round(min(old,10**((-15.8-peak)/20)),4)
            else:
                k=f[6:-4]
                prev=beds311.get(k,.50 if k=="A25_H02_03_v02" else 1.)
                scale_bed35[k]=round(max(.72*prev,min(1.37*prev,10**((-44.-near)/20))),4)
    # Give long pauses a continuous, quiet space. Keep the silent turns of the story.
    for lo35,hi35,ref35 in [(193,193,194),(232,236,266),(237,237,238)]:
        for pg35 in book_ids[lo35-1:hi35]:
            amb10[pg35]=(amb10[book_ids[ref35-1]][0],.44)
            song35=tracks11.get(zones11.get(pg35))
            if song35:scores311.setdefault(song35,1.)
    gains35()
    # Time of visible contact, in nominal seconds. Offset by the sound's measured accent.
    beat35={14:1.08,23:1.24,66:.87,194:1.78,196:.93,199:1.38,216:.36,235:1.58,240:1.35,242:1.27,258:.79}
    pan35={13:.07,14:-.14,17:-.15,23:.16,37:-.18,100:-.08,125:.08,157:.13,166:-.13,
           194:-.14,196:.31,199:.13,211:-.13,212:-.13,214:.26,216:.21,217:.12,218:-.12,
           232:-.08,236:.07,239:-.13,240:-.16,242:-.23,253:.13,258:.10,275:-.11}
    class Accent35(renpy.python.NoRollback):
        page=None
        due=until=0
        pan_due=0
        pan_end=0
        lowered=False
    accent35=Accent35()
    def stop_accent35():
        a=accent35
        if a.lowered and not score11.hold and score11.zone:
            renpy.music.set_volume(1,delay=.39,channel="score11")
        a.page=None
        a.lowered=False
        a.pan_due=0
        renpy.music.set_pan(0.,0,channel="hit10")
    def fire35(f):
        n=book_ids.index(book_id)+1
        f=clip47(n,f)
        near,peak,on,accent,off=level35[f]
        slow=scale35()
        lead=0 if still35() else max(0.,beat35.get(n,accent/slow)*slow-accent)
        if n in (12,86) and not still35():
            lead={12:.47,86:.36}[n]*slow
        a=accent35
        a.page=book_id
        a.due=clock11.monotonic()+lead+max(0.,on-.14)
        a.until=a.due+max(.43,off-on+.28)
        pan=pan35.get(n,0.)
        renpy.music.set_pan(pan,0,channel="hit10")
        if n==210 and not still35():
            a.pan_due=clock11.monotonic()+lead+.28
            a.pan_end=.38
        if n in (191,194,214,252,257) and not still35():
            a.pan_due=clock11.monotonic()+lead+.09
            a.pan_end={191:-.28,194:.21,214:-.29,252:-.52,257:.07}[n]
        seq=["<silence %.3f>"%lead,f] if lead>.015 else f
        renpy.music.play(seq,channel="hit10",relative_volume=action_gain35.get(f,gains25.get(f,1.)),loop=False,fadein=.005,fadeout=0)
    def accent_tick35():
        a=accent35
        if not a.page:return
        if (book_id!=a.page or main_menu or renpy.is_skipping() or renpy.in_rollback()
            or renpy.get_screen("study_card") or renpy.get_screen("book_index") or renpy.get_screen("game_menu") or renpy.get_screen("book_last")):
            renpy.music.stop(channel="hit10",fadeout=.05)
            stop_accent35()
            return
        now=clock11.monotonic()
        if a.pan_due and now>=a.pan_due:
            a.pan_due=0
            renpy.music.set_pan(a.pan_end,(1.03 if book_id==book_ids[256] else 2.68 if book_id==book_ids[251] else 1.96 if book_id in (book_ids[190],book_ids[209]) else .73)*scale35(),channel="hit10")
        if now>=a.until:
            stop_accent35()
            return
        if now>=a.due and not a.lowered and score11.zone and not score11.hold and not preferences.get_mute("sfx") and preferences.get_volume("sfx")>.01:
            depth65=.49 if book_id in (book_ids[93],book_ids[136]) else .64
            renpy.music.set_volume(depth65,delay=.105,channel="score11")
            a.lowered=True
    config.periodic_callbacks.append(accent_tick35)
