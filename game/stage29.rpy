# Directed gestures and page-local effects for the A29 trial.
init 11 python:
    assets29 = {'T05_01': ('a29/A25_T05_01_v01.png', '0d7bd58e3fcd353ff2154b13da51f83881665bbf48072d02a3b625efc5f607f4'), 'T01_01': ('a29/A25_T01_01_v01.png', '2c3469341d56a5717d84fd8ce3f0186963c2cdeb0b26d94535ba0f060fa98a7d'), 'T05_03': ('a29/A25_T05_03_v01.png', 'd325736e912b3a72ca1aa41d58883a1f4ce69f5231f65671545272e6f86f870e'), 'T02_03': ('a29/A25_T02_03_v01.png', '0fb2180543186cd712b8638af4215c3d1cdf58f08cf5827d36fc211e340ff80a'), 'T02_05': ('a29/A25_T02_05_v01.png', '89f1622ebf572d4f2b33ee9f0e0b256ba45cf093a687eed7ed867c31683b367b'), 'T03_02': ('a29/A25_T03_02_v01.png', '5892ac07d42c00dd2568f952dc77b8044376aa6a53e3586857718ee6d2f2f1f0'), 'T03_04': ('a29/A25_T03_04_v01.png', '777b988934d3e3d147bf69da46c284ae338a94c55d8cdff100b8fac1beec8056'), 'V08_03': ('a29/A25_V08_03_v01.png', 'fd61ecb3be240ddc66acb7cbed08f75ebf05ede0818f1a8ac0812eabb565b42b'), 'E02_02': ('a29/A25_E02_02_v01.png', '890aaa15fc96d9e3d6019e1e31031c02b4fade4c15a1f5a9ab80ffb3f3935911'), 'E04_03': ('a29/A25_E04_03_v01.png', '7959d065025809df827d7aaac38e1adbf49a943fdbc285b91c82d10f54460bb9'), 'E04_04': ('a29/A25_E04_04_v01.png', '1e51b872d6f6e9eb47b771dcbfd487cef78113e53a80794d741cf3b7fe82c058'), 'E04_05': ('a29/A25_E04_05_v01.png', 'fd227e39e3be128a8bd72d52e1b9227d74d9e9deee428025bf1c39179a86a7c6'), 'E04_06': ('a29/A25_E04_06_v01.png', '723da9ae71ab6aca91a820c50c6fe34ab40562aaf1ceb43c0a2b949c86bb51b9'), 'V07_01': ('a29/A25_V07_01_v02.png', '428241199717c8ecbcbb974e8e0d79fbf25f514b578a4de3a4696ca21b516f75'), 'V15_04': ('a29/A25_V15_04_v02.png', '7a09eaf07f036a3e76eb0405415d6d378900c554af28409666ec9c305de27469'), 'V17_01': ('a29/A25_V17_01_v02.png', 'e6735a92696acd3364de9e1e9d1be5049bd6b7faf1b082352d6667fcc06e1b4c'), 'T08_01': ('a29/A25_T08_01_v02.png', '741c57724b0ec9a2e66a0ce7d808a0fd785c97c13ee75ba9561aa99ec9eee17e'), 'T08_02': ('a29/A25_T08_02_v02.png', 'eadf324dd44b278cc80a0b6e03bf708709ce572577683d0a254eae4cff194d2b'), 'T08_03': ('a29/A25_T08_03_v02.png', '141844a5294ed6602be7077e35ca2bc008f98b7d158741c933aec4949dc04edc'), 'T08_05': ('a29/A25_T08_05_v02.png', '72fd969350142a29203be595097bc4efd68102710e51a675aabb92984f00a7ad'), 'F04_01': ('audio/A25_F04_01_v02.wav', '7f55eaf87f2c6e987ed63a70b84d9fbf9974580a914699826eb58a0c07446d0b'), 'F05_05': ('audio/A25_F05_05_v02.wav', '3fbc90b41578ea5c67fe2debe8bffeea2e2f334489a0c09a3cd1d015530149a4')}
    trial29 = os017.environ.get("PPA29_TRIAL","0")=="1"
    good29 = {}
    def put29(n,k,display=None):
        tag="a29p"+str(n)
        renpy.image("plate "+tag,display if display is not None else good29[k])
        plate_files[tag]=good29[k]
        plate_ids[book_ids[n-1]]=tag
        roster14.pop(book_ids[n-1],None)

    def install29():
        for key,(path,digest) in assets29.items():
            try:
                with renpy.file(path) as h:
                    if digest_a26.sha256(h.read()).hexdigest()==digest:
                        good29[key]=path
            except Exception as error:
                renpy.log("A29 fallback %s %s"%(key,error))
        if on25("ART"):
            for n,key,x,y,scale in [(13, 'T05_01', 721, 397, 0.375), (15, 'T01_01', 793, 366, 0.312), (25, 'T05_03', 792, 399, 0.31), (43, 'T02_03', 793, 391, 0.34), (64, 'T02_05', 758, 403, 0.358), (77, 'T03_02', 566, 371, 0.326), (91, 'T03_04', 668, 389, 0.328)]:
                if key in good29:
                    ready14["act29"+key]=good29[key]
                    roster14[book_ids[n-1]]=(("act29"+key,x,y,scale,540,1014),)
            # An isolated reaction shot separates the real reply from the imagined suns.
            if "prince_surprise" in ready14 and plate_ids.get(book_ids[52])=="A05-sunset":
                plate_files["reply29"]=plate_files["A05-sunset"]
                renpy.image("plate reply29",Transform(plate_files["reply29"],crop=(522,0,752,423),xysize=(1280,720)))
                plate_ids[book_ids[52]]="reply29"
                roster14[book_ids[52]]=(("prince_surprise",650,403,.55,360,680),)
            if "V08_03" in good29:
                bud=good29["V08_03"]
                put29(70,"V08_03",Composite((1280,720),(0,0),Solid("#fbf6eb",xysize=(1280,720)),(64,0),Transform(bud,xysize=(1152,648))))
            for n,key in [(59,"V07_01"),(138,"V15_04"),(151,"V17_01")]:
                if key in good29:put29(n,key)
            if trial29:
                # Review all three stages against one soil mark, not on top of a painted bloom.
                if all(k in good29 for k in ("T08_01","T08_02","T08_03")):
                    for n,k in ((69,"T08_01"),(70,"T08_02"),(71,"T08_03")):
                        plate_ids[book_ids[n-1]]="A05-garden"
                        ready14["act29"+k]=good29[k]
                        roster14[book_ids[n-1]]=(("act29"+k,532,365,.31,540,1014),)
                if "T08_05" in good29:
                    ready14["act29T08_05"]=good29["T08_05"]
                    roster14[book_ids[74]]=(("act29T08_05",560,377,.30,540,1014),)
        if on25("AUDIO"):
            if trial29:
                try:
                    with renpy.file("audio/A25_H02_03_v02.wav") as h:
                        if digest_a26.sha256(h.read()).hexdigest()=="c43848614c16db1b6fe4b8aed9adc84b1810c1ba020e4ad23b3dc41a69683e53":
                            for pg in book_ids[159:165]:
                                amb10[pg]=("A25_H02_03_v02",.38)
                except Exception as err:
                    renpy.log("A30 bed fallback %s"%err)
            for n,k in ((120,"F05_05"),):
                if k in good29:
                    path=good29[k]
                    fx10[book_ids[n-1]]=path[6:-4]
                    gains25[path]=.90

    class Moment29(renpy.python.NoRollback):
        page=None
        active=False
    mom29=Moment29()
    def onpage29():
        if main_menu or renpy.get_screen("study_card") or renpy.in_rollback() or renpy.is_skipping():
            mom29.active=False
        if not book_id or not renpy.get_screen("say") or mom29.page==book_id:return
        mom29.page=book_id
        mom29.active=book_id in (book_ids[123],book_ids[241]) and not (renpy.in_rollback() or renpy.is_skipping() or renpy.get_screen("study_card"))
    def load29():
        mom29.page=book_id
        mom29.active=False
    if active017 and os017.environ.get("PPA26","1")=="1":
        install29()
        config.interact_callbacks.append(onpage29)
        config.after_load_callbacks.append(load29)

