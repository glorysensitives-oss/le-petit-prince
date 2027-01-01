define zones11 = {'ch01_s01_p001': 'ch01_s01_p001', 'ch01_s01_p002': 'ch01_s01_p001', 'ch01_s01_p003': 'ch01_s01_p001', 'ch01_s01_p004': 'ch01_s01_p001', 'ch01_s01_p005': 'ch01_s01_p001', 'ch01_s02_p004': 'ch01_s02_p004', 'ch01_s02_p005': 'ch01_s02_p004', 'ch01_s02_p006': 'ch01_s02_p004', 'ch02_s01_p005': 'ch02_s01_p005', 'ch02_s02_p001': 'ch02_s01_p005', 'ch02_s02_p002': 'ch02_s01_p005', 'ch06_s01_p003': 'ch06_s01_p003', 'ch06_s02_p001': 'ch06_s01_p003', 'ch06_s02_p002': 'ch06_s01_p003', 'ch08_s01_p003': 'ch08_s01_p003', 'ch08_s01_p004': 'ch08_s01_p003', 'ch08_s01_p005': 'ch08_s01_p003', 'ch09_s01_p002': 'ch09_s01_p002', 'ch09_s01_p003': 'ch09_s01_p002', 'ch09_s01_p004': 'ch09_s01_p002', 'ch10_s01_p001': 'ch10_s01_p001', 'ch10_s01_p002': 'ch10_s01_p001', 'ch10_s01_p003': 'ch10_s01_p001', 'ch10_s01_p004': 'ch10_s01_p001', 'ch10_s01_p005': 'ch10_s01_p001', 'ch11_s01_p001': 'ch11_s01_p001', 'ch11_s01_p002': 'ch11_s01_p001', 'ch13_s01_p003': 'ch13_s01_p003', 'ch13_s01_p004': 'ch13_s01_p003', 'ch13_s02_p001': 'ch13_s01_p003', 'ch13_s02_p002': 'ch13_s01_p003', 'ch21_s02_p005': 'ch21_s02_p005', 'ch21_s02_p006': 'ch21_s02_p005', 'ch21_s03_p004': 'ch21_s03_p004', 'ch21_s03_p005': 'ch21_s03_p004', 'ch25_s01_p005': 'ch25_s01_p005', 'ch25_s01_p006': 'ch25_s01_p005', 'ch14_s01_p001': 'ch14_s01_p001', 'ch14_s01_p002': 'ch14_s01_p001', 'ch14_s01_p003': 'ch14_s01_p001', 'ch14_s01_p004': 'ch14_s01_p001', 'ch14_s01_p005': 'ch14_s01_p001', 'ch14_s02_p001': 'ch14_s01_p001', 'ch14_s02_p002': 'ch14_s01_p001', 'ch14_s02_p003': 'ch14_s01_p001', 'ch14_s02_p004': 'ch14_s01_p001', 'ch26_s02_p001': 'ch26_s02_p001', 'ch26_s02_p002': 'ch26_s02_p001', 'ch26_s02_p003': 'ch26_s02_p001', 'ch26_s02_p004': 'ch26_s02_p001', 'ch26_s02_p005': 'ch26_s02_p001', 'ch26_s02_p006': 'ch26_s02_p001', 'ch26_s02_p007': 'ch26_s02_p001'}
define tracks11 = {'ch01_s01_p001': 'score/W15_M1_demo_v01.wav', 'ch01_s02_p004': 'score/W15_M1_demo_v01.wav', 'ch02_s01_p005': 'score/M2_window_v01.wav', 'ch06_s01_p003': 'score/M3_chair_v01.wav', 'ch08_s01_p003': 'score/M2_window_v01.wav', 'ch09_s01_p002': 'score/M3_chair_v01.wav', 'ch10_s01_p001': 'score/M4_rules_v01.wav', 'ch11_s01_p001': 'score/M4_rules_v01.wav', 'ch13_s01_p003': 'score/M4_rules_v01.wav', 'ch21_s02_p005': 'score/M5_distance_v01.wav', 'ch21_s03_p004': 'score/M5_distance_v01.wav', 'ch25_s01_p005': 'score/M5_distance_v01.wav', 'ch14_s01_p001': 'score/M07_minute.wav', 'ch26_s02_p001': 'score/M06_wall.wav'}
default persistent.m1_used = set()

