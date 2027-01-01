init 9 python:
    import hashlib as digest_a26
    files_a26 = {'V01_01': ('plates/A25_V01_01_v01.png', '6b0a473f57f00d6a545e0b0491a2166bddb7e25bcc825af3c7987e7842c4b5e0'), 'V01_03': ('plates/A25_V01_03_v01.png', '8d95cc5ace14c4d78e1d999d88a218e5c3376bdca8b0f877ea02fe31d14d8456'), 'V01_04': ('plates/A25_V01_04_v01.png', '1ac641adaee99213a8d52111e3496b2fbc5cc85d4f5b96982eb0d4c82db4aba3'), 'V01_05': ('plates/A25_V01_05_v01.png', 'b896489061321d6af8b7d5b33c39ca226977613b36b3450d972839644f26666d'), 'V01_06': ('plates/A25_V01_06_v01.png', 'f8c37ac58de0b55e6fe83a9394abae020e327b1d280bd2c70a21c0eb95201844'), 'V02_01': ('plates/A25_V02_01_v01.png', '2d73b86ae5f76b8e7e56d191c0bacb7f6550e1850c9c5b8e19e6ff905a606152'), 'V02_02': ('plates/A25_V02_02_v01.png', 'a0565384eaf9afea7ffb926dbd11da8bc21c3e86e9d47bd09e49769ef41494bd'), 'V02_03': ('plates/A25_V02_03_v01.png', 'ffb71efd0c05efff9cb91024e1a4ffa7b429da9ffb67371b1c6309417e601bca'), 'V02_04': ('plates/A25_V02_04_v01.png', '74ffbec050de9037eb9cc8a60fed806a6d43a2ab8d75f8cc1002fc1a8a126e45'), 'V02_05': ('plates/A25_V02_05_v01.png', 'e397fc6228fd5b9f967942cf42165d6c9ccd9c72a12dfb507dcf94c2fe209666'), 'V02_06': ('plates/A25_V02_06_v01.png', '166d935f4d5b16264979bd68cb320b825ea162d70522ae70dfd96623a00f457e'), 'V03_01': ('plates/A25_V03_01_v01.png', 'd7ff30c488981a96e366eca342450b4ae1c383520b176fcc8a044c9baf70973c'), 'V03_02': ('plates/A25_V03_02_v01.png', '6cf7375c5f8d74142ed0ca0e52d6ebdabca75a6dd6006381a072685e5c6d168f'), 'V03_03': ('plates/A25_V03_03_v01.png', '76d28d09f05e00061c05b06d1b68f3b0f39ca1c597e01c94f68e2f2173a522ac'), 'V03_04': ('plates/A25_V03_04_v01.png', '9ad34695f2536eae5a4d12287d7b8ef4658bdeeba4f7360f7df0e26f6b17dea8'), 'V03_05': ('plates/A25_V03_05_v01.png', 'ae8c18b526a38259a7ed81697cbe7e2d10c79ec8958c61b4dec9c362d071349a'), 'V03_06': ('plates/A25_V03_06_v01.png', 'a518a6f4fc527328b589f970a458035a61cd044b40ada16250f967098e226a29'), 'V04_01': ('plates/A25_V04_01_v01.png', '2f7054d207e8ac5408e2a20eae6021a36b6cb9d5e0d9cd2f14949f4eb13793ea'), 'V04_02': ('plates/A25_V04_02_v01.png', 'fe5065e35cc3ded2da24cade04ba6703997acf44f71e48b0ad9a9a189fbd2149'), 'V04_03': ('plates/A25_V04_03_v01.png', '7fa684523e1a81cb45d04311ebb32c198537102f385e6b7a561f74caa486a38e'), 'V04_04': ('plates/A25_V04_04_v01.png', '8fba1fc7423a1a4db7773b0278f0ca954b69eb01beed919a3d40baf815e3b2e6'), 'V04_05': ('plates/A25_V04_05_v01.png', 'ca36d1fbd44425ee2fd40cf782208379e5702f45866ccb18845c12d25572b066'), 'V04_06': ('plates/A25_V04_06_v01.png', '7c334d720d21c2c226f0c1a25f973d8191682f4bbee0070512ff51dd465553f2'), 'V05_01': ('plates/A25_V05_01_v01.png', '00fa5162b53bab965fe0a3a76304fe317a45a5410d49913dfb1ac0ed92ca9cc6'), 'V05_03': ('plates/A25_V05_03_v01.png', '2706cb60dfa33bb7497f7d948fb870cfb4f3bbb758e5f762c704e87963b7be52'), 'V05_04': ('plates/A25_V05_04_v01.png', '7d0ffd2af02c562b3a05c1f9f11933736b767a90adf866f173753c5d713ba162'), 'V05_05': ('plates/A25_V05_05_v01.png', '23505d561a42f580c8aee5d21347fb31bb0774288138fbbeac0c328a9426827e'), 'V05_06': ('plates/A25_V05_06_v01.png', 'e7f964ada49ed6342019fd5e9db54869fcaf8933e6a8016f2afac9fb6ef99d0f'), 'V27_01': ('plates/A25_V27_01_v01.png', 'dacdce4fbd747d249426673991129452f726da480260b4ea8a753bdfcc900182'), 'V27_02': ('plates/A25_V27_02_v01.png', '5c34ce80e5b7b3b440010d247e28c179f9ae2293b8764e6a7fd9bfb636fabfb0'), 'V27_03': ('plates/A25_V27_03_v01.png', 'b011a4f6c02e0f6ea289307337035246085f211b7f2173e07c38551467dbe441'), 'V27_04': ('plates/A25_V27_04_v01.png', 'ceec8658ed7d6f8b67e564dad12644741c81d2bb6e74412575c32de61531b3ed'), 'V27_05': ('plates/A25_V27_05_v01.png', '07315d654509f289d7902bec8442b55a2e6bbaa07443bd439673e518956943ea'), 'V27_06': ('plates/A25_V27_06_v01.png', '9178a93de146383c1aa66b20c23defd12337b61ba76e6a09e7b26eda40eb2f1e'), 'V29_02': ('plates/A25_V29_02_v01.png', '078d82ad7a30b859f96c92f556deb1597b2c005c598027a9acd8ad48dab1d703'), 'V29_03': ('plates/A25_V29_03_v01.png', 'a0cb9f6221ffa77331a4e3eb9f9e0ad2c94380b5c91e7edbf38a4163cd02a0b2'), 'V29_04': ('plates/A25_V29_04_v01.png', '2e41802e8fcd0974551869b68dbb14bae0c51521df7a575f1a1f767b7436620f'), 'V30_02': ('plates/A25_V30_02_v01.png', 'baa1d57a9b7b3799c1b700d72d0219a5065c6a1cc16ffaf7389270588832fca3'), 'V30_05': ('plates/A25_V30_05_v01.png', 'a6bee2bfbf240b4bc6d3e00657112d5a7343ebf801de2f1e18cf90eb0d0683ec'), 'V30_06': ('plates/A25_V30_06_v01.png', '9e527713c2f7214a29af16b8a58ac75e0ad368b0dbde7e2f5bce951bc18350a8'), 'U06_01': ('audio/A25_U06_01_M31_v01.wav', '5aa6ba4ce7f9d15ddf6e5f1747de0af93e42891f5a77c76ddf9999a583a0b640'), 'U06_02': ('audio/A25_U06_02_M32_v01.wav', '04fb165580663fdd8e9f349db2d7f00737a3253c86427b48ac0016e7f7a52ce7'), 'U06_03': ('audio/A25_U06_03_M33_v01.wav', '4d465a977ac77162ac1c8885c7261ed0f47ea9c5ea0c6869be73452180ebf486'), 'H03_03': ('audio/A25_H03_03_v01.wav', '7ff5a884561f1e6f9909252c96aadea0bb19a023ff79e27a4eb9a90d526f96eb'), 'rail': ('audio/A26_joint.wav', '4cd922b575ba616e8cb4796fdb9a36ebaa460c91a55fb550636227d5972e2e38')}
    good_a26 = {}
    variant_a26 = os017.environ.get("PPA26_BED","air" if air26 else "silence")
    def install_a26():
        global air26
        for key,(filename,digest) in files_a26.items():
            try:
                with renpy.file(filename) as inp:
                    if digest_a26.sha256(inp.read()).hexdigest()==digest:
                        good_a26[key]=filename
            except Exception as e:
                renpy.log("A26 %s missing %s"%(key,e))
        if on25("ART"):
            for n,k in [(1, 'V01_01'), (6, 'V01_03'), (7, 'V01_04'), (9, 'V01_05'), (11, 'V01_06'), (16, 'V02_01'), (18, 'V02_02'), (19, 'V02_03'), (20, 'V02_04'), (21, 'V02_05'), (24, 'V02_06'), (27, 'V03_01'), (28, 'V03_02'), (29, 'V03_03'), (30, 'V03_04'), (33, 'V03_05'), (34, 'V03_06'), (36, 'V04_01'), (37, 'V04_02'), (38, 'V04_03'), (39, 'V04_04'), (41, 'V04_05'), (42, 'V04_06'), (45, 'V05_01'), (47, 'V05_03'), (48, 'V05_04'), (50, 'V05_05'), (51, 'V05_06'), (238, 'V27_01'), (239, 'V27_02'), (241, 'V27_03'), (244, 'V27_04'), (246, 'V27_05'), (250, 'V27_06'), (267, 'V29_02'), (268, 'V29_03'), (269, 'V29_04'), (274, 'V30_02'), (280, 'V30_05'), (282, 'V30_06')] + [(236,"carry")]:
                if n in (9,34,280):continue
                img=valid017.get(k) if k=="carry" else good_a26.get(k)
                if not img:continue
                tag="a26p"+str(n)
                renpy.image("plate "+tag,img)
                plate_files[tag]=img
                plate_ids[book_ids[n-1]]=tag
                roster14.pop(book_ids[n-1],None)
            if book_ids[201] in roster14:
                roster14[book_ids[200]]=roster14[book_ids[201]]
            if "newT04_04" in ready14 and "fox_serious" in ready14:
                for n in (208,209):
                    plate_ids[book_ids[n-1]]="EX02-062"
                    roster14[book_ids[n-1]]=(("newT04_04",454,381,.36,457,986),("fox_serious",780,383,.32,360,680))
            for n,sec in [(7,.28),(20,.18),(21,.18),(30,.22),(208,.42),(236,.35),(237,.28),(238,.55),(239,.50),(268,.25),(269,.36),(274,.6),(280,.45),(282,.52)]:
                prev,cur=plate_ids.get(book_ids[n-2]),plate_ids.get(book_ids[n-1])
                if prev and cur and prev!=cur:
                    if (prev,cur) not in plate_fades:plate_fades.append((prev,cur))
                    page_fades18[(book_ids[n-1],prev,cur)]=sec
        if on25("AUDIO"):
            for n in range(201,210):
                amb10.pop(book_ids[n-1],None)
                zones11.pop(book_ids[n-1],None)
            air26=variant_a26=="air" or (variant_a26=="wheat" and "H03_03" in good_a26)
            if air26:
                name="AMB_air" if variant_a26=="air" else good_a26["H03_03"][6:-4]
                for n in range(204,210):
                    amb10[book_ids[n-1]]=(name,.6)
            fx10.pop(book_ids[213],None)
            if "rail" in good_a26:
                fx10[book_ids[213]]=good_a26["rail"][6:-4]
                gains25[good_a26["rail"]]=.84
            for key,lo,hi in (("U06_01",219,224),("U06_02",231,235),("U06_03",239,244)):
                if key not in good_a26:continue
                first=book_ids[lo-1]
                tracks11[first]=good_a26[key]
                for n in range(lo,hi+1):
                    zones11[book_ids[n-1]]=first
                    amb10.pop(book_ids[n-1],None)
    if active017 and os017.environ.get("PPA26","1")=="1":
        install_a26()