transform stopped29:
    xpos -544

transform smoke29:
    alpha 0.0
    pause .26
    linear .26 alpha .96
    pause .46
    easeout 1.05 alpha 0.0 yoffset -9

transform ring29:
    alpha .0
    pause (2.29*scale35())
    linear .20 alpha .96
    pause .38
    linear .24 alpha .0

transform wake29:
    alpha .0
    pause (2.88*scale35())
    linear .28 alpha .63
    pause .25
    linear .82 alpha .0

screen details29():
    if not still35() and mom29.active and mom29.page==book_id and not renpy.is_skipping() and not renpy.in_rollback():
        if book_id==book_ids[123] and plate_ids.get(book_id)=="a28p124" and "E02_02" in good29:
            add good29["E02_02"] id "smoke29" pos (501,139) xysize (134,134) at smoke29
        if book_id==book_ids[241] and plate_ids.get(book_id) in ("EX02-074","story34p242") and "E04_03" in good29 and "E04_04" in good29:
            add good29["E04_03"] id "ring29" pos (205,133) xysize (245,116) at ring29
            add good29["E04_04"] id "wake29" pos (205,133) xysize (245,116) at wake29
    if book_id in (book_ids[261],book_ids[263]) and plate_ids.get(book_id)=="EX02-077" and renpy.loadable("plates/A23-dusk.png") and "E04_05" in good29 and "E04_06" in good29:
        add good29["E04_05" if book_id==book_ids[261] else "E04_06"] pos (244,91) xysize (58,58)