init python:
    import time as clock11
    renpy.music.register_channel("score11", mixer="music", loop=False, stop_on_mute=False)

    class Score11(renpy.python.NoRollback):
        cue63 = last63 = wait64 = None
        zone = None
        pending = None
        hold = None
        due = 0
        page = None

    score11 = Score11()

    def event11(reason):
        renpy.log("M1 %s %s %s" % (book_id, reason, renpy.music.get_pos("score11")))

    def clear11(reason, force=False):
        s = score11
        if s.pending:
            event11("cancel-"+reason+"-"+s.pending)
            use11(s.pending)
            s.pending = None
        if s.zone or force:
            event11(reason)
            release11 = 0
            if reason == "boundary":
                if tracks11.get(s.zone) in scores311:
                    release11=0 if book_id in (book_ids[57],book_ids[179],book_ids[200],book_ids[207],book_ids[278]) or renpy.is_skipping() or renpy.in_rollback() else .24
                elif s.zone in ("ch14_s01_p001", "ch26_s02_p001"):
                    release11 = .22
                elif (not renpy.is_skipping() and not renpy.in_rollback()
                      and tracks11.get(s.zone, "").startswith("audio/A25_U06_")
                      and book_id in (book_ids[224], book_ids[235], book_ids[244])):
                    release11 = .06
                elif not renpy.is_skipping() and not renpy.in_rollback() and any(key in tracks11.get(s.zone,"") for key,lo,hi in music28):
                    release11=.20 if book_id==book_ids[57] else .10
            if reason=="boundary" and not still35() and book_id not in (book_ids[57],book_ids[179],book_ids[200],book_ids[207],book_ids[270],book_ids[278]):
                release11=exit37.get(book_id,.25 if zones11.get(book_id) else .46)
            if reason=="exit63":release11={"S05":.28,"S06":.82,"S12":.90,"S14":.58,"S16":.86}.get(s.cue63,.55)
            renpy.music.stop(channel="score11", fadeout=release11)
            renpy.music.set_pause(False,channel="score11")
        s.wait64=None
        s.cue63=None
        if reason in ("new","chapter","resume","excerpt"):s.last63=None
        s.zone = s.hold = s.page = None
        s.due = 0

    def fresh11():
        clear11("new")
        if not renpy.in_rollback():
            ledger33().m1_used = set()

    def use11(z):
        if z and z not in ledger33().m1_used:
            ledger33().m1_used = ledger33().m1_used | {z}

    def loaded11():
        clear11("load",True)
        score11.last63=leaf06
        use11(zones11.get(book_id))

    def edge11(stmt):
        if stmt == "say" and (score11.zone or score11.pending) and zones11.get(book_id) != (score11.zone or score11.pending):
            clear11("boundary")

    def pulse11():
        s = score11
        if s.pending:
            if renpy.is_skipping() or renpy.in_rollback() or zones11.get(book_id) != s.pending:
                clear11("navigation")
            elif not renpy.music.get_playing("bed10") and renpy.get_screen("say"):
                score_interact11()
            return
        if not s.zone: return
        if renpy.is_skipping():
            clear11("skip")
            return
        now = clock11.monotonic()
        if s.due and now >= s.due:
            s.due = 0
            if renpy.get_screen("study_card") and s.hold == book_id and renpy.music.get_playing("score11"):
                renpy.music.set_pause(True,channel="score11")
                event11("paused")

        if not s.hold and not renpy.music.get_playing("score11") and now > s.started + .7:
            retry=s.wait64
            clear11("finished")
            if (within65(retry) and not main_menu
                and renpy.get_screen("say") and not renpy.in_rollback() and not renpy.is_skipping()
                and not any(renpy.get_screen(m) for m in ("game_menu","book_index","preferences","history","study_card","book_last","listening61"))):
                s.last63=None
                attempt63(s,zones11.get(book_id),retry[0])

    def score_interact11():
        s = score11
        z = zones11.get(book_id)
        if main_menu or not book_id or renpy.get_screen("book_last"):
            clear11("outside")
            return
        if renpy.get_screen("history"):
            clear11("history")
            return
        # Preserve a pending cue while the ambience slider is open.
        if s.pending and renpy.get_screen("preferences"):
            return
        if renpy.get_screen("book_index") or renpy.get_screen("game_menu") or renpy.get_screen("preferences") or renpy.get_screen("load") or renpy.get_screen("save"):
            if s.hold or s.pending: clear11("overlay")
            return
        if not renpy.get_screen("say"): return
        if renpy.is_skipping() or renpy.in_rollback():
            s.last63=leaf06
            use11(z)
            clear11("skip" if renpy.is_skipping() else "rollback")
            return
        if (s.zone or s.pending) != z or (s.hold and s.hold != book_id):
            clear11("leave")
        if s.wait64 and not within65(s.wait64):s.wait64=None
        if s.cue63 and inside63.get(leaf06)!=s.cue63:clear11("exit63")
        if not z: return
        if renpy.get_screen("study_card"):
            if s.zone and not s.hold and renpy.music.get_playing("score11"):
                s.hold = book_id
                s.due = clock11.monotonic()+.17
                renpy.music.set_volume(0,delay=.15,channel="score11")
                event11("card")
            return
        if s.hold:
            s.hold = None
            s.due = 0
            if not renpy.music.get_playing("score11"):
                clear11("expired")
                return
            renpy.music.set_pause(False,channel="score11")
            renpy.music.set_volume(1,delay=.25,channel="score11")
            event11("resume")
        if attempt63(s,z):return
        if not s.zone:
            if z in ledger33().m1_used: return
            f = tracks11[z]
            if not renpy.loadable(f) or (amb10.get(book_id) and not parallel311(book_id,f)):
                use11(z)
                s.pending = None
                event11("ambient-target" if amb10.get(book_id) else "missing")
                return
            # Do not launch a delayed M27 after the reader has crossed its opening pair.
            if s.pending == z and book_id in book_ids[167:169] and "U04_03" in f:
                clear11("quick-cross")
                return
            if (renpy.music.get_playing("bed10") and not parallel311(book_id,f)) or wait25() or wait47():
                if not s.pending:
                    s.pending = z
                    event11("wait-tail")
                return
            s.pending = None
            use11(z)
            s.zone = z
            s.started = clock11.monotonic()
            renpy.music.set_pause(False,channel="score11")
            renpy.music.set_volume(1,delay=0,channel="score11")
            renpy.music.play(f,channel="score11",relative_volume=music_gain35.get(f,1.),loop=False,fadeout=exit37.get(book_id,.22) if not still35() else .22,fadein=attack37.get(f,.72))
            event11("start")
        if s.page != book_id:
            tail25(s)
            s.page = book_id


    config.statement_callbacks.append(edge11)
    config.after_load_callbacks.append(loaded11)
    config.periodic_callbacks.append(pulse11)
    config.interact_callbacks.append(score_interact11)

