define fx10 = {'ch01_s01_p001': 'FX_paper', 'ch01_s01_p003': 'FX_pencil', 'ch01_s02_p002': 'FX_paper', 'ch02_s02_p003': 'FX_pencil', 'ch03_s01_p001': 'FX_tap', 'ch04_s01_p001': 'FX_paper', 'ch05_s02_p004': 'FX_pencil', 'ch07_s01_p001': 'FX_tap', 'ch07_s02_p004': 'FX_lay', 'ch10_s02_p003': 'FX_paper', 'ch12_s01_p002': 'FX_cork', 'ch14_s01_p003': 'FX_wick', 'ch14_s02_p005': 'FX_wick', 'ch15_s01_p001': 'FX_paper', 'ch22_s01_p001': 'FX_rail', 'ch22_s01_p004': 'FX_rail', 'ch23_s01_p001': 'FX_box', 'ch24_s02_p001': 'FX_lay', 'ch25_s01_p002': 'FX_rope', 'ch25_s01_p004': 'FX_water', 'ch25_s02_p003': 'FX_pencil'}
define amb10 = {'ch02_s01_p001': ('AMB_wind', 1.8), 'ch02_s01_p002': ('AMB_wind', 0.25), 'ch03_s02_p004': ('AMB_wind', 1.8), 'ch03_s02_p005': ('AMB_wind', 1.8), 'ch09_s01_p001': ('AMB_air', 1.8), 'ch17_s01_p002': ('AMB_wind', 1.8), 'ch17_s01_p003': ('AMB_wind', 1.8), 'ch17_s01_p004': ('AMB_wind', 1.8), 'ch17_s01_p005': ('AMB_wind', 1.8), 'ch18_s02_p001': ('AMB_air', 1.8), 'ch18_s02_p002': ('AMB_air', 1.8), 'ch18_s02_p003': ('AMB_air', 1.8), 'ch19_s01_p001': ('AMB_air', 0.25), 'ch19_s01_p002': ('AMB_air', 0.25), 'ch21_s02_p001': ('AMB_air', 1.8), 'ch21_s02_p002': ('AMB_air', 1.8), 'ch21_s02_p003': ('AMB_air', 1.8), 'ch21_s02_p004': ('AMB_air', 1.8), 'ch21_s04_p007': ('AMB_air', 1.8), 'ch24_s02_p002': ('AMB_air', 1.8), 'ch24_s02_p003': ('AMB_air', 1.8), 'ch24_s02_p004': ('AMB_air', 1.8), 'ch26_s01_p001': ('AMB_air', 0.55), 'ch26_s01_p002': ('AMB_air', 0.55), 'ch26_s01_p003': ('AMB_air', 0.55), 'ch26_s01_p004': ('AMB_air', 0.55)}
default persistent.ambience19 = 100
default persistent.heard10 = set()
init python:
    renpy.music.register_channel("bed10",mixer="sfx",loop=True,stop_on_mute=False)
    renpy.music.register_channel("hit10",mixer="sfx",loop=False,stop_on_mute=False)
    class Audio10(renpy.python.NoRollback):
        page = None
        bed = None
        duck = False
        gain = None
        fade = 0
    state10 = Audio10()

    def reset10():
        stop_accent35()
        state10.wait65=None
        state10.page = None
        state10.bed = None
        for ch in ("hit10","bed10"):
            renpy.music.stop(channel=ch,fadeout=0)

    def new10():
        reset10()
        ledger33().heard10 = set()
        state10.page = "begin"

    breathing66={book_ids[n-1] for n in (86,191,237,242,243,268)}
    # Reprise the same air as the farewell and the walk. Silence begins
    # *inside* the page at the pilot's reply, not at the next page turn.
    air66 = {
        "leaf06_73_6":("AMB_air",.53), "leaf06_73_7":("AMB_air",.42),
        "leaf06_74_1":("AMB_air",.32),
        "leaf06_226_1":("A31_W13_04_v01",.52), "leaf06_226_2":("A31_W13_04_v01",.46),
        "leaf06_227_1":("A31_W13_04_v01",.41), "leaf06_227_2":("A31_W13_04_v01",.34),
        "leaf06_227_3":("A31_W13_04_v01",.26)}
    def apply_ambience19():
        # The sfx mixer already applies master volume and mute to both channels.
        s = state10
        gain = min(100, max(0, persistent.ambience19)) / 100.0 * (.32 if s.duck else 1.0)
        if leaf06 in air66:gain *= air66[leaf06][1]
        if s.bed:gain *= scale_bed35.get(s.bed,beds311.get(s.bed,1.))
        if book_id in book_ids[231:236]:gain *= .64
        # Give two quiet exchanges room without changing either user slider.
        if leaf06 in ("leaf06_83_3","leaf06_83_4","leaf06_185_5"):gain *= .73
        # Air recedes through the farewell, then returns on the next utterance.
        if leaf06 in ("leaf06_86_2","leaf06_191_2","leaf06_237_2","leaf06_242_3","leaf06_243_3"):
            gain *= .61
        if leaf06 in ("leaf06_268_2","leaf06_268_4","leaf06_268_6","leaf06_268_9"):
            gain *= .42
        if book_id in bed_curve36: gain *= bed_curve36[book_id]
        if air26 and book_id in book_ids[203:209]:gain *= .16
        # A loaded/rolled-back music context can have its own saved target.
        import renpy.audio.audio as channels19
        restored = channels19.get_channel("bed10").get_context().secondary_volume
        if gain != s.gain or restored != gain:
            renpy.music.set_volume(gain, delay=(2.12*scale35() if book_id==book_ids[269] and not still35() and not s.duck else 1.5 if air26 and book_id==book_ids[209] else .82 if not s.duck and not still35() and (book_id in breathing66 or leaf06 in air66) else .16) if s.gain is not None and s.gain != gain and renpy.music.get_playing("bed10") else 0, channel="bed10")
            s.gain = gain

    def sound10():
        s = state10
        if main_menu or renpy.get_screen("book_last"):
            if s.page: reset10()
            return
        if not book_id or not renpy.get_screen("say"): return
        skip = renpy.is_skipping()
        card = bool(renpy.get_screen("study_card"))
        k, fade = amb10.get(book_id,(None,0))
        if leaf06 in air66:k,fade=air66[leaf06][0],.68
        if skip: k = None
        # Reconcile a restored music context when going back inside one bed.
        back = (k and k == s.bed and s.page != book_id and s.page in book_ids
                and book_ids.index(s.page) > book_ids.index(book_id))
        # Rollback restores channel state independently of the NoRollback cache.
        # Cancel a resurrected loop at a silent destination, never a normal fade.
        rewound = (renpy.in_rollback() or (s.page in book_ids and
                   book_ids.index(s.page) > book_ids.index(book_id)))
        if not k and rewound:
            renpy.music.stop(channel="bed10", fadeout=0)
        if skip or k != s.bed or back:
            if not back:
                short29 = s.page==book_ids[164] and book_id==book_ids[165] and "U04_03" in tracks11.get(zones11.get(book_id),"")
                renpy.music.stop(channel="bed10",fadeout=0 if skip or book_id in (book_ids[57],book_ids[179],book_ids[200],book_ids[270],book_ids[278]) else (.28 if short29 else s.fade))
            s.bed = k
            if k and renpy.loadable("audio/"+k+".wav"):
                end = 42 if k=="AMB_wind" else 36
                renpy.music.play(("audio/"+k+".wav" if k in beds311 or k.startswith(("A25_H03_","A25_H02_")) else "<from 2 to %s loop 2>audio/%s.wav"%(end,k)),channel="bed10",loop=True,fadein=1.5,if_changed=bool(back))
        s.fade = fade if k else 0
        s.duck = card
        apply_ambience19()
        if skip: renpy.music.stop(channel="hit10",fadeout=0)
        # Once only, when the reader reaches the relevant sentence in sequence.
        target={book_ids[93]:5,book_ids[136]:4,book_ids[215]:4,book_ids[241]:2}.get(book_id,1)
        if part06<target:
            if s.page!=book_id:
                s.wait65=book_id if s.page==book_ids[book_ids.index(book_id)-1] and not skip and not renpy.in_rollback() else None
                s.page=book_id
                stop_accent35()
                renpy.music.stop(channel="hit10",fadeout=.06)
            if skip or renpy.in_rollback():s.wait65=None
            return
        wake65=(s.page==book_id and getattr(s,"wait65",None)==book_id and part06==target)
        s.wait65=None
        if s.page==book_id and not wake65:return
        stop_accent35()
        i = book_ids.index(book_id)
        forward = wake65 or s.page == (book_ids[i-1] if i else "begin")
        s.page = book_id
        if not skip: renpy.music.stop(channel="hit10",fadeout=tail47(i,forward))
        if book_id not in fx10 or book_id in ledger33().heard10: return
        if forward and not skip and not card and not renpy.in_rollback():
            f = "audio/"+fx10[book_id]+".wav"
            if renpy.loadable(f):
                ledger33().heard10 = ledger33().heard10 | {book_id}
                glass25(f)
                fire35(f)
    config.after_load_callbacks.append(reset10)
    config.interact_callbacks.append(sound10)
    config.interact_callbacks.append(apply_ambience19)


