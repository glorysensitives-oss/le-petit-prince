# Reversible staging for delivery 017. No changes to prose, labels or reading logic.
transform exit017:
    xpos 0
    pause .10
    easeout 1.18 xpos -545

transform arrive017:
    alpha 0.0
    pause .48
    linear .38 alpha 1.0

init 8 python:
    import hashlib as sha017
    import os as os017
    active017 = active25 and os017.environ.get("PP017", "1") == "1"
    files017 = {'V21_01': ('season017/A25_V21_01_v01.png', 'b59df6e78146b21506bf7775db167d9e7350b1854b44c77414143a35a94c41f2'), 'V21_02': ('season017/A25_V21_02_v01.png', 'f021fcf0af51c99a2aa621190d726650baa94e7b75d113b23ed664ea50dd3afb'), 'V21_03': ('season017/A25_V21_03_v01.png', '3f52bb36b61e21604292d44ee63450a5a33dd232ce058c8d2ee5a8e4c01cdec0'), 'V21_04': ('season017/A25_V21_04_v01.png', '6d9038262bfdb71f25cdd789586c11adb96f1d92149880dbb06899038749c8b8'), 'V21_05': ('season017/A25_V21_05_v01.png', '010c7963c256b8e57b741df32c693bc8393093afdb9262492c1c5ad77ee30361'), 'V22_01': ('season017/A25_V22_01_v01.png', 'ca05bf86628acd6667bbd86b551e4e25cb3aee71857d77e77bf5e85fae519c5a'), 'V22_02': ('season017/A25_V22_02_v01.png', '4c9ac1e5f0e204857bea2e4fdc764eb83a7a7546c700cca4f4e3e52c2be0f0a0'), 'V22_03': ('season017/A25_V22_03_v01.png', 'f5f5eb26e4f2306f1c0eae271a34cbc15350c8cf071cdf1a2ca0446b8ddb244e'), 'V22_04': ('season017/A25_V22_04_v01.png', 'bc0799fe4d7105a6b0fc0cf8022a7848b5ab7540594313ccd55f634a2f1ee866'), 'V22_05': ('season017/A25_V22_05_v01.png', '90a96436fe8e170840f27c449dc2b5e62b7688f7a75cbb57786bc0bd1d2faa96'), 'V22_06': ('season017/A25_V22_06_v01.png', 'd0e542d54d06e658bb50ecd76a9bf4b2e654d3b7f44f605870c64914b70f58fa'), 'V23_01': ('season017/A25_V23_01_v01.png', '40b1e99c40d7e7fa3a1e27ba680000def9b7de27792757569c92c8e1e2fb394f'), 'V23_03': ('season017/A25_V23_03_v01.png', '29b154e3b65a93ae5094630a124bb3dee399941eb4fd57d72f31a710493a9271'), 'V23_04': ('season017/A25_V23_04_v01.png', '7e20e3ea3e032a2c9b06281501254ecaaf5d0cd5b2611004f188d56e5041199e'), 'V23_05': ('season017/A25_V23_05_v01.png', '7383d3ceab29ab44d6862d346cc27ddfef4360c4683bff1db08805297b713db8'), 'V23_06': ('season017/A25_V23_06_v01.png', '49ed77be6ace942847133e667081e81952b2bdee78fa737b7224a99b7922f3f0'), 'T07_02': ('season017/A25_T07_02_v01.png', 'afa1df27e6452d0a689376cbc152f4256980c999a5faf1e24a356aa3b24d8552'), 'T07_03': ('season017/A25_T07_03_v01.png', '21b347d629c94ad4d644f37bc5565cebc54652bebfc8a6c503527a9102040503'), 'T07_04': ('season017/A25_T07_04_v01.png', 'd2135b84841b36f0c62b15598354292d177d1f10c38ea645c41e301fdc523c14'), 'T04_01': ('season017/A25_T04_01_v01.png', '15d44992a856ff61d2415346c1a56cd7e13f3ac44c9ffcae1762a3a6437127b3'), 'T04_03': ('season017/A25_T04_03_v01.png', '5cccd14cd8c9af58c64fbb5980a7d172f4be551cf41284746e4b4eae12166f0f'), 'T04_04': ('season017/A25_T04_04_v01.png', 'c33cddc132dd5885bf734a0cd09d5b642800c70df4fca0dd3f3c20c94380924d'), 'T04_06': ('season017/A25_T04_06_v01.png', 'e74551ad9646ebd61a07b95950f332189375dfc91a4f7df665b393cba84fe1c0'), 'E03_03': ('season017/A25_E03_03_v01.png', '71c6ced1f7cb278d65990c05a1bc0acc70c64afa173266263410bae8a2dd6feb'), 'E03_04': ('season017/A25_E03_04_v01.png', 'bb2408c747413f71ce1ccffe470c10b1747711c7e8375e40068cb717f7ee2a28'), 'V26_01': ('season017/A25_V26_01_v01.png', 'a767867e03335559bafa75851b721398cbc21764079f3760abec54e0fb9a6733'), 'V26_02': ('season017/A25_V26_02_v01.png', 'e63420999648b1e1fd7c187370ac90ff1dbfd7deca139a9a14736b537e75d0fa'), 'V26_03': ('season017/A25_V26_03_v01.png', 'f7ece237ca73733411966063d4e5c24a2ee6facf6c0f72f478a27b88003453da'), 'V26_04': ('season017/A25_V26_04_v01.png', 'aa1d9bf3da752775091364760eb1b7ec907cfd11c8b50d7abb3849abecdb3d3e'), 'V26_05': ('season017/A25_V26_05_v01.png', '64a5cbe88c37029ac72296b884fc6e184d8526bcda2b87aab5a3a9fd37003aae'), 'V26_06': ('season017/A25_V26_06_v01.png', 'a89fa565a10ab20eca5d056cab493d9bec98eb3066cce896fccb9e1a64deb51a'), 'U05_01': ('season017/A25_U05_01_M28_v01.wav', 'e0827e6499761d8c3d2146e507fb38a56e607c5d233924a536d17823b08d423b'), 'U05_02': ('season017/A25_U05_02_M29_v01.wav', '9447c3a0fdbfbf0c7e21e8cd81a650a8c298425424a52a36e754d185e68f8070'), 'U05_03': ('season017/A25_U05_03_M30_v01.wav', 'bf10f4eee29ae5c3f544482a70d788d89976bae790bdf6ab817ac97801a07314'), 'F06_02': ('audio/A25_F06_02_v01.wav', '6feac136439100342821ccddee22bab28668b68e15874deb0ec7a08324fa9bcd'), 'F06_03': ('audio/A25_F06_03_v01.wav', '57ae985bc646f0161e58f9981e026f3bd6badd4b2059db08f2c1be5e6d855c43'), 'F06_04': ('audio/A25_F06_04_S05B_v01.wav', '1b2a4f38a4b2b6c53e8425499c841964d748004232e1396232fb371d8034d20a'), 'F06_05': ('audio/A25_F06_05_v01.wav', '666af0c667b15f77fbdbf25114e17d512439279081d8d64a07520ff4e14a33e4'), 'F06_06': ('audio/A25_F06_06_v01.wav', '0582bf2454a8055602a9d167afd3c83753f586417b28a8b000c05f0967ea80ee'), 'F07_01': ('audio/A25_F07_01_v01.wav', '88e68cf314618b40afe19383809cf097c0a770d516596de979d8c7e90254362f'), 'F07_03': ('audio/A25_F07_03_v01.wav', 'f51f9f6f0d9791c5ed763487e1f743784d87dbc8259643ab3b6da772f69271ce'), 'F07_04': ('audio/A25_F07_04_v01.wav', 'a9ca9d27b464db0877665178eabf60ad5952c8d6fb2200f23e5ff307d293a5ea'), 'F07_05': ('audio/A25_F07_05_v01.wav', '1c6b5a258372b05edf537c5cb33be7aefd84f9ba33f49cd39f4ed28a5f943552'), 'F07_06': ('audio/A25_F07_06_v01.wav', '770a2d7180fac67999373038b50148dd78cc6aa9cb2c246dd205589553d4f23c'), 'F08_01': ('audio/A25_F08_01_v01.wav', '72d353b79e570a2e5e5e9f4154e8df74c18b987d64153dd2dbc4670abbb16502'), 'F08_02': ('audio/A25_F08_02_v01.wav', '36bc1367cb2b3dcbc6d921e5905e676354c4f8f582c313d7d8af2587b3f2e6b8'), 'F08_03': ('audio/A25_F08_03_v01.wav', '115bb6fdaed0f70c75d3c9cfd212101ff23a4a965e68ba84720edf92c4975c60'), 'F08_04': ('audio/A25_F08_04_v01.wav', 'a975298d1aa63d8e6e322b0696fdf799ee55cd0fb4c3db6d9b9a8ce078986e35'), 'F08_05': ('audio/A25_F08_05_v01.wav', 'b27ebecba6a65974c348f96d18d29fcba5cd86a55fb5262860bd71e9bdd2f621'), 'F08_06': ('audio/A25_F08_06_v01.wav', '9db0c608097f70c2c6cc5114fef5ededbdeb81c1ed9f21038b27f335804b3292'), 'insect': ('season017/grasshopper_v01.png', '52baa0439f34f3fcd3475ce1dec8a4ba3214771cd311d0b3a5ad20cff214b015'), 'V21_06': ('season017/A25_V21_06_v01.png', 'de14a74edda454a21d6dacb80802e68c38e1143935e1d9dbbf96a839fa02beaf'), 'U02_01': ('audio/A25_U02_01_M19_v01.wav', 'ebd59ec02bd163ef685219507ddbbf0f815ebd4d2f59f743364c6404c8479bd8'), 'U02_02': ('audio/A25_U02_02_M20_v01.wav', '40b11076925a8cccc43c2dba82066c55921419d0001f4b07fa8f0ae34986449e'), 'U02_03': ('audio/A25_U02_03_M21_v01.wav', '09efd37ada4ad36fe943468bd709be163b87a9ed2ca7d1f4106e66e8bfc6a4fb'), 'U01_01': ('audio/A25_U01_01_M16_v01.wav', '7aa21695ddb6b3400c4e3ddf71fe381a50c8e26bd5d8f94a2f4ea17b03d4ea03'), 'U01_02': ('audio/A25_U01_02_M17_v01.wav', '8133b0f8398f44c494745e9e40fee55fc7c38c4b69cd42176e17c563705fbaa1'), 'U01_03': ('audio/A25_U01_03_M18_v01.wav', 'e300ded166a4bf7624a73c7cc33cb16f8781731ea6ac487851f62411cb3485dc'), 'U03_01': ('audio/A25_U03_01_M22_v01.wav', '5faf5be759411bc83a7757cb1bbd8fa77c8f46bb1b80850adb7bbb9d9211f88e'), 'U03_02': ('audio/A25_U03_02_M23_v01.wav', '62b57fa56e88144c8d88bbde7318132e7b7bdd167cd4e1e001c811ac956ae2f2'), 'U03_03': ('audio/A25_U03_03_M24_v01.wav', '3525930b4d29f282704a05661670d92f873b126d6796576489733534d2d03b02'), 'U04_01': ('audio/A25_U04_01_M25_v01.wav', '552e3402aabd0ab3ae8d0aadd5c4820fc78918457f86b2ab23f98d59d98364f9'), 'U04_02': ('audio/A25_U04_02_M26_v01.wav', '5ffa346944f8b9cef6504975193db85dcbaf372d2da53eca4a1996a9b573068c'), 'U04_03': ('audio/A25_U04_03_M27_v01.wav', 'c3afb87cb29a00e794ed284be670a0f1638151ccea4056ea5964fed7b97b80c3'), 'F06_01': ('audio/A25_F06_01_v01.wav', 'd6eda964c37685f074deb7b29a3fd746bc5b7935e2fda8eb5caa75c9b06c13d0'), 'F07_02': ('audio/A25_F07_02_v01.wav', 'cd375f3f8ce5dc3815307df92549518fc8f2f2458cd6f528b75a8235c66b24b7'), 'F01_01': ('audio/A25_F01_01_v01.wav', '2fecf9950fbf35bcaa8ce9651db1884e80e0a963db94044ccef1526138cce24c'), 'F01_02': ('audio/A25_F01_02_v01.wav', 'f93a9d1eb9b1dd95fdf6bfb374c3226c615e58855df45c316d5505c17ac5ac14'), 'F01_03': ('audio/A25_F01_03_v01.wav', '7cdcfea6e2a9309fb820f543752676d6c3e7cd3a3a3e2b6c451268c07b9e7d00'), 'F01_04': ('audio/A25_F01_04_v01.wav', '790547c96661b8589b92beb93429217f45a88a0dd6a7f2cddc71c2ba3ab48d89'), 'F01_05': ('audio/A25_F01_05_v01.wav', '3e8a6c92bf6db134cce718292b1366962fd37857489e0c79fe7b4133a1e853cb'), 'F01_06': ('audio/A25_F01_06_v01.wav', '873fa91a0cc2930caf7e810c7d57203aec10e895a149749116cba165511c4c86'), 'F02_01': ('audio/A25_F02_01_v01.wav', 'bbb36687a07643caf5339210971364ae9388d651458c61ddf6302d64ef2175a1'), 'F02_02': ('audio/A25_F02_02_v01.wav', '4345ebe58b68cf389b3c69b9398c78319a92fe23dda842d2036ff7246ec9d841'), 'F02_03': ('audio/A25_F02_03_v01.wav', '38b0c39ecb4e2c33937817cc4f72669b2820d2c840d4d6bda0dc6a1cef656872'), 'F02_04': ('audio/A25_F02_04_v01.wav', '089381dec9c8bf2f539b4f7ea57f6fb7281dc37e6315aa02865eb31335d4a689'), 'F02_05': ('audio/A25_F02_05_v01.wav', 'ce01115e28f60530811e76b7a226b283676c1eb110bd9963a822138563f7a254'), 'F02_06': ('audio/A25_F02_06_v01.wav', 'a48768c3c39c8a26e9ab553819fb7b129ed18352d74c1eda91d60f45e0259372'), 'carry': ('season017/carry_v01.png', 'df29be3da937d9862e01242a8c5a4e20a7fbcaf1c263f8a4e0519ffe2716541e')}
    extra26 = [('U02_01', 52, 57), ('U02_02', 68, 75), ('U02_03', 78, 81), ('U01_01', 12, 14), ('U01_02', 19, 24), ('U01_03', 36, 42), ('U03_01', 87, 96), ('U03_02', 98, 104), ('U03_03', 114, 121), ('U04_01', 133, 141), ('U04_02', 144, 148), ('U04_03', 166, 169), ('F06_01', 163, 163), ('F07_02', 211, 211), ('F01_01', 1, 1), ('F01_02', 4, 4), ('F01_03', 8, 8), ('F01_04', 10, 10), ('F01_05', 11, 11), ('F01_06', 42, 42), ('F02_01', 12, 12), ('F02_02', 13, 13), ('F02_03', 16, 16), ('F02_04', 17, 17), ('F02_05', 22, 22), ('F02_06', 25, 25)]
    valid017 = {}
    def stage017():
        for key,(path,digest) in files017.items():
            try:
                with renpy.file(path) as h:
                    if sha017.sha256(h.read()).hexdigest() == digest:
                        valid017[key]=path
            except Exception:
                renpy.log("017 unavailable " + key)
        if on25("ART"):
            for n,key in {181: 'V21_01', 182: 'V21_02', 183: 'V21_03', 184: 'V21_04', 185: 'V21_05', 189: 'V22_01', 190: 'V22_02', 191: 'V22_03', 193: 'V22_04', 195: 'V22_05', 199: 'V22_06', 200: 'V23_01', 204: 'V23_03', 206: 'V23_04', 207: 'V23_05', 210: 'V23_06', 226: 'V26_01', 229: 'V26_02', 231: 'V26_03', 232: 'V26_04', 235: 'V26_05', 237: 'V26_06', 186: 'V21_05', 205: 'V23_03', 208: 'V23_05', 209: 'V23_05'}.items():
                if key not in valid017: continue
                tag="SEP-"+str(n)
                renpy.image("plate "+tag,valid017[key])
                plate_files[tag]=valid017[key]
                plate_ids[book_ids[n-1]]=tag
                roster14.pop(book_ids[n-1],None)
            for k in ("T04_01","T04_03","T04_04","T04_06","T07_02","T07_03","T07_04"):
                if k in valid017:ready14["new"+k]=valid017[k]
            for n,cast in {169: (('newT04_01', 650, 400, 0.28, 500, 1008),), 187: (('prince_calm_rightdown', 470, 393, 0.39, 360, 680), ('newT07_02', 860, 393, 0.213, 500, 844)), 188: (('prince_calm_rightdown', 470, 393, 0.39, 360, 680), ('newT07_03', 860, 393, 0.213, 500, 844)), 194: (('newT04_03', 438, 394, 0.26, 457, 986), ('newT07_04', 888, 396, 0.235, 520, 865)), 196: (('newT04_03', 490, 394, 0.26, 457, 986), ('newT07_03', 862, 394, 0.22, 510, 844)), 197: (('newT04_04', 490, 394, 0.26, 457, 986), ('newT07_03', 862, 394, 0.22, 510, 844)), 198: (('newT04_04', 490, 394, 0.26, 457, 986), ('newT07_03', 822, 394, 0.22, 510, 844)), 202: (('prince_profile', 505, 393, 0.39, 360, 680), ('fox_serious', 850, 393, 0.32, 360, 680)), 217: (('switchman', 445, 399, 0.32, 540, 1015), ('newT04_06', 670, 397, 0.226, 526, 1008))}.items():
                if all(x[0] in ready14 for x in cast):
                    roster14[book_ids[n-1]]=cast
            if "E03_03" in valid017 and "E03_04" in valid017 and "fox_tears" in ready14:
                for n in (201,202,203):
                    plate_ids[book_ids[n-1]]="EX02-061"
                roster14[book_ids[202]]=(("prince_profile",505,393,.39,360,680),("fox_tears",850,393,.213333,540,1020))
            if "T07_02" in valid017 and "T07_03" in valid017:
                for n in (187,188):plate_ids[book_ids[n-1]]="EX02-031"
            if "insect" in valid017:
                renpy.image("plate leap017",valid017["insect"])
                plate_files["leap017"]=valid017["insect"]
                plate_ids[book_ids[193]]="leap017"
                roster14.pop(book_ids[193],None)
            if "train_return" in ok25:
                # Only move the hand-painted train. The paper stays put.
                train=ok25["train_return"]
                renpy.image("plate passage017",Composite((1280,720),(0,0),Transform(train,crop=(0,480,1280,230),xysize=(1280,720))))
                plate_files["passage017"]=train
                plate_ids[book_ids[213]]="passage017"
        if on25("AUDIO"):
            for lo,hi,key in [(181,188,"U05_01"),(189,193,"U05_02"),(195,200,"U05_03")]:
                if key not in valid017:continue
                tracks11[book_ids[lo-1]]=valid017[key]
                for n in range(lo,hi+1):
                    z=book_ids[n-1]
                    zones11[z]=book_ids[lo-1]
                    amb10.pop(z,None)
                if lo==189:zones11.pop(book_ids[193],None)
            for n,k,gain in [(183, 'F06_02', 0.93), (191, 'F06_03', 0.87), (194, 'F06_04', 1.0), (199, 'F06_05', 0.82), (200, 'F06_06', 0.86), (211, 'F07_01', 0.86), (212, 'F07_03', 0.65), (214, 'F07_04', 0.8), (216, 'F07_05', 0.72), (218, 'F07_06', 0.66), (225, 'F08_01', 1.0), (231, 'F08_02', 0.86), (232, 'F08_03', 0.9), (236, 'F08_04', 0.89), (244, 'F08_05', 0.76), (252, 'F08_06', 0.8)]:
                if k in valid017:
                    fx10[book_ids[n-1]]=valid017[k][6:-4]
                    gains25[valid017[k]]=gain
    if active017:
        stage017()

    # B26 adjustments are scoped to the 017 layer.
    audition26=os017.environ.get("PP26_AB","").upper()
    air26=active017 and on25("AUDIO") and os017.environ.get("PP26_AIR")=="1"
    def configure26():
        if on25("ART"):
            # Match the tree side and seated baseline, keeping each full drawing intact.
            if renpy.loadable(plate_files["EX02-061"]):
                renpy.image("plate right26",Transform(plate_files["EX02-061"],xzoom=-1.0))
                plate_files["right26"]=plate_files["EX02-061"]
                for n,fox in ((187,"newT07_02"),(188,"newT07_03")):
                    if "newT04_03" in ready14 and fox in ready14:
                        plate_ids[book_ids[n-1]]="right26"
                        roster14[book_ids[n-1]]=(("newT04_03",196,364,.416,457,986),(fox,923,363,.374,510,844))
                for n,k,x in ((196,"newT04_03",324),(197,"newT04_04",324),(198,"newT04_04",324)):
                    if k in ready14 and "newT07_03" in ready14:
                        plate_ids[book_ids[n-1]]="EX02-061"
                        roster14[book_ids[n-1]]=((k,x,355,.408,457,986),("newT07_03",931 if n<198 else 891,355,.351,510,844))
            for n,key,mode in [(187,"V21_06","FOX"),(236,"carry","CARRY")]:
                if audition26==mode and key in valid017:
                    tag="alt"+str(n)
                    renpy.image("plate "+tag,valid017[key])
                    plate_files[tag]=valid017[key]
                    plate_ids[book_ids[n-1]]=tag
                    roster14.pop(book_ids[n-1],None)
        if on25("AUDIO"):
            # Never restore a legacy score on the landing or the silent wheat pages.
            for n in (194,201,202,203,204,205,206,207,208,209):
                zones11.pop(book_ids[n-1],None)
            if air26:
                for n in range(204,210):
                    amb10[book_ids[n-1]]=("AMB_air",.6)
            for k,lo,hi in extra26:
                if k not in valid017:continue
                enabled=(audition26==k or audition26==k[:3] and k[:3] in ("U01","U02","U03","U04","F01","F02") or audition26=="OPEN" and k[:3] in ("U01","F01","F02"))
                if not enabled:continue
                if k.startswith("F"):
                    fx10[book_ids[lo-1]]=valid017[k][6:-4]
                else:
                    first=book_ids[lo-1]
                    tracks11[first]=valid017[k]
                    for i in range(lo-1,hi):
                        zones11[book_ids[i]]=first
                        amb10.pop(book_ids[i],None)
    if active017:configure26()

    class Once26(renpy.python.NoRollback):
        page=None
        train=False
        twilight=False
        entered=None
    once26=Once26()
    def page26():
        m=once26
        if renpy.in_rollback() or renpy.is_skipping() or renpy.get_screen("study_card") or main_menu:
            m.entered=None
        if not book_id or not renpy.get_screen("say") or book_id==m.page:return
        m.page=book_id
        m.entered=None
        if not renpy.in_rollback() and not renpy.is_skipping():
            if (book_id==book_ids[213] and not m.train) or (book_id==book_ids[260] and not m.twilight):
                m.entered=clock11.monotonic()
        if book_id==book_ids[213]:m.train=True
        if book_id==book_ids[260]:m.twilight=True
    def loaded26():
        once26.entered=None
        once26.page=book_id
    def animate26():
        return not still35() and once26.entered is not None and once26.page==book_id and not renpy.in_rollback() and not renpy.is_skipping() and clock11.monotonic()-once26.entered<1.5
    if active017 and on25("ART"):
        config.interact_callbacks.append(page26)
        config.after_load_callbacks.append(loaded26)


screen layer017():
    if active017 and on25("ART") and book_id and not renpy.get_screen("study_card"):
        use details29
        if book_id in (book_ids[200],book_ids[201],book_ids[202]) and plate_ids[book_id]=="EX02-061" and "E03_03" in valid017 and "E03_04" in valid017:
            add valid017["E03_03" if book_id in (book_ids[200],book_ids[201]) else "E03_04"] pos (603,225) zoom .178
        if book_id==book_ids[213] and plate_ids[book_id]=="passage017":
            if not animate26():
                add ok25["train_return"] at stopped29
            else:
                add ok25["train_return"] id "rail017" at exit017
