# Chapter entry is a deliberate reread. Resume refreshes only the current cue.
default persistent.quiet46 = True
default persistent.finished46 = False
init 31 python:
    def start46(key):
        reset10()
        clear11("chapter",True)
        log=ledger33()
        i=book_ids.index(key)
        following=set(book_ids[i:])
        log.heard10=log.heard10-following
        log.m1_used=log.m1_used-{zones11.get(page) for page in following}
        log.m1_used=log.m1_used-{"score63_"+name for name,row in data63["score"].items() if int(row["leaves"][0].split("_")[1])>i}
        state10.page=book_ids[i-1] if i else "begin"
    def resume46():
        reset10()
        clear11("resume",True)
        ledger33().m1_used=ledger33().m1_used-{zones11.get(book_target())}
    starts46=[(i+1,k) for i,k in enumerate(book_ids) if k.endswith("_s01_p001")]
    thumbs46={'01': ('plates/A25_V01_01_v01.png', 208), '02': ('a34/A32_W03_05_v01.png', 208), '03': ('plates/A25_V03_02_v01.png', 354), '04': ('plates/A25_V04_01_v01.png', 204), '05': ('plates/A25_V05_04_v01.png', 209), '06': ('a34/A32_W06_01_v01.png', 75), '07': ('a311/A31_W03_02_v01.png', 155), '08': ('a29/A25_V08_03_v01.png', 182), '09': ('a34/A32_W07_03_v01.png', 200), '10': ('plates/A25_V10_01_v01.png', 370), '11': ('plates/A25_V11_03_v01.png', 145), '12': ('a34/A32_W11_02_v01.png', 203), '13': ('plates/A25_V13_02_v01.png', 207), '14': ('a34/A32_W13_01_v01.png', 173), '15': ('plates/A25_V15_02_v01.png', 183), '16': ('plates/EX02-046.png', 193), '17': ('plates/A25_V17_02_v01.png', 0), '18': ('plates/A25_V18_02_v01.png', 76), '19': ('a34/A32_W19_03_v01.png', 0), '20': ('plates/EX02-059.png', 0), '21': ('season017/A25_V21_04_v01.png', 410), '22': ('a34/A32_W26_01_v01.png', 207), '23': ('a34/A32_W28_01_v01.png', 416), '24': ('a311/A31_W07_01_v01.png', 140), '25': ('a34/A32_W31_01_v01.png', 0), '26': ('plates/A23-dusk.png', 416), '27': ('a31/A25_V30_03_v01.png', 231)}
    # No extra click or cutaway. Only the illustration layer dissolves.
    def links46():
        for n,d in {12: 0.71, 26: 0.38, 36: 0.58, 44: 0.42, 52: 0.61, 59: 0.35, 68: 0.78, 78: 0.67, 87: 0.87, 98: 0.39, 106: 0.47, 114: 0.44, 123: 0.54, 133: 0.44, 143: 0.63, 150: 0.54, 160: 0.52, 166: 0.59, 173: 0.75, 181: 0.78, 211: 0.56, 219: 0.43, 226: 0.84, 239: 0.63, 253: 0.79, 273: 0.98}.items():
            prev,pg=book_ids[n-2:n]
            pair=(plate_ids[prev],plate_ids[pg])
            if pair not in plate_fades:plate_fades.append(pair)
            page_fades18[(pg,)+pair]=d
        for n,d in {12: 0.47, 87: 0.53, 133: 0.37, 219: 0.42, 239: 0.49}.items():
            exit37[book_ids[n-1]]=d
        for n,d in {12: 1.19, 78: 1.18, 87: 1.41, 181: 1.52, 211: 1.15, 219: 1.19, 239: 1.46}.items():
            attack37[tracks11[zones11[book_ids[n-1]]]]=d
        for n,d in {11:2.9,67:3.2,77:3.5,86:4.2,180:3.3,210:4.15,238:4.15,252:3.55}.items():
            waits35[n]=max(waits35.get(n,0),d)
    links46()

label chapter46_01:
    $ start46("ch01_s01_p001")
    jump ch01_s01_p001

label chapter46_02:
    $ start46("ch02_s01_p001")
    jump ch02_s01_p001

label chapter46_03:
    $ start46("ch03_s01_p001")
    jump ch03_s01_p001

label chapter46_04:
    $ start46("ch04_s01_p001")
    jump ch04_s01_p001

label chapter46_05:
    $ start46("ch05_s01_p001")
    jump ch05_s01_p001

label chapter46_06:
    $ start46("ch06_s01_p001")
    jump ch06_s01_p001

label chapter46_07:
    $ start46("ch07_s01_p001")
    jump ch07_s01_p001

label chapter46_08:
    $ start46("ch08_s01_p001")
    jump ch08_s01_p001

label chapter46_09:
    $ start46("ch09_s01_p001")
    jump ch09_s01_p001

label chapter46_10:
    $ start46("ch10_s01_p001")
    jump ch10_s01_p001

label chapter46_11:
    $ start46("ch11_s01_p001")
    jump ch11_s01_p001

label chapter46_12:
    $ start46("ch12_s01_p001")
    jump ch12_s01_p001

label chapter46_13:
    $ start46("ch13_s01_p001")
    jump ch13_s01_p001

label chapter46_14:
    $ start46("ch14_s01_p001")
    jump ch14_s01_p001

label chapter46_15:
    $ start46("ch15_s01_p001")
    jump ch15_s01_p001

label chapter46_16:
    $ start46("ch16_s01_p001")
    jump ch16_s01_p001

label chapter46_17:
    $ start46("ch17_s01_p001")
    jump ch17_s01_p001

label chapter46_18:
    $ start46("ch18_s01_p001")
    jump ch18_s01_p001

label chapter46_19:
    $ start46("ch19_s01_p001")
    jump ch19_s01_p001

label chapter46_20:
    $ start46("ch20_s01_p001")
    jump ch20_s01_p001

label chapter46_21:
    $ start46("ch21_s01_p001")
    jump ch21_s01_p001

label chapter46_22:
    $ start46("ch22_s01_p001")
    jump ch22_s01_p001

label chapter46_23:
    $ start46("ch23_s01_p001")
    jump ch23_s01_p001

label chapter46_24:
    $ start46("ch24_s01_p001")
    jump ch24_s01_p001

label chapter46_25:
    $ start46("ch25_s01_p001")
    jump ch25_s01_p001

label chapter46_26:
    $ start46("ch26_s01_p001")
    jump ch26_s01_p001

label chapter46_27:
    $ start46("ch27_s01_p001")
    jump ch27_s01_p001
