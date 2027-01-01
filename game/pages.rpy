# L06. Text from the project ELG PDF. Rebuild with assemble.py.
define book_titles = {'01': ('Le pli du papier', '纸上的折痕', '两幅画的揭示顺序'), '02': ('Les trous de la caisse', '木箱上的小孔', '水量与画羊次序'), '03': ('Le piquet', '木桩', '来处的推断'), '04': ('Un numéro dans le ciel', '天空中的编号', '天文学家两次报告的年份'), '05': ('Deux petites feuilles', '两片小叶子', '幼苗与玫瑰的辨别'), '06': ('La chaise voyageuse', '会旅行的椅子', '日落次数与心情'), '07': ('La clé et les épines', '扳手与花刺', '口套承诺'), '08': ('Une toux légère', '一声轻咳', '花的到来与玻璃罩'), '09': ('Le matin du départ', '动身的早晨', '迁徙与道别'), '10': ('L’heure du roi', '国王的钟点', '日落的时刻及任命'), '11': ('Le chapeau qui salue', '会致意的帽子', '举帽与鼓掌的因果'), '12': ('Les bouteilles vides', '空瓶子', '羞愧的指向'), '13': ('Une erreur d’addition', '一道加法的差错', '商人和星星的所有权'), '14': ('Une minute de repos', '一分钟的休息', '轮转速度与休息办法'), '15': ('Ce que la carte oublie', '地图遗漏的事', '地理学家对短暂的定义'), '16': ('Le tour des lampes', '灯火绕行一周', '点灯顺序与叙述者的夸张'), '17': ('Un anneau sur le sable', '沙上的圆环', '蛇与返回的暗示'), '18': ('Trois pétales', '三片花瓣', '沙漠小花所见的人数'), '19': ('Une voix en retard', '迟来一步的声音', '回声与玫瑰先开口'), '20': ('Le long du mur', '沿着园墙', '玫瑰园与花的唯一性'), '21': ('L’heure du renard', '狐狸的钟点', '驯服、仪式与告别'), '22': ('La cabine de l’aiguilleur', '扳道房', '列车与孩子的方向'), '23': ('Cinquante-trois minutes', '五十三分钟', '药丸的时间单位'), '24': ('Le poids du sommeil', '睡眠的分量', '第八日水尽与黎明的位置'), '25': ('La voix de la poulie', '滑轮的声音', '井与飞机之间的路程及约定'), '26': ('Au pied du mur', '石墙脚下', '周年当晚、墙与蛇'), '27': ('Une courroie oubliée', '忘画的皮带', '六年后与未决的结尾')}
define book_notes = {}
define book_ids = ('ch01_s01_p001', 'ch01_s01_p002', 'ch01_s01_p003', 'ch01_s01_p004', 'ch01_s01_p005', 'ch01_s02_p001', 'ch01_s02_p002', 'ch01_s02_p003', 'ch01_s02_p004', 'ch01_s02_p005', 'ch01_s02_p006', 'ch02_s01_p001', 'ch02_s01_p002', 'ch02_s01_p003', 'ch02_s01_p004', 'ch02_s01_p005', 'ch02_s02_p001', 'ch02_s02_p002', 'ch02_s02_p003', 'ch02_s02_p004', 'ch02_s02_p005', 'ch02_s03_p001', 'ch02_s03_p002', 'ch02_s03_p003', 'ch02_s03_p004', 'ch03_s01_p001', 'ch03_s01_p002', 'ch03_s01_p003', 'ch03_s01_p004', 'ch03_s01_p005', 'ch03_s02_p001', 'ch03_s02_p002', 'ch03_s02_p003', 'ch03_s02_p004', 'ch03_s02_p005', 'ch04_s01_p001', 'ch04_s01_p002', 'ch04_s01_p003', 'ch04_s01_p004', 'ch04_s02_p001', 'ch04_s02_p002', 'ch04_s02_p003', 'ch04_s02_p004', 'ch05_s01_p001', 'ch05_s01_p002', 'ch05_s01_p003', 'ch05_s01_p004', 'ch05_s02_p001', 'ch05_s02_p002', 'ch05_s02_p003', 'ch05_s02_p004', 'ch06_s01_p001', 'ch06_s01_p002', 'ch06_s01_p003', 'ch06_s02_p001', 'ch06_s02_p002', 'ch06_s02_p003', 'ch06_s02_p004', 'ch07_s01_p001', 'ch07_s01_p002', 'ch07_s01_p003', 'ch07_s01_p004', 'ch07_s02_p001', 'ch07_s02_p002', 'ch07_s02_p003', 'ch07_s02_p004', 'ch07_s02_p005', 'ch08_s01_p001', 'ch08_s01_p002', 'ch08_s01_p003', 'ch08_s01_p004', 'ch08_s01_p005', 'ch08_s02_p001', 'ch08_s02_p002', 'ch08_s02_p003', 'ch08_s02_p004', 'ch08_s02_p005', 'ch09_s01_p001', 'ch09_s01_p002', 'ch09_s01_p003', 'ch09_s01_p004', 'ch09_s02_p001', 'ch09_s02_p002', 'ch09_s02_p003', 'ch09_s02_p004', 'ch09_s02_p005', 'ch10_s01_p001', 'ch10_s01_p002', 'ch10_s01_p003', 'ch10_s01_p004', 'ch10_s01_p005', 'ch10_s02_p001', 'ch10_s02_p002', 'ch10_s02_p003', 'ch10_s02_p004', 'ch10_s02_p005', 'ch10_s02_p006', 'ch11_s01_p001', 'ch11_s01_p002', 'ch11_s01_p003', 'ch11_s02_p001', 'ch11_s02_p002', 'ch11_s02_p003', 'ch11_s02_p004', 'ch11_s02_p005', 'ch12_s01_p001', 'ch12_s01_p002', 'ch12_s01_p003', 'ch12_s01_p004', 'ch12_s02_p001', 'ch12_s02_p002', 'ch12_s02_p003', 'ch12_s02_p004', 'ch13_s01_p001', 'ch13_s01_p002', 'ch13_s01_p003', 'ch13_s01_p004', 'ch13_s02_p001', 'ch13_s02_p002', 'ch13_s02_p003', 'ch13_s02_p004', 'ch13_s02_p005', 'ch14_s01_p001', 'ch14_s01_p002', 'ch14_s01_p003', 'ch14_s01_p004', 'ch14_s01_p005', 'ch14_s02_p001', 'ch14_s02_p002', 'ch14_s02_p003', 'ch14_s02_p004', 'ch14_s02_p005', 'ch15_s01_p001', 'ch15_s01_p002', 'ch15_s01_p003', 'ch15_s01_p004', 'ch15_s01_p005', 'ch15_s02_p001', 'ch15_s02_p002', 'ch15_s02_p003', 'ch15_s02_p004', 'ch15_s02_p005', 'ch16_s01_p001', 'ch16_s01_p002', 'ch16_s01_p003', 'ch16_s02_p001', 'ch16_s02_p002', 'ch16_s02_p003', 'ch16_s02_p004', 'ch17_s01_p001', 'ch17_s01_p002', 'ch17_s01_p003', 'ch17_s01_p004', 'ch17_s01_p005', 'ch17_s02_p001', 'ch17_s02_p002', 'ch17_s02_p003', 'ch17_s02_p004', 'ch17_s02_p005', 'ch18_s01_p001', 'ch18_s01_p002', 'ch18_s01_p003', 'ch18_s02_p001', 'ch18_s02_p002', 'ch18_s02_p003', 'ch19_s01_p001', 'ch19_s01_p002', 'ch19_s01_p003', 'ch19_s02_p001', 'ch19_s02_p002', 'ch19_s02_p003', 'ch19_s02_p004', 'ch20_s01_p001', 'ch20_s01_p002', 'ch20_s01_p003', 'ch20_s01_p004', 'ch20_s02_p001', 'ch20_s02_p002', 'ch20_s02_p003', 'ch20_s02_p004', 'ch21_s01_p001', 'ch21_s01_p002', 'ch21_s01_p003', 'ch21_s01_p004', 'ch21_s01_p005', 'ch21_s01_p006', 'ch21_s01_p007', 'ch21_s01_p008', 'ch21_s02_p001', 'ch21_s02_p002', 'ch21_s02_p003', 'ch21_s02_p004', 'ch21_s02_p005', 'ch21_s02_p006', 'ch21_s02_p007', 'ch21_s03_p001', 'ch21_s03_p002', 'ch21_s03_p003', 'ch21_s03_p004', 'ch21_s03_p005', 'ch21_s03_p006', 'ch21_s03_p007', 'ch21_s03_p008', 'ch21_s04_p001', 'ch21_s04_p002', 'ch21_s04_p003', 'ch21_s04_p004', 'ch21_s04_p005', 'ch21_s04_p006', 'ch21_s04_p007', 'ch22_s01_p001', 'ch22_s01_p002', 'ch22_s01_p003', 'ch22_s01_p004', 'ch22_s02_p001', 'ch22_s02_p002', 'ch22_s02_p003', 'ch22_s02_p004', 'ch23_s01_p001', 'ch23_s01_p002', 'ch23_s01_p003', 'ch23_s01_p004', 'ch23_s02_p001', 'ch23_s02_p002', 'ch23_s02_p003', 'ch24_s01_p001', 'ch24_s01_p002', 'ch24_s01_p003', 'ch24_s01_p004', 'ch24_s01_p005', 'ch24_s02_p001', 'ch24_s02_p002', 'ch24_s02_p003', 'ch24_s02_p004', 'ch24_s02_p005', 'ch24_s03_p001', 'ch24_s03_p002', 'ch24_s03_p003', 'ch25_s01_p001', 'ch25_s01_p002', 'ch25_s01_p003', 'ch25_s01_p004', 'ch25_s01_p005', 'ch25_s01_p006', 'ch25_s02_p001', 'ch25_s02_p002', 'ch25_s02_p003', 'ch25_s02_p004', 'ch25_s02_p005', 'ch25_s02_p006', 'ch25_s02_p007', 'ch25_s02_p008', 'ch26_s01_p001', 'ch26_s01_p002', 'ch26_s01_p003', 'ch26_s01_p004', 'ch26_s01_p005', 'ch26_s01_p006', 'ch26_s02_p001', 'ch26_s02_p002', 'ch26_s02_p003', 'ch26_s02_p004', 'ch26_s02_p005', 'ch26_s02_p006', 'ch26_s02_p007', 'ch26_s03_p001', 'ch26_s03_p002', 'ch26_s03_p003', 'ch26_s03_p004', 'ch26_s03_p005', 'ch26_s03_p006', 'ch26_s03_p007', 'ch27_s01_p001', 'ch27_s01_p002', 'ch27_s01_p003', 'ch27_s01_p004', 'ch27_s02_p001', 'ch27_s02_p002', 'ch27_s02_p003', 'ch27_s02_p004', 'ch27_s02_p005', 'ch27_s02_p006')
define book_cast = {'ch01_s01_p001': '我', 'ch01_s01_p002': '我', 'ch01_s01_p003': '我', 'ch01_s01_p004': '我', 'ch01_s01_p005': '先生', 'ch01_s02_p001': '我', 'ch01_s02_p002': '我', 'ch01_s02_p003': '我', 'ch01_s02_p004': '我', 'ch01_s02_p005': '我', 'ch01_s02_p006': '我', 'ch02_s01_p001': '我', 'ch02_s01_p002': '我', 'ch02_s01_p003': '我', 'ch02_s01_p004': '小王子', 'ch02_s01_p005': '我', 'ch02_s02_p001': '我', 'ch02_s02_p002': '小王子', 'ch02_s02_p003': '我', 'ch02_s02_p004': '小王子', 'ch02_s02_p005': '我', 'ch02_s03_p001': '我', 'ch02_s03_p002': '我', 'ch02_s03_p003': '小王子', 'ch02_s03_p004': '我', 'ch03_s01_p001': '我', 'ch03_s01_p002': '小王子', 'ch03_s01_p003': '我', 'ch03_s01_p004': '小王子', 'ch03_s01_p005': '我', 'ch03_s02_p001': '我', 'ch03_s02_p002': '我', 'ch03_s02_p003': '小王子', 'ch03_s02_p004': '我', 'ch03_s02_p005': '小王子', 'ch04_s01_p001': '我', 'ch04_s01_p002': '我', 'ch04_s01_p003': '我', 'ch04_s01_p004': '我', 'ch04_s02_p001': '我', 'ch04_s02_p002': '我', 'ch04_s02_p003': '我', 'ch04_s02_p004': '我', 'ch05_s01_p001': '小王子', 'ch05_s01_p002': '我', 'ch05_s01_p003': '小王子', 'ch05_s01_p004': '我', 'ch05_s02_p001': '小王子', 'ch05_s02_p002': '我', 'ch05_s02_p003': '我', 'ch05_s02_p004': '我', 'ch06_s01_p001': '我', 'ch06_s01_p002': '我', 'ch06_s01_p003': '我', 'ch06_s02_p001': '我', 'ch06_s02_p002': '小王子', 'ch06_s02_p003': '小王子', 'ch06_s02_p004': '我', 'ch07_s01_p001': '我', 'ch07_s01_p002': '小王子', 'ch07_s01_p003': '我', 'ch07_s01_p004': '我', 'ch07_s02_p001': '小王子', 'ch07_s02_p002': '我', 'ch07_s02_p003': '小王子', 'ch07_s02_p004': '我', 'ch07_s02_p005': '我', 'ch08_s01_p001': '我', 'ch08_s01_p002': '我', 'ch08_s01_p003': '我', 'ch08_s01_p004': '玫瑰', 'ch08_s01_p005': '我', 'ch08_s02_p001': '我', 'ch08_s02_p002': '玫瑰', 'ch08_s02_p003': '我', 'ch08_s02_p004': '小王子', 'ch08_s02_p005': '我', 'ch09_s01_p001': '我', 'ch09_s01_p002': '我', 'ch09_s01_p003': '小王子', 'ch09_s01_p004': '我', 'ch09_s02_p001': '我', 'ch09_s02_p002': '玫瑰', 'ch09_s02_p003': '小王子', 'ch09_s02_p004': '玫瑰', 'ch09_s02_p005': '我', 'ch10_s01_p001': '我', 'ch10_s01_p002': '国王', 'ch10_s01_p003': '我', 'ch10_s01_p004': '国王', 'ch10_s01_p005': '我', 'ch10_s02_p001': '小王子', 'ch10_s02_p002': '国王', 'ch10_s02_p003': '我', 'ch10_s02_p004': '我', 'ch10_s02_p005': '小王子', 'ch10_s02_p006': '我', 'ch11_s01_p001': '我', 'ch11_s01_p002': '爱慕虚荣的人', 'ch11_s01_p003': '我', 'ch11_s02_p001': '小王子', 'ch11_s02_p002': '我', 'ch11_s02_p003': '爱慕虚荣的人', 'ch11_s02_p004': '小王子', 'ch11_s02_p005': '我', 'ch12_s01_p001': '我', 'ch12_s01_p002': '我', 'ch12_s01_p003': '小王子', 'ch12_s01_p004': '酒鬼', 'ch12_s02_p001': '小王子', 'ch12_s02_p002': '酒鬼', 'ch12_s02_p003': '我', 'ch12_s02_p004': '我', 'ch13_s01_p001': '我', 'ch13_s01_p002': '商人', 'ch13_s01_p003': '我', 'ch13_s01_p004': '商人', 'ch13_s02_p001': '小王子', 'ch13_s02_p002': '商人', 'ch13_s02_p003': '我', 'ch13_s02_p004': '小王子', 'ch13_s02_p005': '我', 'ch14_s01_p001': '我', 'ch14_s01_p002': '点灯人', 'ch14_s01_p003': '我', 'ch14_s01_p004': '点灯人', 'ch14_s01_p005': '我', 'ch14_s02_p001': '我', 'ch14_s02_p002': '小王子', 'ch14_s02_p003': '点灯人', 'ch14_s02_p004': '我', 'ch14_s02_p005': '我', 'ch15_s01_p001': '我', 'ch15_s01_p002': '地理学家', 'ch15_s01_p003': '小王子', 'ch15_s01_p004': '我', 'ch15_s01_p005': '地理学家', 'ch15_s02_p001': '我', 'ch15_s02_p002': '地理学家', 'ch15_s02_p003': '小王子', 'ch15_s02_p004': '我', 'ch15_s02_p005': '我', 'ch16_s01_p001': '我', 'ch16_s01_p002': '我', 'ch16_s01_p003': '我', 'ch16_s02_p001': '我', 'ch16_s02_p002': '我', 'ch16_s02_p003': '我', 'ch16_s02_p004': '我', 'ch17_s01_p001': '我', 'ch17_s01_p002': '我', 'ch17_s01_p003': '小王子', 'ch17_s01_p004': '蛇', 'ch17_s01_p005': '我', 'ch17_s02_p001': '小王子', 'ch17_s02_p002': '蛇', 'ch17_s02_p003': '我', 'ch17_s02_p004': '蛇', 'ch17_s02_p005': '我', 'ch18_s01_p001': '我', 'ch18_s01_p002': '小王子', 'ch18_s01_p003': '沙漠小花', 'ch18_s02_p001': '我', 'ch18_s02_p002': '沙漠小花', 'ch18_s02_p003': '我', 'ch19_s01_p001': '我', 'ch19_s01_p002': '小王子', 'ch19_s01_p003': '我', 'ch19_s02_p001': '我', 'ch19_s02_p002': '小王子', 'ch19_s02_p003': '回声', 'ch19_s02_p004': '我', 'ch20_s01_p001': '我', 'ch20_s01_p002': '我', 'ch20_s01_p003': '小王子', 'ch20_s01_p004': '我', 'ch20_s02_p001': '我', 'ch20_s02_p002': '我', 'ch20_s02_p003': '小王子', 'ch20_s02_p004': '我', 'ch21_s01_p001': '我', 'ch21_s01_p002': '小王子', 'ch21_s01_p003': '狐狸', 'ch21_s01_p004': '小王子', 'ch21_s01_p005': '狐狸', 'ch21_s01_p006': '小王子', 'ch21_s01_p007': '我', 'ch21_s01_p008': '我', 'ch21_s02_p001': '狐狸', 'ch21_s02_p002': '我', 'ch21_s02_p003': '狐狸', 'ch21_s02_p004': '小王子', 'ch21_s02_p005': '狐狸', 'ch21_s02_p006': '我', 'ch21_s02_p007': '我', 'ch21_s03_p001': '狐狸', 'ch21_s03_p002': '小王子', 'ch21_s03_p003': '狐狸', 'ch21_s03_p004': '我', 'ch21_s03_p005': '我', 'ch21_s03_p006': '狐狸', 'ch21_s03_p007': '小王子', 'ch21_s03_p008': '我', 'ch21_s04_p001': '我', 'ch21_s04_p002': '小王子', 'ch21_s04_p003': '我', 'ch21_s04_p004': '我', 'ch21_s04_p005': '狐狸', 'ch21_s04_p006': '狐狸', 'ch21_s04_p007': '我', 'ch22_s01_p001': '我', 'ch22_s01_p002': '扳道工', 'ch22_s01_p003': '小王子', 'ch22_s01_p004': '我', 'ch22_s02_p001': '小王子', 'ch22_s02_p002': '扳道工', 'ch22_s02_p003': '小王子', 'ch22_s02_p004': '我', 'ch23_s01_p001': '我', 'ch23_s01_p002': '商人', 'ch23_s01_p003': '小王子', 'ch23_s01_p004': '商人', 'ch23_s02_p001': '我', 'ch23_s02_p002': '小王子', 'ch23_s02_p003': '我', 'ch24_s01_p001': '我', 'ch24_s01_p002': '我', 'ch24_s01_p003': '小王子', 'ch24_s01_p004': '我', 'ch24_s01_p005': '小王子', 'ch24_s02_p001': '我', 'ch24_s02_p002': '我', 'ch24_s02_p003': '小王子', 'ch24_s02_p004': '我', 'ch24_s02_p005': '我', 'ch24_s03_p001': '我', 'ch24_s03_p002': '我', 'ch24_s03_p003': '我', 'ch25_s01_p001': '我', 'ch25_s01_p002': '我', 'ch25_s01_p003': '小王子', 'ch25_s01_p004': '我', 'ch25_s01_p005': '我', 'ch25_s01_p006': '我', 'ch25_s02_p001': '小王子', 'ch25_s02_p002': '我', 'ch25_s02_p003': '我', 'ch25_s02_p004': '小王子', 'ch25_s02_p005': '我', 'ch25_s02_p006': '我', 'ch25_s02_p007': '小王子', 'ch25_s02_p008': '我', 'ch26_s01_p001': '我', 'ch26_s01_p002': '小王子', 'ch26_s01_p003': '我', 'ch26_s01_p004': '小王子', 'ch26_s01_p005': '我', 'ch26_s01_p006': '我', 'ch26_s02_p001': '小王子', 'ch26_s02_p002': '我', 'ch26_s02_p003': '小王子', 'ch26_s02_p004': '我', 'ch26_s02_p005': '小王子', 'ch26_s02_p006': '我', 'ch26_s02_p007': '小王子', 'ch26_s03_p001': '我', 'ch26_s03_p002': '我', 'ch26_s03_p003': '小王子', 'ch26_s03_p004': '我', 'ch26_s03_p005': '小王子', 'ch26_s03_p006': '我', 'ch26_s03_p007': '我', 'ch27_s01_p001': '我', 'ch27_s01_p002': '我', 'ch27_s01_p003': '我', 'ch27_s01_p004': '我', 'ch27_s02_p001': '我', 'ch27_s02_p002': '我', 'ch27_s02_p003': '我', 'ch27_s02_p004': '我', 'ch27_s02_p005': '我', 'ch27_s02_p006': '我'}
default part06 = 1
default leaf06 = ""
default persistent.leaf06 = None
define leafcounts06 = {'dedication': 8, 'ch01_s01_p001': 1, 'ch01_s01_p002': 3, 'ch01_s01_p003': 2, 'ch01_s01_p004': 1, 'ch01_s01_p005': 1, 'ch01_s02_p001': 1, 'ch01_s02_p002': 2, 'ch01_s02_p003': 6, 'ch01_s02_p004': 3, 'ch01_s02_p005': 4, 'ch01_s02_p006': 4, 'ch02_s01_p001': 1, 'ch02_s01_p002': 3, 'ch02_s01_p003': 3, 'ch02_s01_p004': 2, 'ch02_s01_p005': 13, 'ch02_s02_p001': 8, 'ch02_s02_p002': 2, 'ch02_s02_p003': 2, 'ch02_s02_p004': 2, 'ch02_s02_p005': 2, 'ch02_s03_p001': 2, 'ch02_s03_p002': 2, 'ch02_s03_p003': 3, 'ch02_s03_p004': 2, 'ch03_s01_p001': 2, 'ch03_s01_p002': 3, 'ch03_s01_p003': 2, 'ch03_s01_p004': 2, 'ch03_s01_p005': 3, 'ch03_s02_p001': 5, 'ch03_s02_p002': 7, 'ch03_s02_p003': 3, 'ch03_s02_p004': 2, 'ch03_s02_p005': 1, 'ch04_s01_p001': 5, 'ch04_s01_p002': 2, 'ch04_s01_p003': 2, 'ch04_s01_p004': 3, 'ch04_s02_p001': 5, 'ch04_s02_p002': 12, 'ch04_s02_p003': 10, 'ch04_s02_p004': 4, 'ch05_s01_p001': 7, 'ch05_s01_p002': 3, 'ch05_s01_p003': 4, 'ch05_s01_p004': 10, 'ch05_s02_p001': 2, 'ch05_s02_p002': 5, 'ch05_s02_p003': 1, 'ch05_s02_p004': 8, 'ch06_s01_p001': 4, 'ch06_s01_p002': 4, 'ch06_s01_p003': 2, 'ch06_s02_p001': 2, 'ch06_s02_p002': 1, 'ch06_s02_p003': 2, 'ch06_s02_p004': 2, 'ch07_s01_p001': 2, 'ch07_s01_p002': 3, 'ch07_s01_p003': 4, 'ch07_s01_p004': 4, 'ch07_s02_p001': 3, 'ch07_s02_p002': 13, 'ch07_s02_p003': 13, 'ch07_s02_p004': 2, 'ch07_s02_p005': 4, 'ch08_s01_p001': 4, 'ch08_s01_p002': 3, 'ch08_s01_p003': 4, 'ch08_s01_p004': 3, 'ch08_s01_p005': 5, 'ch08_s02_p001': 7, 'ch08_s02_p002': 1, 'ch08_s02_p003': 5, 'ch08_s02_p004': 5, 'ch08_s02_p005': 4, 'ch09_s01_p001': 1, 'ch09_s01_p002': 2, 'ch09_s01_p003': 4, 'ch09_s01_p004': 2, 'ch09_s02_p001': 3, 'ch09_s02_p002': 4, 'ch09_s02_p003': 3, 'ch09_s02_p004': 3, 'ch09_s02_p005': 2, 'ch10_s01_p001': 3, 'ch10_s01_p002': 5, 'ch10_s01_p003': 2, 'ch10_s01_p004': 4, 'ch10_s01_p005': 16, 'ch10_s02_p001': 7, 'ch10_s02_p002': 6, 'ch10_s02_p003': 8, 'ch10_s02_p004': 13, 'ch10_s02_p005': 6, 'ch10_s02_p006': 2, 'ch11_s01_p001': 4, 'ch11_s01_p002': 3, 'ch11_s01_p003': 3, 'ch11_s02_p001': 2, 'ch11_s02_p002': 2, 'ch11_s02_p003': 2, 'ch11_s02_p004': 2, 'ch11_s02_p005': 2, 'ch12_s01_p001': 2, 'ch12_s01_p002': 2, 'ch12_s01_p003': 1, 'ch12_s01_p004': 1, 'ch12_s02_p001': 1, 'ch12_s02_p002': 1, 'ch12_s02_p003': 2, 'ch12_s02_p004': 2, 'ch13_s01_p001': 2, 'ch13_s01_p002': 3, 'ch13_s01_p003': 6, 'ch13_s01_p004': 10, 'ch13_s02_p001': 10, 'ch13_s02_p002': 10, 'ch13_s02_p003': 7, 'ch13_s02_p004': 3, 'ch13_s02_p005': 2, 'ch14_s01_p001': 9, 'ch14_s01_p002': 5, 'ch14_s01_p003': 2, 'ch14_s01_p004': 3, 'ch14_s01_p005': 8, 'ch14_s02_p001': 4, 'ch14_s02_p002': 4, 'ch14_s02_p003': 3, 'ch14_s02_p004': 3, 'ch14_s02_p005': 4, 'ch15_s01_p001': 1, 'ch15_s01_p002': 7, 'ch15_s01_p003': 5, 'ch15_s01_p004': 11, 'ch15_s01_p005': 8, 'ch15_s02_p001': 4, 'ch15_s02_p002': 7, 'ch15_s02_p003': 3, 'ch15_s02_p004': 4, 'ch15_s02_p005': 3, 'ch16_s01_p001': 4, 'ch16_s01_p002': 3, 'ch16_s01_p003': 2, 'ch16_s02_p001': 1, 'ch16_s02_p002': 3, 'ch16_s02_p003': 1, 'ch16_s02_p004': 1, 'ch17_s01_p001': 10, 'ch17_s01_p002': 2, 'ch17_s01_p003': 2, 'ch17_s01_p004': 2, 'ch17_s01_p005': 4, 'ch17_s02_p001': 3, 'ch17_s02_p002': 3, 'ch17_s02_p003': 4, 'ch17_s02_p004': 3, 'ch17_s02_p005': 2, 'ch18_s01_p001': 1, 'ch18_s01_p002': 2, 'ch18_s01_p003': 1, 'ch18_s02_p001': 1, 'ch18_s02_p002': 1, 'ch18_s02_p003': 1, 'ch19_s01_p001': 2, 'ch19_s01_p002': 1, 'ch19_s01_p003': 2, 'ch19_s02_p001': 2, 'ch19_s02_p002': 1, 'ch19_s02_p003': 1, 'ch19_s02_p004': 2, 'ch20_s01_p001': 2, 'ch20_s01_p002': 1, 'ch20_s01_p003': 2, 'ch20_s01_p004': 2, 'ch20_s02_p001': 2, 'ch20_s02_p002': 3, 'ch20_s02_p003': 2, 'ch20_s02_p004': 1, 'ch21_s01_p001': 4, 'ch21_s01_p002': 1, 'ch21_s01_p003': 3, 'ch21_s01_p004': 5, 'ch21_s01_p005': 5, 'ch21_s01_p006': 3, 'ch21_s01_p007': 4, 'ch21_s01_p008': 4, 'ch21_s02_p001': 2, 'ch21_s02_p002': 1, 'ch21_s02_p003': 2, 'ch21_s02_p004': 5, 'ch21_s02_p005': 2, 'ch21_s02_p006': 2, 'ch21_s02_p007': 1, 'ch21_s03_p001': 3, 'ch21_s03_p002': 2, 'ch21_s03_p003': 2, 'ch21_s03_p004': 2, 'ch21_s03_p005': 1, 'ch21_s03_p006': 1, 'ch21_s03_p007': 3, 'ch21_s03_p008': 2, 'ch21_s04_p001': 2, 'ch21_s04_p002': 5, 'ch21_s04_p003': 4, 'ch21_s04_p004': 1, 'ch21_s04_p005': 4, 'ch21_s04_p006': 2, 'ch21_s04_p007': 1, 'ch22_s01_p001': 2, 'ch22_s01_p002': 3, 'ch22_s01_p003': 1, 'ch22_s01_p004': 2, 'ch22_s02_p001': 3, 'ch22_s02_p002': 4, 'ch22_s02_p003': 2, 'ch22_s02_p004': 1, 'ch23_s01_p001': 2, 'ch23_s01_p002': 1, 'ch23_s01_p003': 1, 'ch23_s01_p004': 1, 'ch23_s02_p001': 1, 'ch23_s02_p002': 1, 'ch23_s02_p003': 1, 'ch24_s01_p001': 2, 'ch24_s01_p002': 4, 'ch24_s01_p003': 2, 'ch24_s01_p004': 2, 'ch24_s01_p005': 1, 'ch24_s02_p001': 2, 'ch24_s02_p002': 6, 'ch24_s02_p003': 6, 'ch24_s02_p004': 4, 'ch24_s02_p005': 2, 'ch24_s03_p001': 4, 'ch24_s03_p002': 3, 'ch24_s03_p003': 1, 'ch25_s01_p001': 6, 'ch25_s01_p002': 1, 'ch25_s01_p003': 1, 'ch25_s01_p004': 3, 'ch25_s01_p005': 3, 'ch25_s01_p006': 11, 'ch25_s02_p001': 3, 'ch25_s02_p002': 7, 'ch25_s02_p003': 2, 'ch25_s02_p004': 3, 'ch25_s02_p005': 4, 'ch25_s02_p006': 3, 'ch25_s02_p007': 2, 'ch25_s02_p008': 1, 'ch26_s01_p001': 4, 'ch26_s01_p002': 4, 'ch26_s01_p003': 1, 'ch26_s01_p004': 3, 'ch26_s01_p005': 5, 'ch26_s01_p006': 5, 'ch26_s02_p001': 2, 'ch26_s02_p002': 6, 'ch26_s02_p003': 7, 'ch26_s02_p004': 10, 'ch26_s02_p005': 3, 'ch26_s02_p006': 14, 'ch26_s02_p007': 3, 'ch26_s03_p001': 7, 'ch26_s03_p002': 3, 'ch26_s03_p003': 10, 'ch26_s03_p004': 2, 'ch26_s03_p005': 5, 'ch26_s03_p006': 2, 'ch26_s03_p007': 1, 'ch27_s01_p001': 2, 'ch27_s01_p002': 2, 'ch27_s01_p003': 1, 'ch27_s01_p004': 3, 'ch27_s02_p001': 2, 'ch27_s02_p002': 3, 'ch27_s02_p003': 4, 'ch27_s02_p004': 2, 'ch27_s02_p005': 3, 'ch27_s02_p006': 1}
define cards06 = {'leaf06_2_1': [('un serpent boa', '一条蟒蛇', '叙述者先介绍书中的画。', 'un 是阳性单数不定冠词。后面的 qui 指这条蛇。')], 'leaf06_4_1': [('faisait peur', '使人害怕', '画画的孩子想知道大人看了害不害怕。', 'faire peur à quelqu’un 表示使某人害怕。leur 代替 à ces grandes personnes。')], 'leaf06_11_2': [('à sa portée', '在他理解的范围内', '叙述者迁就大人能谈的话题。', 'se mettre à la portée de 表示使自己说的话便于对方理解。')], 'leaf06_14_3': [('au lever du jour', '天刚亮时', '第一夜之后，小小的声音响起。', 'au 是 à 和 le 的缩合。lever 在这里是名词。')], 'leaf06_15_1': [('un mouton', '一只羊', '孩子的请求用了简短的命令式。', 'dessine-moi 中 moi 表示给我。肯定命令式中代词放在动词后。')], 'leaf06_18_1': [('très encombrant', '很占地方', '大象对于小小的家太大了。', 'encombrant 随阳性单数名词 éléphant 用阳性单数。')], 'leaf06_26_1': [('Il me fallut longtemps', '我花了很长时间', '很久以后来处才渐渐明朗。', 'fallut 是无人称动词 falloir 的简单过去时。me 表示谁需要这段时间。')], 'leaf06_30_2': [('au sérieux', '认真对待', '飞行员希望别人认真看待自己的不幸。', 'prendre quelque chose au sérieux 是固定搭配。')], 'leaf06_35_1': [('Droit devant soi', '一直往前', '末句从自家星球说到一般的情形。', 'soi 和泛指的 on 相呼应。')], 'leaf06_37_2': [('au télescope', '用望远镜', '这里指借助仪器观察。', 'a été aperçu 是复合过去时的被动语态。')], 'leaf06_38_2': [('à cause de', '由于', '衣着影响了听众的判断。', 'à cause de 后接名词，常引出不利的原因。')], 'leaf06_40_2': [('les grandes personnes', '大人们', '这是孩子眼里对成年人的称呼。', 'personne 是阴性名词。grandes 使用阴性复数。')], 'leaf06_46_1': [('avant de grandir', '长大以前', '小王子说大树也有很小的时候。', 'avant de 接不定式，动作主体与主句一致。')], 'leaf06_48_2': [('la toilette', '梳洗', '同一个词先说人，再说星球。', 'faire la toilette de 把梳洗的动作移到星球上。')], 'leaf06_53_1': [('il faut attendre', '得等一等', '对话中反复追问等什么。', 'il faut 后接不定式，表示有必要做某事。')], 'leaf06_54_2': [('Il suffirait', '只要……就行', '叙述者设想一分钟赶到法国。', 'suffirait 是条件式现在时，表示设想。')], 'leaf06_58_2': [('ne répondit pas', '没有回答', '问句之后留下一句极短的叙述。', 'répondit 是 répondre 的简单过去时。ne 和 pas 围住动词。')], 'leaf06_61_1': [('à quoi servent-elles', '它们有什么用', '问过一次，小王子又追问。', 'servir à 表示派什么用场。elles 回指 épines。')], 'leaf06_61_2': [('dévisser', '拧松', '注意修发动机与孩子问话的对照。', 'essayer de 后接不定式，表示尝试做某事。')], 'leaf06_63_3': [('se rassurent', '让自己安心', '孩子把刺看作花儿给自己壮胆的办法。', 'se rassurer 是代词式动词，主语为 elles。')], 'leaf06_69_3': [('un bouton énorme', '一个硕大的花苞', 'bouton 在植物语境里指花苞。', 'énorme 以元音字母 e 结尾，阴阳性形式相同。')], 'leaf06_71_2': [('en bâillant', '打着呵欠', '花儿边说边打呵欠。', 'en 加现在分词构成副动词，表示同时进行的动作。')], 'leaf06_76_3': [('J’aurais dû', '我本应该', '回顾当时没有做到的事。', 'devoir 的条件式过去时加不定式可表达事后的遗憾。')], 'leaf06_81_1': [('avec un peu de mélancolie', '带着几分惆怅', '熟悉的活儿有了不同的意味。', 'un peu de 后接表示抽象感情的名词。')], 'leaf06_86_2': [('qu’il la vît', '他看见她', '花儿不愿他看见自己流泪。', 'vît 是 voir 的虚拟式未完成过去时。la 指花儿。')], 'leaf06_90_1': [('Je te l’interdis', '我禁止你这样做', '国王先下禁令。', 'te 指听话人，l’ 代替前文所说的打呵欠这件事。')], 'leaf06_90_3': [('je t’ordonne de bâiller', '我命令你打呵欠', '禁令转眼变成命令。', 'ordonner à quelqu’un de faire 表示命令某人做某事。')], 'leaf06_93_1': [('Si j’ordonnais', '假如我命令', '国王拿将军举例。', 'si 加未完成过去时，与后文条件式 serait 搭配。')], 'leaf06_99_3': [('Frappe tes mains', '拍拍手', '这里说的是把两只手相对拍响。', 'frappe 是第二人称单数命令式。')], 'leaf06_104_1': [('quand même', '即便这样', '虚荣的人仍想受到崇拜。', '这个副词短语在此表达让步。')], 'leaf06_109_1': [('Pour oublier', '为了忘掉', '回答很短，要忘掉什么还没说。', 'pour 加不定式表示目的。')], 'leaf06_110_1': [('le plaignait', '可怜他', '小王子已经同情起酒鬼来。', 'plaignait 是 plaindre 的未完成过去时，le 是宾语。')], 'leaf06_115_2': [('la rallumer', '重新点燃它', '代词指前文的香烟。', '前缀 re- 在这里表示再做一次。')], 'leaf06_118_2': [('que fais-tu', '你拿……做什么', '孩子问星星的用处。', 'que faire de 表示如何处置某物。')], 'leaf06_125_2': [('s’épongea le front', '擦了擦额头', '注意红格子手帕的细节。', '身体部位前用定冠词 le，代词 se 已表明所属。')], 'leaf06_127_4': [('par minute', '每分钟', '星球转得越来越快。', 'par 加单数时间单位表示频率。')], 'leaf06_129_4': [('aussi longtemps que', '长达……之久', '白天的长短取决于意愿。', 'que 后接 tu voudras，voudras 是简单将来时。')], 'leaf06_139_2': [('éphémères', '短暂的', '花与地理书中长久不变的事物相对。', '形容词随 fleurs 用复数。')], 'leaf06_140_3': [('menacée de disparition', '面临消失的危险', '小王子把定义问回自己的花。', 'menacée 与阴性单数主语 ma fleur 配合。')], 'leaf06_145_1': [('venait le tour', '轮到了', '各地的点灯人依次登场。', '时间副词放在句首，名词主语 le tour 位于动词之后。')], 'leaf06_146_1': [('à leur tour', '轮到他们', '接下来登场的是中国和西伯利亚的点灯人。', 'à son tour 随所属者变为 à leur tour。')], 'leaf06_149_1': [('deux fois par an', '每年两次', '这是两极点灯人的工作频率。', 'fois 计次数，par an 指每一年。')], 'leaf06_155_1': [('des difficultés avec', '和……相处有困难', '小王子只轻轻带过与花的纠葛。', 'avoir des difficultés avec 后接遇到困难的对象。')], 'leaf06_158_3': [('si tu regrettes', '如果你想念', '这里指想念自己的星球。', 'si 从句用现在时，主句以 pouvoir 表达可能。')], 'leaf06_161_2': [('poliment', '有礼貌地', '叙述者写出了问话的口气。', '副词 poliment 修饰 demanda。')], 'leaf06_164_1': [('manquent de racines', '缺少根', '花儿用植物的眼光看人。', 'manquer de 后面的复数名词在这里不用冠词。')], 'leaf06_168_1': [('rien que', '只有', '站在高山上，目光所及只有岩石。', 'ne ... rien que 在此把所见限定在一种事物上。')], 'leaf06_172_2': [('la première', '头一个', '花儿总是先开口。', 'première 用阴性单数，指前文的花。')], 'leaf06_176_1': [('stupéfait', '惊愕不已', '这是小王子发问时的神情。', '形容词与主语 il 配合，使用阳性单数。')], 'leaf06_177_1': [('de son espèce', '属于她这一种', '花儿曾说同类只有她一个。', 'avait raconté 是愈过去时，先于眼前的发现。')], 'leaf06_178_3': [('elle se laisserait', '她会任由自己', '这里是小王子设想的情景。', 'laisserait 是条件式现在时，表示假想的结果。')], 'leaf06_183_1': [('apprivoisé', '被驯服', '狐狸说自己还没有被驯服。', 'être 加过去分词在这里说的是所处的状态。')], 'leaf06_183_3': [('apprivoiser', '驯服', '孩子第一次追问这个词的意思。', '引号中保留动词不定式，用来谈论这个词本身。')], 'leaf06_191_1': [('me fera souvenir de toi', '会让我想起你', '麦子的颜色从此有了意义。', 'fera 是 faire 的简单将来时，后接不定式。')], 'leaf06_198_2': [('un rite', '一种仪式', '狐狸举猎人每星期跳舞的例子。', 'un 表示阳性单数。rite 使某个时刻有别于其他时刻。')], 'leaf06_209_2': [('responsable de', '对……负有责任', '狐狸把责任说到小王子和玫瑰身上。', 'être responsable de 后接所负责的人或事物。')], 'leaf06_212_1': [('par paquets de mille', '每一千人一批', '扳道工把旅客分成一批一批。', 'mille 作数词时不变。')], 'leaf06_217_2': [('si on la leur enlève', '如果有人把它从他们手中拿走', 'la 指布娃娃，leur 指孩子们。', '直接宾语代词 la 放在间接宾语代词 leur 前。')], 'leaf06_220_1': [('par semaine', '每星期', '商人说的是药丸的服用频率。', 'une 代替前面的阴性单数名词 pilule。')], 'leaf06_222_1': [('On épargne', '能省下', '说的是每周省下多少时间。', 'on 泛指人，谓语用第三人称单数。')], 'leaf06_227_2': [('je serais heureux', '我会很高兴', '飞行员也想慢慢走向泉水。', 'serais 是 être 的条件式现在时，和 si je pouvais 呼应。')], 'leaf06_230_1': [('cherchons', '咱们找找吧', '小王子提议两人一起去找。', '第一人称复数命令式包含说话人自己。')], 'leaf06_233_6': [('qu’il cache un puits', '它藏着一口井', 'il 指沙漠。', 'ce qui 作主语，后面的 c’est 引出答案。')], 'leaf06_242_2': [('jusqu’à la margelle', '一直到井栏', '水桶被缓缓提上来。', 'jusqu’à 标明动作抵达的终点。')], 'leaf06_245_1': [('que tu tiennes', '你得遵守', 'tenir sa promesse 表示履行诺言。', 'il faut que 后用虚拟式。tiennes 来自 tenir。')], 'leaf06_250_1': [('à cause', '因为', '飞行员试探着猜测原因。', '介词短语 à cause de 中的 de 与 le 合成 du。')], 'leaf06_258_1': [('juste à temps', '正好来得及', '飞行员赶到墙边接住孩子。', 'pour 后接不定式 recevoir，交代赶上做什么。')], 'leaf06_259_1': [('que tu aies trouvé', '你已经找到了', '小王子为飞行员修好机器而高兴。', 'être content que 后用虚拟式。aies trouvé 是虚拟式过去时。')], 'leaf06_270_2': [('j’en suis responsable', '我得对她负责', '孩子说起自己的花。', 'en 代替 de 加前文提到的 ma fleur。')], 'leaf06_275_1': [('écouter les étoiles', '听星星', '这里的感官动词是听。', 'aimer 直接接不定式 écouter。')], 'leaf06_276_2': [('la courroie de cuir', '皮带', '飞行员想起了口套上遗漏的东西。', 'de cuir 说明材料。y 代指在口套上。')], 'leaf06_279_3': [('a-t-il mangé', '它到底吃了没有', '问题留给仰望天空的人。', '复合过去时疑问倒装，助动词 a 与 il 之间加连音的 t。')]}
define heads06 = {'01': 'PREMIER CHAPITRE', '02': 'CHAPITRE II', '03': 'CHAPITRE III', '04': 'CHAPITRE IV', '05': 'CHAPITRE V', '06': 'CHAPITRE VI', '07': 'CHAPITRE VII', '08': 'CHAPITRE VIII', '09': 'CHAPITRE IX', '10': 'CHAPITRE X', '11': 'CHAPITRE XI', '12': 'CHAPITRE XII', '13': 'CHAPITRE XIII', '14': 'CHAPITRE XIV', '15': 'CHAPITRE XV', '16': 'CHAPITRE XVI', '17': 'CHAPITRE XVII', '18': 'CHAPITRE XVIII', '19': 'CHAPITRE XIX', '20': 'CHAPITRE XX', '21': 'CHAPITRE XXI', '22': 'CHAPITRE XXII', '23': 'CHAPITRE XXIII', '24': 'CHAPITRE XXIV', '25': 'CHAPITRE XXV', '26': 'CHAPITRE XXVI', '27': 'CHAPITRE XXVII'}
label dedication:
    $ book_id = None
    scene bg title
label leaf06_0_1:
    $ book_id, part06, leaf06 = (None, 1, 'leaf06_0_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}À LÉON WERTH{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}献给莱昂·韦尔特{/layer}" id say_dedication
label leaf06_0_2:
    $ book_id, part06, leaf06 = (None, 2, 'leaf06_0_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je demande pardon aux enfants d’avoir dédié ce livre à une grande personne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我把这本书献给了一位大人，请孩子们原谅。{/layer}" id say_leaf06_0_2
label leaf06_0_3:
    $ book_id, part06, leaf06 = (None, 3, 'leaf06_0_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai une excuse sérieuse : cette grande personne est le meilleur ami que j’ai au monde.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我有个很要紧的理由。这位大人是我在世上最好的朋友。{/layer}" id say_leaf06_0_3
label leaf06_0_4:
    $ book_id, part06, leaf06 = (None, 4, 'leaf06_0_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai une autre excuse : cette grande personne peut tout comprendre, même les livres pour enfants.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我还有个理由。这位大人什么都懂，连写给孩子们的书也懂。{/layer}" id say_leaf06_0_4
label leaf06_0_5:
    $ book_id, part06, leaf06 = (None, 5, 'leaf06_0_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai une troisième excuse : cette grande personne habite la France où elle a faim et froid. Elle a bien besoin d’être consolée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我有第三个理由。这位大人住在法国，在那里挨饿受冻。他很需要有人安慰他。{/layer}" id say_leaf06_0_5
label leaf06_0_6:
    $ book_id, part06, leaf06 = (None, 6, 'leaf06_0_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Si toutes ces excuses ne suffisent pas, je veux bien dédier ce livre à l’enfant qu’a été autrefois cette grande personne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}要是这些理由加起来还不够，我就把这本书献给从前还是个孩子的那位大人好了。{/layer}" id say_leaf06_0_6
label leaf06_0_7:
    $ book_id, part06, leaf06 = (None, 7, 'leaf06_0_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Toutes les grandes personnes ont d’abord été des enfants. (Mais peu d’entre elles s’en souviennent.) Je corrige donc ma dédicace :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所有的大人起初都是孩子。（可是很少有大人记得这件事。）所以我把献词改一改：{/layer}" id say_leaf06_0_7
label leaf06_0_8:
    $ book_id, part06, leaf06 = (None, 8, 'leaf06_0_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}À LÉON WERTH\nQUAND IL ÉTAIT PETIT GARÇON{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}献给莱昂·韦尔特\n在他还是个小男孩的时候{/layer}" id say_leaf06_0_8
    $ new10()
    $ fresh11()
label ch01_s01_p001:
    if not book_id:
        scene paper_b05
label leaf06_1_1:
    $ book_id, part06, leaf06 = ('ch01_s01_p001', 1, 'leaf06_1_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Lorsque j’avais six ans j’ai vu, une fois, une magnifique image, dans un livre sur la Forêt Vierge qui s’appelait « Histoires Vécues ».{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我六岁那年，有一回，在一本讲原始森林的书里看到一幅精彩的图画。书名叫《亲历的故事》。{/layer}" id say_ch01_s01_p001
label ch01_s01_p002:
label leaf06_2_1:
    $ book_id, part06, leaf06 = ('ch01_s01_p002', 1, 'leaf06_2_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ça représentait un serpent boa qui avalait un fauve. Voilà la copie du dessin.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}画的是一条蟒蛇正在吞一头猛兽。我照着画了下来。{/layer}" id say_ch01_s01_p002
label leaf06_2_2:
    $ book_id, part06, leaf06 = ('ch01_s01_p002', 2, 'leaf06_2_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}On disait dans le livre : « Les serpents boas avalent leur proie tout entière, sans la mâcher.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}书上说：“蟒蛇把猎物整个儿吞下去，嚼也不嚼。{/layer}" id say_leaf06_2_2
label leaf06_2_3:
    $ book_id, part06, leaf06 = ('ch01_s01_p002', 3, 'leaf06_2_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ensuite ils ne peuvent plus bouger et ils dorment pendant les six mois de leur digestion. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}随后它们就动弹不得了。消化要用六个月，这六个月它们一直睡觉。”{/layer}" id say_leaf06_2_3
label ch01_s01_p003:
label leaf06_3_1:
    $ book_id, part06, leaf06 = ('ch01_s01_p003', 1, 'leaf06_3_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai alors beaucoup réfléchi sur les aventures de la jungle et, à mon tour, j’ai réussi,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我想了许久，想丛林里的种种奇遇。后来我也试着画了起来，{/layer}" id say_ch01_s01_p003
label leaf06_3_2:
    $ book_id, part06, leaf06 = ('ch01_s01_p003', 2, 'leaf06_3_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}avec un crayon de couleur, à tracer mon premier dessin. Mon dessin numéro 1. Il était comme ça :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}用彩色铅笔，终于画出了我的第一幅画。我的一号画。是这样的：{/layer}" id say_leaf06_3_2
label ch01_s01_p004:
label leaf06_4_1:
    $ book_id, part06, leaf06 = ('ch01_s01_p004', 1, 'leaf06_4_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai montré mon chef-d’œuvre aux grandes personnes et je leur ai demandé si mon dessin leur faisait peur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我把我的杰作拿给大人们看，问他们看了害不害怕。{/layer}" id say_ch01_s01_p004
label ch01_s01_p005:
label leaf06_5_1:
    $ book_id, part06, leaf06 = ('ch01_s01_p005', 1, 'leaf06_5_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles m’ont répondu : « Pourquoi un chapeau ferait-il peur ? »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们回答我：“一顶帽子有什么可怕的？”{/layer}" id say_ch01_s01_p005
label ch01_s02_p001:
label leaf06_6_1:
    $ book_id, part06, leaf06 = ('ch01_s02_p001', 1, 'leaf06_6_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mon dessin ne représentait pas un chapeau. Il représentait un serpent boa qui digérait un éléphant.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我画的可不是帽子。我画的是一条正在消化大象的蟒蛇。{/layer}" id say_ch01_s02_p001
label ch01_s02_p002:
label leaf06_7_1:
    $ book_id, part06, leaf06 = ('ch01_s02_p002', 1, 'leaf06_7_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai alors dessiné l’intérieur du serpent boa, afin que les grandes personnes puissent comprendre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我又画出了蟒蛇肚子里的情形，好让大人们看明白。{/layer}" id say_ch01_s02_p002
label leaf06_7_2:
    $ book_id, part06, leaf06 = ('ch01_s02_p002', 2, 'leaf06_7_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles ont toujours besoin d’explications. Mon dessin numéro 2 était comme ça :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}什么事都得给他们解释。我的二号画是这样的：{/layer}" id say_leaf06_7_2
label ch01_s02_p003:
label leaf06_8_1:
    $ book_id, part06, leaf06 = ('ch01_s02_p003', 1, 'leaf06_8_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les grandes personnes m’ont conseillé de laisser de côté les dessins de serpents boas ouverts ou fermés,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}大人们劝我，把那些剖开了的、没剖开的蟒蛇图都搁到一边去，{/layer}" id say_ch01_s02_p003
label leaf06_8_2:
    $ book_id, part06, leaf06 = ('ch01_s02_p003', 2, 'leaf06_8_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et de m’intéresser plutôt à la géographie, à l’histoire, au calcul et à la grammaire.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}还是多关心关心地理、历史、算术和语法的好。{/layer}" id say_leaf06_8_2
label leaf06_8_3:
    $ book_id, part06, leaf06 = ('ch01_s02_p003', 3, 'leaf06_8_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est ainsi que j’ai abandonné, à l’âge de six ans, une magnifique carrière de peintre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就这样，才六岁，我便放弃了画家这份大有前途的职业。{/layer}" id say_leaf06_8_3
label leaf06_8_4:
    $ book_id, part06, leaf06 = ('ch01_s02_p003', 4, 'leaf06_8_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’avais été découragé par l’insuccès de mon dessin numéro 1 et de mon dessin numéro 2.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的一号画和二号画都没成功，叫我泄了气。{/layer}" id say_leaf06_8_4
label leaf06_8_5:
    $ book_id, part06, leaf06 = ('ch01_s02_p003', 5, 'leaf06_8_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les grandes personnes ne comprennent jamais rien toutes seules, et c’est fatigant,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}大人们靠自己从来什么也弄不明白，可要一遍又一遍地给他们解释，{/layer}" id say_leaf06_8_5
label leaf06_8_6:
    $ book_id, part06, leaf06 = ('ch01_s02_p003', 6, 'leaf06_8_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}pour les enfants, de toujours et toujours leur donner des explications.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}对孩子们来说，实在太累了。{/layer}" id say_leaf06_8_6
label ch01_s02_p004:
label leaf06_9_1:
    $ book_id, part06, leaf06 = ('ch01_s02_p004', 1, 'leaf06_9_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai donc dû choisir un autre métier et j’ai appris à piloter des avions. J’ai volé un peu partout dans le monde.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我只好另挑一个行当，学会了开飞机。世界各地我差不多都飞过。{/layer}" id say_ch01_s02_p004
label leaf06_9_2:
    $ book_id, part06, leaf06 = ('ch01_s02_p004', 2, 'leaf06_9_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et la géographie, c’est exact, m’a beaucoup servi. Je savais reconnaître, du premier coup d’œil, la Chine de l’Arizona.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}地理倒的确帮了我大忙。我一眼就能分辨出中国和亚利桑那。{/layer}" id say_leaf06_9_2
label leaf06_9_3:
    $ book_id, part06, leaf06 = ('ch01_s02_p004', 3, 'leaf06_9_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est très utile, si l’on est égaré pendant la nuit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}夜里迷了路，这本事很管用。{/layer}" id say_leaf06_9_3
label ch01_s02_p005:
label leaf06_10_1:
    $ book_id, part06, leaf06 = ('ch01_s02_p005', 1, 'leaf06_10_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai ainsi eu, au cours de ma vie, des tas de contacts avec des tas de gens sérieux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这样一来，我这辈子跟许许多多正经人打过许许多多交道。{/layer}" id say_ch01_s02_p005
label leaf06_10_2:
    $ book_id, part06, leaf06 = ('ch01_s02_p005', 2, 'leaf06_10_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai beaucoup vécu chez les grandes personnes. Je les ai vues de très près. Ça n’a pas trop amélioré mon opinion.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我跟大人们一起生活过很久。曾经挨得很近，仔细看过他们。这并没有让他们给我的印象好上多少。{/layer}" id say_leaf06_10_2
label leaf06_10_3:
    $ book_id, part06, leaf06 = ('ch01_s02_p005', 3, 'leaf06_10_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand j’en rencontrais une qui me paraissait un peu lucide,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}每逢遇到一位在我看来还算明白的大人，{/layer}" id say_leaf06_10_3
label leaf06_10_4:
    $ book_id, part06, leaf06 = ('ch01_s02_p005', 4, 'leaf06_10_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}je faisais l’expérience sur elle de mon dessin numéro 1 que j’ai toujours conservé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我就拿一直留着的那幅一号画来试试他。{/layer}" id say_leaf06_10_4
label ch01_s02_p006:
label leaf06_11_1:
    $ book_id, part06, leaf06 = ('ch01_s02_p006', 1, 'leaf06_11_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je voulais savoir si elle était vraiment compréhensive. Mais toujours elle me répondait : « C’est un chapeau. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我想知道他是不是真的懂。可他总是回答我：“这是顶帽子。”{/layer}" id say_ch01_s02_p006
label leaf06_11_2:
    $ book_id, part06, leaf06 = ('ch01_s02_p006', 2, 'leaf06_11_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors je ne lui parlais ni de serpents boas, ni de forêts vierges, ni d’étoiles. Je me mettais à sa portée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我就不跟他谈蟒蛇，不谈原始森林，也不谈星星。我迁就着他，{/layer}" id say_leaf06_11_2
label leaf06_11_3:
    $ book_id, part06, leaf06 = ('ch01_s02_p006', 3, 'leaf06_11_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je lui parlais de bridge, de golf, de politique et de cravates.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}跟他谈桥牌、高尔夫球、政治和领带。{/layer}" id say_leaf06_11_3
label leaf06_11_4:
    $ book_id, part06, leaf06 = ('ch01_s02_p006', 4, 'leaf06_11_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et la grande personne était bien contente de connaître un homme aussi raisonnable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这位大人能结识我这么个通情达理的人，心里可高兴了。{/layer}" id say_leaf06_11_4
label ch02_s01_p001:
label leaf06_12_1:
    $ book_id, part06, leaf06 = ('ch02_s01_p001', 1, 'leaf06_12_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai ainsi vécu seul, sans personne avec qui parler véritablement, jusqu’à une panne dans le désert du Sahara, il y a six ans.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我就这样独自生活，连个能真正谈谈心的人也没有。直到六年前，我在撒哈拉沙漠出了故障。{/layer}" id say_ch02_s01_p001
label ch02_s01_p002:
label leaf06_13_1:
    $ book_id, part06, leaf06 = ('ch02_s01_p002', 1, 'leaf06_13_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quelque chose s’était cassé dans mon moteur. Et comme je n’avais avec moi ni mécanicien, ni passagers,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}发动机里有件东西坏了。身边既没有机械师，也没有乘客，{/layer}" id say_ch02_s01_p002
label leaf06_13_2:
    $ book_id, part06, leaf06 = ('ch02_s01_p002', 2, 'leaf06_13_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}je me préparai à essayer de réussir, tout seul, une réparation difficile.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我只好准备独自试一试，看能不能完成这桩棘手的修理活儿。{/layer}" id say_leaf06_13_2
label leaf06_13_3:
    $ book_id, part06, leaf06 = ('ch02_s01_p002', 3, 'leaf06_13_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’était pour moi une question de vie ou de mort. J’avais à peine de l’eau à boire pour huit jours.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这关系到我的生死。我带的水只勉强够喝八天。{/layer}" id say_leaf06_13_3
label ch02_s01_p003:
label leaf06_14_1:
    $ book_id, part06, leaf06 = ('ch02_s01_p003', 1, 'leaf06_14_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le premier soir je me suis donc endormi sur le sable à mille milles de toute terre habitée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}头一天晚上，我便睡在沙地上，离有人烟的地方足有一千英里。{/layer}" id say_ch02_s01_p003
label leaf06_14_2:
    $ book_id, part06, leaf06 = ('ch02_s01_p003', 2, 'leaf06_14_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’étais bien plus isolé qu’un naufragé sur un radeau au milieu de l’Océan.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就连遇上海难、漂在大洋中央一只木筏上的人，也远没有我这么孤单。{/layer}" id say_leaf06_14_2
label leaf06_14_3:
    $ book_id, part06, leaf06 = ('ch02_s01_p003', 3, 'leaf06_14_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors vous imaginez ma surprise, au lever du jour, quand une drôle de petite voix m’a réveillé. Elle disait :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那么，你们可以想象，天刚亮，一个细细的怪声音把我叫醒时，我有多吃惊。那声音说：{/layer}" id say_leaf06_14_3
label ch02_s01_p004:
label leaf06_15_1:
    $ book_id, part06, leaf06 = ('ch02_s01_p004', 1, 'leaf06_15_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– S’il vous plaît… dessine-moi un mouton !\n– Hein !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“劳驾……给我画只羊吧！”\n“啊？”{/layer}" id say_ch02_s01_p004
label leaf06_15_2:
    $ book_id, part06, leaf06 = ('ch02_s01_p004', 2, 'leaf06_15_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Dessine-moi un mouton…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“给我画只羊……”{/layer}" id say_leaf06_15_2
label ch02_s01_p005:
label leaf06_16_1:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 1, 'leaf06_16_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai sauté sur mes pieds comme si j’avais été frappé par la foudre. J’ai bien frotté mes yeux. J’ai bien regardé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我像挨了个霹雳，一蹦就站了起来。我使劲揉了揉眼睛，仔细一看，{/layer}" id say_ch02_s01_p005
label leaf06_16_2:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 2, 'leaf06_16_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et j’ai vu un petit bonhomme tout à fait extraordinaire qui me considérait gravement.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}看见一个非同寻常的小人儿，正一本正经地打量我。{/layer}" id say_leaf06_16_2
label leaf06_16_3:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 3, 'leaf06_16_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Voilà le meilleur portrait que, plus tard, j’ai réussi à faire de lui.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这是后来我给他画的肖像中，画得最好的一幅。{/layer}" id say_leaf06_16_3
label leaf06_16_4:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 4, 'leaf06_16_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais mon dessin, bien sûr, est beaucoup moins ravissant que le modèle. Ce n’est pas ma faute.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}当然，画远没有本人那么可爱。这可不怪我。{/layer}" id say_leaf06_16_4
label leaf06_16_5:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 5, 'leaf06_16_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’avais été découragé dans ma carrière de peintre par les grandes personnes, à l’âge de six ans,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}六岁那年，大人们就叫我对当画家灰了心，{/layer}" id say_leaf06_16_5
label leaf06_16_6:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 6, 'leaf06_16_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et je n’avais rien appris à dessiner, sauf les boas fermés et les boas ouverts.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}除了从外面看和剖开来看的蟒蛇，我什么也没学会画。{/layer}" id say_leaf06_16_6
label leaf06_16_7:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 7, 'leaf06_16_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je regardai donc cette apparition avec des yeux tout ronds d’étonnement.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所以，望着这个突然冒出来的小人儿，我惊得眼睛都瞪圆了。{/layer}" id say_leaf06_16_7
label leaf06_16_8:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 8, 'leaf06_16_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}N’oubliez pas que je me trouvais à mille milles de toute région habitée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}别忘了，那里离任何有人烟的地方都有一千英里。{/layer}" id say_leaf06_16_8
label leaf06_16_9:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 9, 'leaf06_16_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Or mon petit bonhomme ne me semblait ni égaré, ni mort de fatigue, ni mort de faim, ni mort de soif, ni mort de peur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可我这小人儿既不像迷了路，也不像累得、饿得、渴得或是吓得要死。{/layer}" id say_leaf06_16_9
label leaf06_16_10:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 10, 'leaf06_16_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il n’avait en rien l’apparence d’un enfant perdu au milieu du désert, à mille milles de toute région habitée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他一点儿也不像个在沙漠中央、离人烟一千英里的地方走失了的孩子。{/layer}" id say_leaf06_16_10
label leaf06_16_11:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 11, 'leaf06_16_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand je réussis enfin à parler, je lui dis :\n– Mais… qu’est-ce que tu fais là ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}等我好容易开得了口，我对他说：\n“可是……你在这儿干什么呀？”{/layer}" id say_leaf06_16_11
label leaf06_16_12:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 12, 'leaf06_16_12')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il me répéta alors, tout doucement, comme une chose très sérieuse :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又轻轻地对我说了一遍，仿佛是件十分郑重的事：{/layer}" id say_leaf06_16_12
label leaf06_16_13:
    $ book_id, part06, leaf06 = ('ch02_s01_p005', 13, 'leaf06_16_13')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– S’il vous plaît… dessine-moi un mouton…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“劳驾……给我画只羊吧……”{/layer}" id say_leaf06_16_13
label ch02_s02_p001:
label leaf06_17_1:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 1, 'leaf06_17_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand le mystère est trop impressionnant, on n’ose pas désobéir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有些神秘的事太叫人震惊了，你简直不敢不听从。{/layer}" id say_ch02_s02_p001
label leaf06_17_2:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 2, 'leaf06_17_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Aussi absurde que cela me semblât à mille milles de tous les endroits habités et en danger de mort,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}在这离人烟一千英里、自己性命难保的地方，这么做在我看来再荒唐不过了，{/layer}" id say_leaf06_17_2
label leaf06_17_3:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 3, 'leaf06_17_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}je sortis de ma poche une feuille de papier et un stylographe.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可我还是从口袋里掏出一张纸和一支自来水笔。{/layer}" id say_leaf06_17_3
label leaf06_17_4:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 4, 'leaf06_17_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais je me rappelai alors que j’avais surtout étudié la géographie, l’histoire,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这时我才想起，我主要学的是地理、历史、{/layer}" id say_leaf06_17_4
label leaf06_17_5:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 5, 'leaf06_17_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}le calcul et la grammaire et je dis au petit bonhomme (avec un peu de mauvaise humeur) que je ne savais pas dessiner. Il me répondit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}算术和语法。我就对小人儿说（有点儿不高兴），我不会画画。他回答我：{/layer}" id say_leaf06_17_5
label leaf06_17_6:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 6, 'leaf06_17_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça ne fait rien. Dessine-moi un mouton.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没关系。给我画只羊吧。”{/layer}" id say_leaf06_17_6
label leaf06_17_7:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 7, 'leaf06_17_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Comme je n’avais jamais dessiné un mouton je refis, pour lui, l’un des deux seuls dessins dont j’étais capable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我从来没画过羊，就从我仅会画的两幅画里挑了一幅，重新画给他看。{/layer}" id say_leaf06_17_7
label leaf06_17_8:
    $ book_id, part06, leaf06 = ('ch02_s02_p001', 8, 'leaf06_17_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Celui du boa fermé. Et je fus stupéfait d’entendre le petit bonhomme me répondre :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}是那条没剖开的蟒蛇。听到小人儿的回答，我惊呆了：{/layer}" id say_leaf06_17_8
label ch02_s02_p002:
label leaf06_18_1:
    $ book_id, part06, leaf06 = ('ch02_s02_p002', 1, 'leaf06_18_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non ! Non ! Je ne veux pas d’un éléphant dans un boa. Un boa c’est très dangereux, et un éléphant c’est très encombrant.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“不！不！我不要蟒蛇肚子里的大象。蟒蛇太危险，大象又太占地方。{/layer}" id say_ch02_s02_p002
label leaf06_18_2:
    $ book_id, part06, leaf06 = ('ch02_s02_p002', 2, 'leaf06_18_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Chez moi c’est tout petit. J’ai besoin d’un mouton. Dessine-moi un mouton.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我家小得很。我需要一只羊。给我画只羊吧。”{/layer}" id say_leaf06_18_2
label ch02_s02_p003:
label leaf06_19_1:
    $ book_id, part06, leaf06 = ('ch02_s02_p003', 1, 'leaf06_19_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors j’ai dessiné.\nIl regarda attentivement, puis :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我画了起来。\n他仔细看了看，接着说：{/layer}" id say_ch02_s02_p003
label leaf06_19_2:
    $ book_id, part06, leaf06 = ('ch02_s02_p003', 2, 'leaf06_19_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non ! Celui-là est déjà très malade. Fais-en un autre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“不行！这只已经病得很重了。再画一只吧。”{/layer}" id say_leaf06_19_2
label ch02_s02_p004:
label leaf06_20_1:
    $ book_id, part06, leaf06 = ('ch02_s02_p004', 1, 'leaf06_20_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je dessinai :\nMon ami sourit gentiment, avec indulgence :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我又画了一只：\n我的朋友宽容地、和气地笑了：{/layer}" id say_ch02_s02_p004
label leaf06_20_2:
    $ book_id, part06, leaf06 = ('ch02_s02_p004', 2, 'leaf06_20_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu vois bien… ce n’est pas un mouton, c’est un bélier. Il a des cornes…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你瞧……这可不是绵羊，这是只公羊。它长着角呢……”{/layer}" id say_leaf06_20_2
label ch02_s02_p005:
label leaf06_21_1:
    $ book_id, part06, leaf06 = ('ch02_s02_p005', 1, 'leaf06_21_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je refis donc encore mon dessin :\nMais il fut refusé, comme les précédents :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我又重画了一次：\n可是跟前几只一样，这只也给退了回来：{/layer}" id say_ch02_s02_p005
label leaf06_21_2:
    $ book_id, part06, leaf06 = ('ch02_s02_p005', 2, 'leaf06_21_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Celui-là est trop vieux. Je veux un mouton qui vive longtemps.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这只太老了。我想要一只能活很久的羊。”{/layer}" id say_leaf06_21_2
label ch02_s03_p001:
label leaf06_22_1:
    $ book_id, part06, leaf06 = ('ch02_s03_p001', 1, 'leaf06_22_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors, faute de patience, comme j’avais hâte de commencer le démontage de mon moteur, je griffonnai ce dessin-ci.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我急着动手拆发动机，没了耐心，便草草勾了这么一幅画。{/layer}" id say_ch02_s03_p001
label leaf06_22_2:
    $ book_id, part06, leaf06 = ('ch02_s03_p001', 2, 'leaf06_22_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je lançai :\n– Ça c’est la caisse. Le mouton que tu veux est dedans.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我甩给他一句话：\n“这是箱子。你要的羊就在里面。”{/layer}" id say_leaf06_22_2
label ch02_s03_p002:
label leaf06_23_1:
    $ book_id, part06, leaf06 = ('ch02_s03_p002', 1, 'leaf06_23_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais je fus bien surpris de voir s’illuminer le visage de mon jeune juge :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}没想到，我这位小小的评判官一下子满脸生辉：{/layer}" id say_ch02_s03_p002
label leaf06_23_2:
    $ book_id, part06, leaf06 = ('ch02_s03_p002', 2, 'leaf06_23_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est tout à fait comme ça que je le voulais ! Crois-tu qu’il faille beaucoup d’herbe à ce mouton ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我想要的就是这样的！你说，这只羊要吃很多草吗？”{/layer}" id say_leaf06_23_2
label ch02_s03_p003:
label leaf06_24_1:
    $ book_id, part06, leaf06 = ('ch02_s03_p003', 1, 'leaf06_24_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pourquoi ?\n– Parce que chez moi c’est tout petit…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“怎么啦？”\n“因为我家小得很……”{/layer}" id say_ch02_s03_p003
label leaf06_24_2:
    $ book_id, part06, leaf06 = ('ch02_s03_p003', 2, 'leaf06_24_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça suffira sûrement. Je t’ai donné un tout petit mouton.\nIl pencha la tête vers le dessin :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“准够吃。我给你的是只很小很小的羊。”\n他低下头，凑近那幅画：{/layer}" id say_leaf06_24_2
label leaf06_24_3:
    $ book_id, part06, leaf06 = ('ch02_s03_p003', 3, 'leaf06_24_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pas si petit que ça… Tiens ! Il s’est endormi…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“也没那么小嘛……咦！它睡着了……”{/layer}" id say_leaf06_24_3
label ch02_s03_p004:
label leaf06_25_1:
    $ book_id, part06, leaf06 = ('ch02_s03_p004', 1, 'leaf06_25_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et c’est ainsi que je fis la connaissance du petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我就是这样认识了小王子。{/layer}" id say_ch02_s03_p004
label leaf06_25_2:
    $ book_id, part06, leaf06 = ('ch02_s03_p004', 2, 'leaf06_25_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Voilà le meilleur portrait que, plus tard, j’ai réussi à faire de lui{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这是后来我给他画的肖像中，画得最好的一幅{/layer}" id say_leaf06_25_2
label ch03_s01_p001:
label leaf06_26_1:
    $ book_id, part06, leaf06 = ('ch03_s01_p001', 1, 'leaf06_26_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me fallut longtemps pour comprendre d’où il venait. Le petit prince, qui me posait beaucoup de questions,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}过了很久，我才弄明白他从哪儿来。小王子问了我好多问题，{/layer}" id say_ch03_s01_p001
label leaf06_26_2:
    $ book_id, part06, leaf06 = ('ch03_s01_p001', 2, 'leaf06_26_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}ne semblait jamais entendre les miennes. Ce sont des mots prononcés par hasard qui, peu à peu, m’ont tout révélé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的问题他却好像从来没听见。倒是他无意间说出的话，一点一点让我全明白了。{/layer}" id say_leaf06_26_2
label ch03_s01_p002:
label leaf06_27_1:
    $ book_id, part06, leaf06 = ('ch03_s01_p002', 1, 'leaf06_27_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ainsi, quand il aperçut pour la première fois mon avion (je ne dessinerai pas mon avion,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}譬如，头一回看见我的飞机时（我就不画我的飞机了，{/layer}" id say_ch03_s01_p002
label leaf06_27_2:
    $ book_id, part06, leaf06 = ('ch03_s01_p002', 2, 'leaf06_27_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}c’est un dessin beaucoup trop compliqué pour moi) il me demanda :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这幅画对我来说太复杂），他问我：{/layer}" id say_leaf06_27_2
label leaf06_27_3:
    $ book_id, part06, leaf06 = ('ch03_s01_p002', 3, 'leaf06_27_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Qu’est-ce que c’est que cette chose-là ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那是个什么东西呀？”{/layer}" id say_leaf06_27_3
label ch03_s01_p003:
label leaf06_28_1:
    $ book_id, part06, leaf06 = ('ch03_s01_p003', 1, 'leaf06_28_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce n’est pas une chose. Ça vole. C’est un avion. C’est mon avion.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这可不是什么东西。它会飞。这是飞机。是我的飞机。”{/layer}" id say_ch03_s01_p003
label leaf06_28_2:
    $ book_id, part06, leaf06 = ('ch03_s01_p003', 2, 'leaf06_28_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et j’étais fier de lui apprendre que je volais. Alors il s’écria :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}告诉他我会飞，我很得意。他却嚷了起来：{/layer}" id say_leaf06_28_2
label ch03_s01_p004:
label leaf06_29_1:
    $ book_id, part06, leaf06 = ('ch03_s01_p004', 1, 'leaf06_29_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Comment ! tu es tombé du ciel ?\n– Oui, fis-je modestement.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“什么！你是从天上掉下来的？”\n“是啊。”我谦虚地说。{/layer}" id say_ch03_s01_p004
label leaf06_29_2:
    $ book_id, part06, leaf06 = ('ch03_s01_p004', 2, 'leaf06_29_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! ça c’est drôle…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！这可真好玩……”{/layer}" id say_leaf06_29_2
label ch03_s01_p005:
label leaf06_30_1:
    $ book_id, part06, leaf06 = ('ch03_s01_p005', 1, 'leaf06_30_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et le petit prince eut un très joli éclat de rire qui m’irrita beaucoup.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子突然放声笑了起来，笑声很好听，却惹得我很恼火。{/layer}" id say_ch03_s01_p005
label leaf06_30_2:
    $ book_id, part06, leaf06 = ('ch03_s01_p005', 2, 'leaf06_30_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je désire que l’on prenne mes malheurs au sérieux. Puis il ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我希望人家拿我的不幸当回事。接着他又说：{/layer}" id say_leaf06_30_2
label leaf06_30_3:
    $ book_id, part06, leaf06 = ('ch03_s01_p005', 3, 'leaf06_30_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors, toi aussi tu viens du ciel ! De quelle planète es-tu ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这么说，你也从天上来！你是哪颗星球上的？”{/layer}" id say_leaf06_30_3
label ch03_s02_p001:
label leaf06_31_1:
    $ book_id, part06, leaf06 = ('ch03_s02_p001', 1, 'leaf06_31_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’entrevis aussitôt une lueur, dans le mystère de sa présence, et j’interrogeai brusquement :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他怎么会在这里，这个谜我顿时看出了一点儿眉目。我突然问道：{/layer}" id say_ch03_s02_p001
label leaf06_31_2:
    $ book_id, part06, leaf06 = ('ch03_s02_p001', 2, 'leaf06_31_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu viens donc d’une autre planète ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那么，你是从另一颗星球来的？”{/layer}" id say_leaf06_31_2
label leaf06_31_3:
    $ book_id, part06, leaf06 = ('ch03_s02_p001', 3, 'leaf06_31_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais il ne me répondit pas. Il hochait la tête doucement tout en regardant mon avion :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是他没回答。他望着我的飞机，轻轻摇着头：{/layer}" id say_leaf06_31_3
label leaf06_31_4:
    $ book_id, part06, leaf06 = ('ch03_s02_p001', 4, 'leaf06_31_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est vrai que, là-dessus, tu ne peux pas venir de bien loin…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“也是，坐这个，你不可能从太远的地方来……”{/layer}" id say_leaf06_31_4
label leaf06_31_5:
    $ book_id, part06, leaf06 = ('ch03_s02_p001', 5, 'leaf06_31_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il s’enfonça dans une rêverie qui dura longtemps.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他陷入了久久的遐想。{/layer}" id say_leaf06_31_5
label ch03_s02_p002:
label leaf06_32_1:
    $ book_id, part06, leaf06 = ('ch03_s02_p002', 1, 'leaf06_32_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puis, sortant mon mouton de sa poche, il se plongea dans la contemplation de son trésor.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}随后，他从口袋里掏出我画的羊，出神地端详起他的宝贝来。{/layer}" id say_ch03_s02_p002
label leaf06_32_2:
    $ book_id, part06, leaf06 = ('ch03_s02_p002', 2, 'leaf06_32_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Vous imaginez combien j’avais pu être intrigué par cette demi-confidence sur « les autres planètes ».{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你们想象得出，他半吐半露地说起“别的星球”，有多叫我好奇。{/layer}" id say_leaf06_32_2
label leaf06_32_3:
    $ book_id, part06, leaf06 = ('ch03_s02_p002', 3, 'leaf06_32_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je m’efforçai donc d’en savoir plus long :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我竭力想多打听点儿：{/layer}" id say_leaf06_32_3
label leaf06_32_4:
    $ book_id, part06, leaf06 = ('ch03_s02_p002', 4, 'leaf06_32_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– D’où viens-tu, mon petit bonhomme ? Où est-ce « chez toi » ? Où veux-tu emporter mon mouton ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你从哪儿来呀，我的小人儿？你说的‘家’在哪儿？你想把我的羊带到哪儿去？”{/layer}" id say_leaf06_32_4
label leaf06_32_5:
    $ book_id, part06, leaf06 = ('ch03_s02_p002', 5, 'leaf06_32_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me répondit après un silence méditatif :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他默默想了一会儿，才回答我：{/layer}" id say_leaf06_32_5
label leaf06_32_6:
    $ book_id, part06, leaf06 = ('ch03_s02_p002', 6, 'leaf06_32_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce qui est bien, avec la caisse que tu m’as donnée, c’est que, la nuit, ça lui servira de maison.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你给我的箱子有个好处，夜里可以给羊当房子。”{/layer}" id say_leaf06_32_6
label leaf06_32_7:
    $ book_id, part06, leaf06 = ('ch03_s02_p002', 7, 'leaf06_32_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr. Et si tu es gentil, je te donnerai aussi une corde pour l’attacher pendant le jour. Et un piquet.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然啦。你要是乖，我还给你一根绳子，白天好拴住它。再给你一根木桩。”{/layer}" id say_leaf06_32_7
label ch03_s02_p003:
label leaf06_33_1:
    $ book_id, part06, leaf06 = ('ch03_s02_p003', 1, 'leaf06_33_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La proposition parut choquer le petit prince :\n– L’attacher ? Quelle drôle d’idée !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这提议好像冒犯了小王子：\n“拴住它？真是个怪念头！”{/layer}" id say_ch03_s02_p003
label leaf06_33_2:
    $ book_id, part06, leaf06 = ('ch03_s02_p003', 2, 'leaf06_33_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais si tu ne l’attaches pas, il ira n’importe où, et il se perdra…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可你要是不拴住它，它会到处乱跑，会走丢的……”{/layer}" id say_leaf06_33_2
label leaf06_33_3:
    $ book_id, part06, leaf06 = ('ch03_s02_p003', 3, 'leaf06_33_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et mon ami eut un nouvel éclat de rire :\n– Mais où veux-tu qu’il aille !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的朋友又笑出声来：\n“你倒说说，它能跑到哪儿去呀！”{/layer}" id say_leaf06_33_3
label ch03_s02_p004:
label leaf06_34_1:
    $ book_id, part06, leaf06 = ('ch03_s02_p004', 1, 'leaf06_34_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– N’importe où. Droit devant lui…\nAlors le petit prince remarqua gravement :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“哪儿都行。一直往前走……”\n小王子这才郑重地说：{/layer}" id say_ch03_s02_p004
label leaf06_34_2:
    $ book_id, part06, leaf06 = ('ch03_s02_p004', 2, 'leaf06_34_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça ne fait rien, c’est tellement petit, chez moi !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那也没关系，我家那么小！”{/layer}" id say_leaf06_34_2
label ch03_s02_p005:
label leaf06_35_1:
    $ book_id, part06, leaf06 = ('ch03_s02_p005', 1, 'leaf06_35_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et, avec un peu de mélancolie, peut-être, il ajouta :\n– Droit devant soi on ne peut pas aller bien loin…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}接着，他又说了一句，兴许带着一点儿惆怅：\n“一直往前走，也走不了多远……”{/layer}" id say_ch03_s02_p005
label ch04_s01_p001:
label leaf06_36_1:
    $ book_id, part06, leaf06 = ('ch04_s01_p001', 1, 'leaf06_36_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’avais ainsi appris une seconde chose très importante : C’est que sa planète d’origine était à peine plus grande qu’une maison !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我就这样得知了第二件很要紧的事。他原来住的星球，只比一幢房子大一点儿！{/layer}" id say_ch04_s01_p001
label leaf06_36_2:
    $ book_id, part06, leaf06 = ('ch04_s01_p001', 2, 'leaf06_36_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ça ne pouvait pas m’étonner beaucoup. Je savais bien qu’en dehors des grosses planètes comme la Terre, Jupiter, Mars,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这倒不怎么叫我吃惊。我很清楚，除了地球、木星、火星、{/layer}" id say_leaf06_36_2
label leaf06_36_3:
    $ book_id, part06, leaf06 = ('ch04_s01_p001', 3, 'leaf06_36_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Vénus, auxquelles on a donné des noms,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}金星这些有名字的大行星以外，{/layer}" id say_leaf06_36_3
label leaf06_36_4:
    $ book_id, part06, leaf06 = ('ch04_s01_p001', 4, 'leaf06_36_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}il y en a des centaines d’autres qui sont quelquefois si petites qu’on a beaucoup de mal à les apercevoir au télescope.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}还有成百上千颗别的星球，有些小得用望远镜也很难看见。{/layer}" id say_leaf06_36_4
label leaf06_36_5:
    $ book_id, part06, leaf06 = ('ch04_s01_p001', 5, 'leaf06_36_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand un astronome découvre l’une d’elles, il lui donne pour nom un numéro. Il l’appelle par exemple : « l’astéroïde 3251. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}天文学家发现了其中一颗，就拿个号码给它取名。比如叫它“3251号小行星”。{/layer}" id say_leaf06_36_5
label ch04_s01_p002:
label leaf06_37_1:
    $ book_id, part06, leaf06 = ('ch04_s01_p002', 1, 'leaf06_37_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai de sérieuses raisons de croire que la planète d’où venait le petit prince est l’astéroïde B 612.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我有充分的理由相信，小王子来的那颗星球就是B 612号小行星。{/layer}" id say_ch04_s01_p002
label leaf06_37_2:
    $ book_id, part06, leaf06 = ('ch04_s01_p002', 2, 'leaf06_37_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cet astéroïde n’a été aperçu qu’une fois au télescope, en 1909, par un astronome turc.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}只有一位土耳其天文学家，在1909年用望远镜看见过这颗小行星一次。{/layer}" id say_leaf06_37_2
label ch04_s01_p003:
label leaf06_38_1:
    $ book_id, part06, leaf06 = ('ch04_s01_p003', 1, 'leaf06_38_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il avait fait alors une grande démonstration de sa découverte à un Congrès International d’Astronomie.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}当时他在一次国际天文学大会上，隆重地演示了他的发现。{/layer}" id say_ch04_s01_p003
label leaf06_38_2:
    $ book_id, part06, leaf06 = ('ch04_s01_p003', 2, 'leaf06_38_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais personne ne l’avait cru à cause de son costume. Les grandes personnes sont comme ça.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是就因为他穿的那身衣裳，谁也不信他。大人们就是这样。{/layer}" id say_leaf06_38_2
label ch04_s01_p004:
label leaf06_39_1:
    $ book_id, part06, leaf06 = ('ch04_s01_p004', 1, 'leaf06_39_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Heureusement pour la réputation de l’astéroïde B 612 un dictateur turc imposa à son peuple, sous peine de mort,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}好在有位土耳其独裁者，倒帮了B 612号小行星的名声。他下令，全国的人都得{/layer}" id say_ch04_s01_p004
label leaf06_39_2:
    $ book_id, part06, leaf06 = ('ch04_s01_p004', 2, 'leaf06_39_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}de s’habiller à l’Européenne. L’astronome refit sa démonstration en 1920, dans un habit très élégant.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}穿欧洲式服装，违者处死。1920年，那位天文学家穿着一身挺漂亮的衣服，又演示了一遍。{/layer}" id say_leaf06_39_2
label leaf06_39_3:
    $ book_id, part06, leaf06 = ('ch04_s01_p004', 3, 'leaf06_39_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et cette fois-ci tout le monde fut de son avis.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这一回，人人都同意他的看法了。{/layer}" id say_leaf06_39_3
label ch04_s02_p001:
label leaf06_40_1:
    $ book_id, part06, leaf06 = ('ch04_s02_p001', 1, 'leaf06_40_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Si je vous ai raconté ces détails sur l’astéroïde B 612 et si je vous ai confié son numéro, c’est à cause des grandes personnes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我给你们细讲B 612号小行星的这些事，还把它的号码告诉你们，都是因为大人们。{/layer}" id say_ch04_s02_p001
label leaf06_40_2:
    $ book_id, part06, leaf06 = ('ch04_s02_p001', 2, 'leaf06_40_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les grandes personnes aiment les chiffres. Quand vous leur parlez d’un nouvel ami, elles ne vous questionnent jamais sur l’essentiel.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}大人们喜欢数字。跟他们谈起一位新朋友，他们从来不问要紧的事。{/layer}" id say_leaf06_40_2
label leaf06_40_3:
    $ book_id, part06, leaf06 = ('ch04_s02_p001', 3, 'leaf06_40_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles ne vous disent jamais : « Quel est le son de sa voix ? Quels sont les jeux qu’il préfère ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们从不问你：“他说话的声音是什么样的？他最爱玩什么游戏？{/layer}" id say_leaf06_40_3
label leaf06_40_4:
    $ book_id, part06, leaf06 = ('ch04_s02_p001', 4, 'leaf06_40_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Est-ce qu’il collectionne les papillons ? » Elles vous demandent : « Quel âge a-t-il ? Combien a-t-il de frères ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他收集蝴蝶吗？”他们问的是：“他几岁啦？有几个兄弟？{/layer}" id say_leaf06_40_4
label leaf06_40_5:
    $ book_id, part06, leaf06 = ('ch04_s02_p001', 5, 'leaf06_40_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Combien pèse-t-il ? Combien gagne son père ? » Alors seulement elles croient le connaître.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他有多重？他爸爸挣多少钱？”问完这些，他们才觉得自己认识他了。{/layer}" id say_leaf06_40_5
label ch04_s02_p002:
label leaf06_41_1:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 1, 'leaf06_41_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Si vous dites aux grandes personnes : « J’ai vu une belle maison en briques roses,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你要是告诉大人们：“我看见一幢漂亮的粉红砖房，{/layer}" id say_ch04_s02_p002
label leaf06_41_2:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 2, 'leaf06_41_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}avec des géraniums aux fenêtres et des colombes sur le toit… » elles ne parviennent pas à s’imaginer cette maison.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}窗台上有天竺葵，屋顶上有鸽子……”他们怎么也想象不出那幢房子。{/layer}" id say_leaf06_41_2
label leaf06_41_3:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 3, 'leaf06_41_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il faut leur dire : « J’ai vu une maison de cent mille francs. » Alors elles s’écrient : « Comme c’est joli ! »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你得说：“我看见一幢值十万法郎的房子。”他们这才惊叹：“多漂亮啊！”{/layer}" id say_leaf06_41_3
label leaf06_41_4:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 4, 'leaf06_41_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ainsi, si vous leur dites : « La preuve que le petit prince a existé c’est qu’il était ravissant, qu’il riait,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}比方说，你要是告诉他们：“小王子确有其人，证据就是他那么可爱，他会笑，{/layer}" id say_leaf06_41_4
label leaf06_41_5:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 5, 'leaf06_41_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et qu’il voulait un mouton. Quand on veut un mouton, c’est la preuve qu’on existe »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他想要一只羊。一个人想要一只羊，就证明有这么个人嘛。”{/layer}" id say_leaf06_41_5
label leaf06_41_6:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 6, 'leaf06_41_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}elles hausseront les épaules et vous traiteront d’enfant ! Mais si vous leur dites : « La planète d’où il venait est l’astéroïde B 612 »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们会耸耸肩，说你孩子气！可你要是说：“他来自B 612号小行星。”{/layer}" id say_leaf06_41_6
label leaf06_41_7:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 7, 'leaf06_41_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}alors elles seront convaincues, et elles vous laisseront tranquille avec leurs questions. Elles sont comme ça.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们就信服了，再也不会问个没完。大人们就是这样。{/layer}" id say_leaf06_41_7
label leaf06_41_8:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 8, 'leaf06_41_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il ne faut pas leur en vouloir. Les enfants doivent être très indulgents envers les grandes personnes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}别怪他们。孩子们对大人得格外宽容才行。{/layer}" id say_leaf06_41_8
label leaf06_41_9:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 9, 'leaf06_41_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais, bien sûr, nous qui comprenons la vie, nous nous moquons bien des numéros !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}当然，我们这些懂得生活的人，才不在乎什么号码呢！{/layer}" id say_leaf06_41_9
label leaf06_41_10:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 10, 'leaf06_41_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’aurais aimé commencer cette histoire à la façon des contes de fées. J’aurais aimé dire :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我原想像讲童话那样开始这个故事。我原想说：{/layer}" id say_leaf06_41_10
label leaf06_41_11:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 11, 'leaf06_41_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Il était une fois un petit prince qui habitait une planète à peine plus grande que lui, et qui avait besoin d’un ami… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“从前有个小王子，住在一颗只比他自己大一点儿的星球上。他需要一个朋友……”{/layer}" id say_leaf06_41_11
label leaf06_41_12:
    $ book_id, part06, leaf06 = ('ch04_s02_p002', 12, 'leaf06_41_12')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Pour ceux qui comprennent la vie, ça aurait eu l’air beaucoup plus vrai.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}在懂得生活的人听来，这样说要真实得多。{/layer}" id say_leaf06_41_12
label ch04_s02_p003:
label leaf06_42_1:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 1, 'leaf06_42_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Car je n’aime pas qu’on lise mon livre à la légère. J’éprouve tant de chagrin à raconter ces souvenirs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为我不愿人家漫不经心地读我的书。讲起这些往事，我心里多么难过。{/layer}" id say_ch04_s02_p003
label leaf06_42_2:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 2, 'leaf06_42_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il y a six ans déjà que mon ami s’en est allé avec son mouton. Si j’essaie ici de le décrire, c’est afin de ne pas l’oublier.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的朋友带着他的羊离去，已经六年了。我在这里试着描画他，是为了不忘记他。{/layer}" id say_leaf06_42_2
label leaf06_42_3:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 3, 'leaf06_42_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est triste d’oublier un ami. Tout le monde n’a pas eu un ami.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}忘记一个朋友，是件伤心的事。并不是人人都曾有过朋友。{/layer}" id say_leaf06_42_3
label leaf06_42_4:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 4, 'leaf06_42_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je puis devenir comme les grandes personnes qui ne s’intéressent plus qu’aux chiffres.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}再说，我也可能变得像大人们一样，只对数字感兴趣。{/layer}" id say_leaf06_42_4
label leaf06_42_5:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 5, 'leaf06_42_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est donc pour ça encore que j’ai acheté une boîte de couleurs et des crayons.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我去买了一盒颜料和几支铅笔，也是为了这个。{/layer}" id say_leaf06_42_5
label leaf06_42_6:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 6, 'leaf06_42_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est dur de se remettre au dessin, à mon âge,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}到了我这把年纪，再拿起画笔真难啊，{/layer}" id say_leaf06_42_6
label leaf06_42_7:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 7, 'leaf06_42_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}quand on n’a jamais fait d’autres tentatives que celle d’un boa fermé et celle d’un boa ouvert, à l’âge de six ans !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}何况我一辈子只在六岁那年试过画一条没剖开的蟒蛇，一条剖开的蟒蛇！{/layer}" id say_leaf06_42_7
label leaf06_42_8:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 8, 'leaf06_42_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’essaierai, bien sûr, de faire des portraits le plus ressemblants possible. Mais je ne suis pas tout à fait certain de réussir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我当然要尽量把他的像画得像些。可我没有十足的把握。{/layer}" id say_leaf06_42_8
label leaf06_42_9:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 9, 'leaf06_42_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Un dessin va, et l’autre ne ressemble plus. Je me trompe un peu aussi sur la taille. Ici le petit prince est trop grand.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这一幅还行，另一幅又不像了。个头我也有点拿不准。这儿小王子太高了，{/layer}" id say_leaf06_42_9
label leaf06_42_10:
    $ book_id, part06, leaf06 = ('ch04_s02_p003', 10, 'leaf06_42_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Là il est trop petit. J’hésite aussi sur la couleur de son costume. Alors je tâtonne comme ci et comme ça, tant bien que mal.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那儿又太矮了。他衣服的颜色我也犹豫不定。只好这儿试试，那儿试试，尽力而为。{/layer}" id say_leaf06_42_10
label ch04_s02_p004:
label leaf06_43_1:
    $ book_id, part06, leaf06 = ('ch04_s02_p004', 1, 'leaf06_43_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je me tromperai enfin sur certains détails plus importants. Mais ça, il faudra me le pardonner.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}末了，有些更要紧的细节我也会弄错。这就得请你们原谅了。{/layer}" id say_ch04_s02_p004
label leaf06_43_2:
    $ book_id, part06, leaf06 = ('ch04_s02_p004', 2, 'leaf06_43_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mon ami ne donnait jamais d’explications. Il me croyait peut-être semblable à lui.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的朋友从不解释什么。也许他以为我跟他一样。{/layer}" id say_leaf06_43_2
label leaf06_43_3:
    $ book_id, part06, leaf06 = ('ch04_s02_p004', 3, 'leaf06_43_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais moi, malheureusement, je ne sais pas voir les moutons à travers les caisses.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可惜，我不会隔着箱子看见里面的羊。{/layer}" id say_leaf06_43_3
label leaf06_43_4:
    $ book_id, part06, leaf06 = ('ch04_s02_p004', 4, 'leaf06_43_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je suis peut-être un peu comme les grandes personnes. J’ai dû vieillir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}也许我已经有点像大人了。我一定是老了。{/layer}" id say_leaf06_43_4
label ch05_s01_p001:
label leaf06_44_1:
    $ book_id, part06, leaf06 = ('ch05_s01_p001', 1, 'leaf06_44_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Chaque jour j’apprenais quelque chose sur la planète, sur le départ, sur le voyage.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}每天，我都能知道一点儿关于那颗星球、关于出走、关于旅途的事。{/layer}" id say_ch05_s01_p001
label leaf06_44_2:
    $ book_id, part06, leaf06 = ('ch05_s01_p001', 2, 'leaf06_44_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ça venait tout doucement, au hasard des réflexions. C’est ainsi que, le troisième jour, je connus le drame des baobabs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这些事都来得很慢，随他想到什么便说起什么。就这样，第三天，我知道了猴面包树的灾祸。{/layer}" id say_leaf06_44_2
label leaf06_44_3:
    $ book_id, part06, leaf06 = ('ch05_s01_p001', 3, 'leaf06_44_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cette fois-ci encore ce fut grâce au mouton, car brusquement le petit prince m’interrogea, comme pris d’un doute grave :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这一次还得归功于羊。小王子像是突然有了个很大的疑问，问我：{/layer}" id say_leaf06_44_3
label leaf06_44_4:
    $ book_id, part06, leaf06 = ('ch05_s01_p001', 4, 'leaf06_44_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est bien vrai, n’est-ce pas, que les moutons mangent les arbustes ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“羊吃小灌木，是真的吧？”{/layer}" id say_leaf06_44_4
label leaf06_44_5:
    $ book_id, part06, leaf06 = ('ch05_s01_p001', 5, 'leaf06_44_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oui. C’est vrai.\n– Ah ! Je suis content.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“对。是真的。”\n“啊！我真高兴。”{/layer}" id say_leaf06_44_5
label leaf06_44_6:
    $ book_id, part06, leaf06 = ('ch05_s01_p001', 6, 'leaf06_44_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je ne compris pas pourquoi il était si important que les moutons mangeassent les arbustes. Mais le petit prince ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}羊吃小灌木有什么要紧，我没弄明白。可是小王子又说：{/layer}" id say_leaf06_44_6
label leaf06_44_7:
    $ book_id, part06, leaf06 = ('ch05_s01_p001', 7, 'leaf06_44_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Par conséquent ils mangent aussi les baobabs ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那么，它们也吃猴面包树了？”{/layer}" id say_leaf06_44_7
label ch05_s01_p002:
label leaf06_45_1:
    $ book_id, part06, leaf06 = ('ch05_s01_p002', 1, 'leaf06_45_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je fis remarquer au petit prince que les baobabs ne sont pas des arbustes, mais des arbres grands comme des églises et que,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我提醒小王子，猴面包树可不是小灌木，那是跟教堂一样大的树，{/layer}" id say_ch05_s01_p002
label leaf06_45_2:
    $ book_id, part06, leaf06 = ('ch05_s01_p002', 2, 'leaf06_45_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}si même il emportait avec lui tout un troupeau d’éléphants, ce troupeau ne viendrait pas à bout d’un seul baobab.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他就是带上一整群大象，也对付不了一棵猴面包树。{/layer}" id say_leaf06_45_2
label leaf06_45_3:
    $ book_id, part06, leaf06 = ('ch05_s01_p002', 3, 'leaf06_45_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}L’idée du troupeau d’éléphants fit rire le petit prince :\n– Il faudrait les mettre les uns sur les autres…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}想到那一群大象，小王子笑了：\n“那可得把它们一头摞在一头上面……”{/layer}" id say_leaf06_45_3
label ch05_s01_p003:
label leaf06_46_1:
    $ book_id, part06, leaf06 = ('ch05_s01_p003', 1, 'leaf06_46_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais il remarqua avec sagesse :\n– Les baobabs, avant de grandir, ça commence par être petit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不过，他很有见地地指出：\n“猴面包树长大以前，起初也是小小的呀。”{/layer}" id say_ch05_s01_p003
label leaf06_46_2:
    $ book_id, part06, leaf06 = ('ch05_s01_p003', 2, 'leaf06_46_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est exact ! Mais pourquoi veux-tu que tes moutons mangent les petits baobabs ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“一点儿不错！可你为什么想让羊吃小猴面包树呢？”{/layer}" id say_leaf06_46_2
label leaf06_46_3:
    $ book_id, part06, leaf06 = ('ch05_s01_p003', 3, 'leaf06_46_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me répondit : « Ben ! Voyons ! » comme s’il s’agissait là d’une évidence.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他回答我：“嗨！这还用说！”好像事情再明白不过了。{/layer}" id say_leaf06_46_3
label leaf06_46_4:
    $ book_id, part06, leaf06 = ('ch05_s01_p003', 4, 'leaf06_46_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il me fallut un grand effort d’intelligence pour comprendre à moi seul ce problème.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我独自一个人费了好大的脑筋，才把这道难题想通。{/layer}" id say_leaf06_46_4
label ch05_s01_p004:
label leaf06_47_1:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 1, 'leaf06_47_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et en effet, sur la planète du petit prince, il y avait comme sur toutes les planètes, de bonnes herbes et de mauvaises herbes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}原来，小王子的星球和所有的星球上一样，有好草，也有坏草。{/layer}" id say_ch05_s01_p004
label leaf06_47_2:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 2, 'leaf06_47_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Par conséquent de bonnes graines de bonnes herbes et de mauvaises graines de mauvaises herbes. Mais les graines sont invisibles.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所以也就有好草的好种子和坏草的坏种子。可是种子是看不见的。{/layer}" id say_leaf06_47_2
label leaf06_47_3:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 3, 'leaf06_47_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles dorment dans le secret de la terre jusqu’à ce qu’il prenne fantaisie à l’une d’elles de se réveiller.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}它们睡在泥土深处，直到有一颗忽然心血来潮，想醒过来。{/layer}" id say_leaf06_47_3
label leaf06_47_4:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 4, 'leaf06_47_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors elle s’étire, et pousse d’abord timidement vers le soleil une ravissante petite brindille inoffensive.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}它便伸个懒腰，先怯生生地朝太阳探出一枝可爱又无害的嫩芽。{/layer}" id say_leaf06_47_4
label leaf06_47_5:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 5, 'leaf06_47_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}S’il s’agit d’une brindille de radis ou de rosier, on peut la laisser pousser comme elle veut.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}要是萝卜芽，或是玫瑰的嫩芽，就让它爱怎么长怎么长。{/layer}" id say_leaf06_47_5
label leaf06_47_6:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 6, 'leaf06_47_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais s’il s’agit d’une mauvaise plante, il faut arracher la plante aussitôt, dès qu’on a su la reconnaître.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}要是棵坏苗，一认出来就得马上拔掉。{/layer}" id say_leaf06_47_6
label leaf06_47_7:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 7, 'leaf06_47_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Or il y avait des graines terribles sur la planète du petit prince… c’étaient les graines de baobabs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}偏偏小王子的星球上有一种可怕的种子……那就是猴面包树的种子。{/layer}" id say_leaf06_47_7
label leaf06_47_8:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 8, 'leaf06_47_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le sol de la planète en était infesté. Or un baobab, si l’on s’y prend trop tard, on ne peut jamais plus s’en débarrasser.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}星球的土里到处都是。一棵猴面包树，下手晚了，就再也没法摆脱它了。{/layer}" id say_leaf06_47_8
label leaf06_47_9:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 9, 'leaf06_47_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il encombre toute la planète. Il la perfore de ses racines.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}它会占满整颗星球。它的根会把星球钻得到处是洞。{/layer}" id say_leaf06_47_9
label leaf06_47_10:
    $ book_id, part06, leaf06 = ('ch05_s01_p004', 10, 'leaf06_47_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et si la planète est trop petite, et si les baobabs sont trop nombreux, ils la font éclater.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}星球要是太小，猴面包树又太多，就会把星球撑破。{/layer}" id say_leaf06_47_10
label ch05_s02_p001:
label leaf06_48_1:
    $ book_id, part06, leaf06 = ('ch05_s02_p001', 1, 'leaf06_48_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« C’est une question de discipline, me disait plus tard le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这得靠守规矩，”小王子后来告诉我。{/layer}" id say_ch05_s02_p001
label leaf06_48_2:
    $ book_id, part06, leaf06 = ('ch05_s02_p001', 2, 'leaf06_48_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand on a terminé sa toilette du matin, il faut faire soigneusement la toilette de la planète.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“早上把自己梳洗好了，得再仔仔细细给星球梳洗一遍。{/layer}" id say_leaf06_48_2
label ch05_s02_p002:
label leaf06_49_1:
    $ book_id, part06, leaf06 = ('ch05_s02_p002', 1, 'leaf06_49_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il faut s’astreindre régulièrement à arracher les baobabs dès qu’on les distingue d’avec les rosiers auxquels{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}得规定自己按时拔猴面包树，一能把它们跟玫瑰分辨开就拔，{/layer}" id say_ch05_s02_p002
label leaf06_49_2:
    $ book_id, part06, leaf06 = ('ch05_s02_p002', 2, 'leaf06_49_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}ils ressemblent beaucoup quand ils sont très jeunes. C’est un travail très ennuyeux, mais très facile. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为它们很小的时候，跟玫瑰像极了。这活儿很乏味，可也很容易。”{/layer}" id say_leaf06_49_2
label leaf06_49_3:
    $ book_id, part06, leaf06 = ('ch05_s02_p002', 3, 'leaf06_49_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et un jour il me conseilla de m’appliquer à réussir un beau dessin, pour bien faire entrer ça dans la tête des enfants de chez moi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有一天，他劝我用心画一幅漂亮的画，好叫我家乡的孩子牢牢记住这件事。{/layer}" id say_leaf06_49_3
label leaf06_49_4:
    $ book_id, part06, leaf06 = ('ch05_s02_p002', 4, 'leaf06_49_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« S’ils voyagent un jour, me disait-il, ça pourra leur servir. Il est quelquefois sans inconvénient de remettre à plus tard son travail.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们哪天要出门旅行，”他说，“就用得着啦。有时候，把活儿往后拖一拖也无妨。{/layer}" id say_leaf06_49_4
label leaf06_49_5:
    $ book_id, part06, leaf06 = ('ch05_s02_p002', 5, 'leaf06_49_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais, s’il s’agit des baobabs, c’est toujours une catastrophe.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可要是猴面包树，一拖准要闯祸。{/layer}" id say_leaf06_49_5
label ch05_s02_p003:
label leaf06_50_1:
    $ book_id, part06, leaf06 = ('ch05_s02_p003', 1, 'leaf06_50_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai connu une planète, habitée par un paresseux. Il avait négligé trois arbustes… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我知道一颗星球，住着个懒汉。他没理会三棵小灌木……”{/layer}" id say_ch05_s02_p003
label ch05_s02_p004:
label leaf06_51_1:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 1, 'leaf06_51_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et, sur les indications du petit prince, j’ai dessiné cette planète-là. Je n’aime guère prendre le ton d’un moraliste.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我照小王子的指点画了那颗星球。我不大喜欢用教训人的口气说话。{/layer}" id say_ch05_s02_p004
label leaf06_51_2:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 2, 'leaf06_51_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais le danger des baobabs est si peu connu, et les risques courus par celui qui s’égarerait dans un astéroïde sont si considérables,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是知道猴面包树有多危险的人太少了，万一有人在一颗小行星上迷了路，冒的风险又太大，{/layer}" id say_leaf06_51_2
label leaf06_51_3:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 3, 'leaf06_51_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}que, pour une fois, je fais exception à ma réserve. Je dis : « Enfants ! Faites attention aux baobabs ! »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所以这一次，我破例不再保留。我要说：“孩子们！当心猴面包树！”{/layer}" id say_leaf06_51_3
label leaf06_51_4:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 4, 'leaf06_51_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est pour avertir mes amis d’un danger qu’ils frôlaient depuis longtemps, comme moi-même, sans le connaître,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的朋友们和我自己一样，长久以来都跟危险擦肩而过，自己却不知道。为了提醒他们，{/layer}" id say_leaf06_51_4
label leaf06_51_5:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 5, 'leaf06_51_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}que j’ai tant travaillé ce dessin-là. La leçon que je donnais en valait la peine.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我才在那幅画上花了这么多心血。这番教训值得我下这番功夫。{/layer}" id say_leaf06_51_5
label leaf06_51_6:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 6, 'leaf06_51_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Vous vous demanderez peut-être : Pourquoi n’y a-t-il pas, dans ce livre, d’autres dessins aussi grandioses que le dessin des baobabs ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你们也许会问，这本书里怎么没有别的画，像猴面包树那幅一样气派？{/layer}" id say_leaf06_51_6
label leaf06_51_7:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 7, 'leaf06_51_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La réponse est bien simple : J’ai essayé mais je n’ai pas pu réussir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}回答很简单。我试过，可没画成。{/layer}" id say_leaf06_51_7
label leaf06_51_8:
    $ book_id, part06, leaf06 = ('ch05_s02_p004', 8, 'leaf06_51_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand j’ai dessiné les baobabs j’ai été animé par le sentiment de l’urgence.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}画猴面包树时，我心里有股火烧眉毛般的急切劲儿。{/layer}" id say_leaf06_51_8
label ch06_s01_p001:
label leaf06_52_1:
    $ book_id, part06, leaf06 = ('ch06_s01_p001', 1, 'leaf06_52_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ah ! petit prince, j’ai compris, peu à peu, ainsi, ta petite vie mélancolique.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}啊！小王子，就这样，我渐渐懂得了你那带着淡淡忧伤的小小生活。{/layer}" id say_ch06_s01_p001
label leaf06_52_2:
    $ book_id, part06, leaf06 = ('ch06_s01_p001', 2, 'leaf06_52_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tu n’avais eu longtemps pour distraction que la douceur des couchers de soleil.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}很长一段日子，你唯一的消遣就是落日的温柔。{/layer}" id say_leaf06_52_2
label leaf06_52_3:
    $ book_id, part06, leaf06 = ('ch06_s01_p001', 3, 'leaf06_52_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai appris ce détail nouveau, le quatrième jour au matin, quand tu m’as dit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这件新鲜事，我是在第四天早晨知道的。那时你对我说：{/layer}" id say_leaf06_52_3
label leaf06_52_4:
    $ book_id, part06, leaf06 = ('ch06_s01_p001', 4, 'leaf06_52_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’aime bien les couchers de soleil. Allons voir un coucher de soleil…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我很喜欢看日落。咱们去看一回日落吧……”{/layer}" id say_leaf06_52_4
label ch06_s01_p002:
label leaf06_53_1:
    $ book_id, part06, leaf06 = ('ch06_s01_p002', 1, 'leaf06_53_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais il faut attendre…\n– Attendre quoi ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可是得等一等……”\n“等什么？”{/layer}" id say_ch06_s01_p002
label leaf06_53_2:
    $ book_id, part06, leaf06 = ('ch06_s01_p002', 2, 'leaf06_53_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Attendre que le soleil se couche.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“等太阳落下去呀。”{/layer}" id say_leaf06_53_2
label leaf06_53_3:
    $ book_id, part06, leaf06 = ('ch06_s01_p002', 3, 'leaf06_53_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tu as eu l’air très surpris d’abord, et puis tu as ri de toi-même. Et tu m’as dit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}起初你显得十分惊讶，随后自己笑起自己来。你对我说：{/layer}" id say_leaf06_53_3
label leaf06_53_4:
    $ book_id, part06, leaf06 = ('ch06_s01_p002', 4, 'leaf06_53_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je me crois toujours chez moi !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我老以为还在自己家呢！”{/layer}" id say_leaf06_53_4
label ch06_s01_p003:
label leaf06_54_1:
    $ book_id, part06, leaf06 = ('ch06_s01_p003', 1, 'leaf06_54_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}En effet. Quand il est midi aux États-Unis, le soleil, tout le monde le sait, se couche sur la France.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}的确，谁都知道，美国正午时，法国的太阳正在落山。{/layer}" id say_ch06_s01_p003
label leaf06_54_2:
    $ book_id, part06, leaf06 = ('ch06_s01_p003', 2, 'leaf06_54_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il suffirait de pouvoir aller en France en une minute pour assister au coucher de soleil.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}只消一分钟就能赶到法国的话，就看得上日落。{/layer}" id say_leaf06_54_2
label ch06_s02_p001:
label leaf06_55_1:
    $ book_id, part06, leaf06 = ('ch06_s02_p001', 1, 'leaf06_55_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Malheureusement la France est bien trop éloignée. Mais, sur ta si petite planète, il te suffisait de tirer ta chaise de quelques pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可惜法国实在太远。而在你那颗小小的星球上，你只消把椅子挪上几步，{/layer}" id say_ch06_s02_p001
label leaf06_55_2:
    $ book_id, part06, leaf06 = ('ch06_s02_p001', 2, 'leaf06_55_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et tu regardais le crépuscule chaque fois que tu le désirais…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}想看多少回暮色，就看多少回……{/layer}" id say_leaf06_55_2
label ch06_s02_p002:
label leaf06_56_1:
    $ book_id, part06, leaf06 = ('ch06_s02_p002', 1, 'leaf06_56_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Un jour, j’ai vu le soleil se coucher quarante-trois fois !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“有一天，我看了四十三次日落！”{/layer}" id say_ch06_s02_p002
label ch06_s02_p003:
label leaf06_57_1:
    $ book_id, part06, leaf06 = ('ch06_s02_p003', 1, 'leaf06_57_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et un peu plus tard tu ajoutais :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}过了一会儿，你又说：{/layer}" id say_ch06_s02_p003
label leaf06_57_2:
    $ book_id, part06, leaf06 = ('ch06_s02_p003', 2, 'leaf06_57_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu sais… quand on est tellement triste on aime les couchers de soleil…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你知道……人心里特别难过的时候，就喜欢看日落……”{/layer}" id say_leaf06_57_2
label ch06_s02_p004:
label leaf06_58_1:
    $ book_id, part06, leaf06 = ('ch06_s02_p004', 1, 'leaf06_58_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Le jour des quarante-trois fois tu étais donc tellement triste ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那么，看了四十三次的那天，你心里特别难过吧？”{/layer}" id say_ch06_s02_p004
label leaf06_58_2:
    $ book_id, part06, leaf06 = ('ch06_s02_p004', 2, 'leaf06_58_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais le petit prince ne répondit pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子没有回答。{/layer}" id say_leaf06_58_2
label ch07_s01_p001:
label leaf06_59_1:
    $ book_id, part06, leaf06 = ('ch07_s01_p001', 1, 'leaf06_59_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le cinquième jour, toujours grâce au mouton, ce secret de la vie du petit prince me fut révélé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第五天，又是多亏了羊，小王子生活里的这个秘密才向我揭开。{/layer}" id say_ch07_s01_p001
label leaf06_59_2:
    $ book_id, part06, leaf06 = ('ch07_s01_p001', 2, 'leaf06_59_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me demanda avec brusquerie, sans préambule, comme le fruit d’un problème longtemps médité en silence :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他没头没脑地突然问我，像是默默想了好久，才想出这么个问题：{/layer}" id say_leaf06_59_2
label ch07_s01_p002:
label leaf06_60_1:
    $ book_id, part06, leaf06 = ('ch07_s01_p002', 1, 'leaf06_60_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Un mouton, s’il mange les arbustes, il mange aussi les fleurs ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“羊既然吃小灌木，那它也吃花吗？”{/layer}" id say_ch07_s01_p002
label leaf06_60_2:
    $ book_id, part06, leaf06 = ('ch07_s01_p002', 2, 'leaf06_60_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Un mouton mange tout ce qu’il rencontre.\n– Même les fleurs qui ont des épines ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“羊碰见什么吃什么。”\n“连长刺的花也吃？”{/layer}" id say_leaf06_60_2
label leaf06_60_3:
    $ book_id, part06, leaf06 = ('ch07_s01_p002', 3, 'leaf06_60_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oui. Même les fleurs qui ont des épines.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“对。连长刺的花也吃。”{/layer}" id say_leaf06_60_3
label ch07_s01_p003:
label leaf06_61_1:
    $ book_id, part06, leaf06 = ('ch07_s01_p003', 1, 'leaf06_61_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors les épines, à quoi servent-elles ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那刺有什么用呢？”{/layer}" id say_ch07_s01_p003
label leaf06_61_2:
    $ book_id, part06, leaf06 = ('ch07_s01_p003', 2, 'leaf06_61_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je ne le savais pas. J’étais alors très occupé à essayer de dévisser un boulon trop serré de mon moteur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我不知道。当时我正忙着拧发动机上一颗上得太紧的螺栓。{/layer}" id say_leaf06_61_2
label leaf06_61_3:
    $ book_id, part06, leaf06 = ('ch07_s01_p003', 3, 'leaf06_61_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’étais très soucieux car ma panne commençait de m’apparaître comme très grave,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我很发愁，渐渐觉得故障非常严重，{/layer}" id say_leaf06_61_3
label leaf06_61_4:
    $ book_id, part06, leaf06 = ('ch07_s01_p003', 4, 'leaf06_61_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et l’eau à boire qui s’épuisait me faisait craindre le pire.\n– Les épines, à quoi servent-elles ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}喝的水又快没了，我担心最坏的事要来了。\n“刺有什么用呢？”{/layer}" id say_leaf06_61_4
label ch07_s01_p004:
label leaf06_62_1:
    $ book_id, part06, leaf06 = ('ch07_s01_p004', 1, 'leaf06_62_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince ne renonçait jamais à une question, une fois qu’il l’avait posée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子一旦问了个问题，是决不会放弃的。{/layer}" id say_ch07_s01_p004
label leaf06_62_2:
    $ book_id, part06, leaf06 = ('ch07_s01_p004', 2, 'leaf06_62_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’étais irrité par mon boulon et je répondis n’importe quoi :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那颗螺栓弄得我心烦，便随口答道：{/layer}" id say_leaf06_62_2
label leaf06_62_3:
    $ book_id, part06, leaf06 = ('ch07_s01_p004', 3, 'leaf06_62_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les épines, ça ne sert à rien, c’est de la pure méchanceté de la part des fleurs !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“刺呀，一点儿用也没有，纯粹是花儿使坏！”{/layer}" id say_leaf06_62_3
label leaf06_62_4:
    $ book_id, part06, leaf06 = ('ch07_s01_p004', 4, 'leaf06_62_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oh !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“噢！”{/layer}" id say_leaf06_62_4
label ch07_s02_p001:
label leaf06_63_1:
    $ book_id, part06, leaf06 = ('ch07_s02_p001', 1, 'leaf06_63_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais après un silence il me lança, avec une sorte de rancune :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}沉默了一阵，他却带着几分怨气冲我说：{/layer}" id say_ch07_s02_p001
label leaf06_63_2:
    $ book_id, part06, leaf06 = ('ch07_s02_p001', 2, 'leaf06_63_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne te crois pas ! Les fleurs sont faibles. Elles sont naïves.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我不信！花儿很弱小。她们很天真。{/layer}" id say_leaf06_63_2
label leaf06_63_3:
    $ book_id, part06, leaf06 = ('ch07_s02_p001', 3, 'leaf06_63_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles se rassurent comme elles peuvent. Elles se croient terribles avec leurs épines…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她们想尽办法给自己壮胆。有了刺，就以为自己厉害得不得了……”{/layer}" id say_leaf06_63_3
label ch07_s02_p002:
label leaf06_64_1:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 1, 'leaf06_64_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je ne répondis rien. À cet instant-là je me disais : « Si ce boulon résiste encore, je le ferai sauter d’un coup de marteau. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我没作声。那一刻我正想：“这颗螺栓要是还不听话，我就一锤子敲掉它。”{/layer}" id say_ch07_s02_p002
label leaf06_64_2:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 2, 'leaf06_64_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince dérangea de nouveau mes réflexions :\n– Et tu crois, toi, que les fleurs…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子又打断了我的思路：\n“那你，你以为花儿……”{/layer}" id say_leaf06_64_2
label leaf06_64_3:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 3, 'leaf06_64_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais non ! Mais non ! Je ne crois rien ! J’ai répondu n’importe quoi. Je m’occupe, moi, de choses sérieuses !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没有！没有！我什么也没以为！我随口瞎说的。我呀，正忙着干正经事呢！”{/layer}" id say_leaf06_64_3
label leaf06_64_4:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 4, 'leaf06_64_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me regarda stupéfait.\n– De choses sérieuses !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他惊愕地看着我。\n“正经事！”{/layer}" id say_leaf06_64_4
label leaf06_64_5:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 5, 'leaf06_64_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me voyait, mon marteau à la main, et les doigts noirs de cambouis, penché sur un objet qui lui semblait très laid.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他看见我手里攥着锤子，指头沾满黑油，俯身对着一件在他看来丑极了的东西。{/layer}" id say_leaf06_64_5
label leaf06_64_6:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 6, 'leaf06_64_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu parles comme les grandes personnes !\nÇa me fit un peu honte. Mais, impitoyable, il ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你说起话来跟大人一样！”\n我有些羞愧。他却毫不留情地又加了一句：{/layer}" id say_leaf06_64_6
label leaf06_64_7:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 7, 'leaf06_64_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu confonds tout… tu mélanges tout !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你什么都弄混了……全搅和在一块儿了！”{/layer}" id say_leaf06_64_7
label leaf06_64_8:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 8, 'leaf06_64_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il était vraiment très irrité. Il secouait au vent des cheveux tout dorés :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他真生气了。一头金灿灿的头发在风里甩来甩去：{/layer}" id say_leaf06_64_8
label leaf06_64_9:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 9, 'leaf06_64_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je connais une planète où il y a un Monsieur cramoisi. Il n’a jamais respiré une fleur. Il n’a jamais regardé une étoile.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我知道一颗星球，上面有位脸红得发紫的先生。他从没闻过一朵花。从没看过一颗星。{/layer}" id say_leaf06_64_9
label leaf06_64_10:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 10, 'leaf06_64_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il n’a jamais aimé personne. Il n’a jamais rien fait d’autre que des additions.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他从没爱过谁。除了做加法，他什么也没干过。{/layer}" id say_leaf06_64_10
label leaf06_64_11:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 11, 'leaf06_64_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et toute la journée il répète comme toi : « Je suis un homme sérieux ! Je suis un homme sérieux ! »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他整天像你一样反复说：‘我是个正经人！我是个正经人！’{/layer}" id say_leaf06_64_11
label leaf06_64_12:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 12, 'leaf06_64_12')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et ça le fait gonfler d’orgueil. Mais ce n’est pas un homme, c’est un champignon !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}说得自己骄傲得直发胀。可他算什么人，他是个蘑菇！”{/layer}" id say_leaf06_64_12
label leaf06_64_13:
    $ book_id, part06, leaf06 = ('ch07_s02_p002', 13, 'leaf06_64_13')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Un quoi ?\n– Un champignon !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“是个什么？”\n“蘑菇！”{/layer}" id say_leaf06_64_13
label ch07_s02_p003:
label leaf06_65_1:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 1, 'leaf06_65_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince était maintenant tout pâle de colère.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这时小王子气得脸都白了。{/layer}" id say_ch07_s02_p003
label leaf06_65_2:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 2, 'leaf06_65_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il y a des millions d’années que les fleurs fabriquent des épines.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“几百万年来，花儿一直在长刺。{/layer}" id say_leaf06_65_2
label leaf06_65_3:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 3, 'leaf06_65_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il y a des millions d’années que les moutons mangent quand même les fleurs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}几百万年来，羊照样吃花。{/layer}" id say_leaf06_65_3
label leaf06_65_4:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 4, 'leaf06_65_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et ce n’est pas sérieux de chercher à comprendre pourquoi elles se donnent tant de mal pour se fabriquer des épines{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}花儿这么费劲，偏要长出些从来派不上用场的刺，{/layer}" id say_leaf06_65_4
label leaf06_65_5:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 5, 'leaf06_65_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}qui ne servent jamais à rien ? Ce n’est pas important la guerre des moutons et des fleurs ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}想弄明白这是为什么，就不算正经事吗？羊和花儿的战争就不重要吗？{/layer}" id say_leaf06_65_5
label leaf06_65_6:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 6, 'leaf06_65_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ce n’est pas plus sérieux et plus important que les additions d’un gros Monsieur rouge ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不比一个胖胖的红脸先生的加法更正经、更重要吗？{/layer}" id say_leaf06_65_6
label leaf06_65_7:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 7, 'leaf06_65_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et si je connais, moi, une fleur unique au monde, qui n’existe nulle part, sauf dans ma planète,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}要是我认识一朵世上独一无二的花，除了我的星球，哪儿都没有，{/layer}" id say_leaf06_65_7
label leaf06_65_8:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 8, 'leaf06_65_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et qu’un petit mouton peut anéantir d’un seul coup, comme ça, un matin,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}一只小羊却可能在某个早晨，就那么一下子把她毁了，{/layer}" id say_leaf06_65_8
label leaf06_65_9:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 9, 'leaf06_65_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}sans se rendre compte de ce qu’il fait, ce n’est pas important ça !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}连自己干了什么都不知道，这也不重要吗！”{/layer}" id say_leaf06_65_9
label leaf06_65_10:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 10, 'leaf06_65_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il rougit, puis reprit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他的脸涨红了，又说：{/layer}" id say_leaf06_65_10
label leaf06_65_11:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 11, 'leaf06_65_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Si quelqu’un aime une fleur qui n’existe qu’à un exemplaire dans les millions et les millions d’étoiles,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“要是有人爱上了一朵花，千千万万颗星星上只有那么一朵，{/layer}" id say_leaf06_65_11
label leaf06_65_12:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 12, 'leaf06_65_12')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}ça suffit pour qu’il soit heureux quand il les regarde. Il se dit : « Ma fleur est là quelque part… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那么他只要望着星星，就很幸福了。他会想：‘我的花就在那儿的某个地方……’{/layer}" id say_leaf06_65_12
label leaf06_65_13:
    $ book_id, part06, leaf06 = ('ch07_s02_p003', 13, 'leaf06_65_13')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais si le mouton mange la fleur, c’est pour lui comme si, brusquement, toutes les étoiles s’éteignaient ! Et ce n’est pas important ça !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可要是羊吃了那朵花，对他来说，就好像所有的星星一下子全熄灭了！这还不重要吗！”{/layer}" id say_leaf06_65_13
label ch07_s02_p004:
label leaf06_66_1:
    $ book_id, part06, leaf06 = ('ch07_s02_p004', 1, 'leaf06_66_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il ne put rien dire de plus. Il éclata brusquement en sanglots. La nuit était tombée. J’avais lâché mes outils.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他再也说不下去了，突然抽抽噎噎地哭起来。天已经黑了。我松手放下了工具。{/layer}" id say_ch07_s02_p004
label leaf06_66_2:
    $ book_id, part06, leaf06 = ('ch07_s02_p004', 2, 'leaf06_66_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je me moquais bien de mon marteau, de mon boulon, de la soif et de la mort.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}什么锤子、螺栓，什么口渴和死亡，我全不在乎了。{/layer}" id say_leaf06_66_2
label ch07_s02_p005:
label leaf06_67_1:
    $ book_id, part06, leaf06 = ('ch07_s02_p005', 1, 'leaf06_67_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il y avait, sur une étoile, une planète, la mienne, la Terre, un petit prince à consoler ! Je le pris dans les bras.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有一颗星，一颗行星，我的星球，地球，上面有个小王子等我安慰呢！我把他抱在怀里。{/layer}" id say_ch07_s02_p005
label leaf06_67_2:
    $ book_id, part06, leaf06 = ('ch07_s02_p005', 2, 'leaf06_67_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je le berçai. Je lui disais : « La fleur que tu aimes n’est pas en danger… Je lui dessinerai une muselière, à ton mouton…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我轻轻摇着他。我说：“你爱的花儿没有危险……我会给它画个口套，给你的羊……{/layer}" id say_leaf06_67_2
label leaf06_67_3:
    $ book_id, part06, leaf06 = ('ch07_s02_p005', 3, 'leaf06_67_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je te dessinerai une armure pour ta fleur… Je… » Je ne savais pas trop quoi dire. Je me sentais très maladroit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我会给你的花画一副盔甲……我……”我不知道说什么好。我觉得自己笨极了。{/layer}" id say_leaf06_67_3
label leaf06_67_4:
    $ book_id, part06, leaf06 = ('ch07_s02_p005', 4, 'leaf06_67_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je ne savais comment l’atteindre, où le rejoindre… C’est tellement mystérieux, le pays des larmes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我不知道怎样才能走进他心里，到哪儿去跟他相会……泪水的国度，是那么神秘。{/layer}" id say_leaf06_67_4
label ch08_s01_p001:
label leaf06_68_1:
    $ book_id, part06, leaf06 = ('ch08_s01_p001', 1, 'leaf06_68_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’appris bien vite à mieux connaître cette fleur. Il y avait toujours eu, sur la planète du petit prince,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我很快就对这朵花有了更多的了解。小王子的星球上向来有些{/layer}" id say_ch08_s01_p001
label leaf06_68_2:
    $ book_id, part06, leaf06 = ('ch08_s01_p001', 2, 'leaf06_68_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}des fleurs très simples, ornées d’un seul rang de pétales, et qui ne tenaient point de place, et qui ne dérangeaient personne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}十分朴素的花，只戴着一圈花瓣，既不占地方，也不打扰谁。{/layer}" id say_leaf06_68_2
label leaf06_68_3:
    $ book_id, part06, leaf06 = ('ch08_s01_p001', 3, 'leaf06_68_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles apparaissaient un matin dans l’herbe, et puis elles s’éteignaient le soir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她们早晨在草丛里露面，到了晚上便悄然凋谢。{/layer}" id say_leaf06_68_3
label leaf06_68_4:
    $ book_id, part06, leaf06 = ('ch08_s01_p001', 4, 'leaf06_68_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais celle-là avait germé un jour, d’une graine apportée d’on ne sait où,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可这一朵呢，有一天，一粒不知从哪儿来的种子发了芽，{/layer}" id say_leaf06_68_4
label ch08_s01_p002:
label leaf06_69_1:
    $ book_id, part06, leaf06 = ('ch08_s01_p002', 1, 'leaf06_69_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et le petit prince avait surveillé de très près cette brindille qui ne ressemblait pas aux autres brindilles.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这枝嫩芽跟别的都不一样，小王子一直紧紧盯着它。{/layer}" id say_ch08_s01_p002
label leaf06_69_2:
    $ book_id, part06, leaf06 = ('ch08_s01_p002', 2, 'leaf06_69_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ça pouvait être un nouveau genre de baobab. Mais l’arbuste cessa vite de croître, et commença de préparer une fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}没准是种新式的猴面包树呢。可是小苗很快就不再长高，开始酝酿一朵花。{/layer}" id say_leaf06_69_2
label leaf06_69_3:
    $ book_id, part06, leaf06 = ('ch08_s01_p002', 3, 'leaf06_69_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince, qui assistait à l’installation d’un bouton énorme, sentait bien qu’il en sortirait une apparition miraculeuse,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子眼看着一个硕大的花苞渐渐成形，心里知道准会有个奇迹从里面冒出来。{/layer}" id say_leaf06_69_3
label ch08_s01_p003:
label leaf06_70_1:
    $ book_id, part06, leaf06 = ('ch08_s01_p003', 1, 'leaf06_70_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}mais la fleur n’en finissait pas de se préparer à être belle, à l’abri de sa chambre verte. Elle choisissait avec soin ses couleurs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可那朵花躲在她绿色的小房间里，没完没了地准备着，要把自己打扮得漂漂亮亮的。她仔细挑选颜色，{/layer}" id say_ch08_s01_p003
label leaf06_70_2:
    $ book_id, part06, leaf06 = ('ch08_s01_p003', 2, 'leaf06_70_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elle s’habillait lentement, elle ajustait un à un ses pétales. Elle ne voulait pas sortir toute fripée comme les coquelicots.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}慢慢穿戴，一片一片理好花瓣。她不肯像虞美人那样，皱巴巴地就跑出来。{/layer}" id say_leaf06_70_2
label leaf06_70_3:
    $ book_id, part06, leaf06 = ('ch08_s01_p003', 3, 'leaf06_70_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elle ne voulait apparaître que dans le plein rayonnement de sa beauté. Eh ! oui. Elle était très coquette !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她非得等自己美得光彩照人才肯露面。唉，可不是嘛。她可爱打扮啦！{/layer}" id say_leaf06_70_3
label leaf06_70_4:
    $ book_id, part06, leaf06 = ('ch08_s01_p003', 4, 'leaf06_70_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Sa toilette mystérieuse avait donc duré des jours et des jours.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就这样，她神神秘秘地梳妆打扮了好多好多天。{/layer}" id say_leaf06_70_4
label ch08_s01_p004:
label leaf06_71_1:
    $ book_id, part06, leaf06 = ('ch08_s01_p004', 1, 'leaf06_71_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et puis voici qu’un matin, justement à l’heure du lever du soleil, elle s’était montrée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}终于，有一天早晨，恰好在太阳升起的那一刻，她露面了。{/layer}" id say_ch08_s01_p004
label leaf06_71_2:
    $ book_id, part06, leaf06 = ('ch08_s01_p004', 2, 'leaf06_71_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et elle, qui avait travaillé avec tant de précision, dit en bâillant :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她费了那么多心思，做得那么细致，开口却打了个呵欠：{/layer}" id say_leaf06_71_2
label leaf06_71_3:
    $ book_id, part06, leaf06 = ('ch08_s01_p004', 3, 'leaf06_71_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! Je me réveille à peine… Je vous demande pardon… Je suis encore toute décoiffée…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！我才刚醒……请您原谅……我的头发还全乱着呢……”{/layer}" id say_leaf06_71_3
label ch08_s01_p005:
label leaf06_72_1:
    $ book_id, part06, leaf06 = ('ch08_s01_p005', 1, 'leaf06_72_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince, alors, ne put contenir son admiration :\n– Que vous êtes belle !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这时，小王子再也忍不住要赞叹了：\n“您真美呀！”{/layer}" id say_ch08_s01_p005
label leaf06_72_2:
    $ book_id, part06, leaf06 = ('ch08_s01_p005', 2, 'leaf06_72_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– N’est-ce pas, répondit doucement la fleur. Et je suis née en même temps que le soleil…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可不是吗？”花儿轻声答道，“我和太阳是同时诞生的呢……”{/layer}" id say_leaf06_72_2
label leaf06_72_3:
    $ book_id, part06, leaf06 = ('ch08_s01_p005', 3, 'leaf06_72_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince devina bien qu’elle n’était pas trop modeste, mais elle était si émouvante !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子看得出她不大谦虚，可她多么动人啊！{/layer}" id say_leaf06_72_3
label leaf06_72_4:
    $ book_id, part06, leaf06 = ('ch08_s01_p005', 4, 'leaf06_72_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est l’heure, je crois, du petit déjeuner, avait-elle bientôt ajouté, auriez-vous la bonté de penser à moi…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我想，该用早餐了，”没一会儿她又说，“能不能劳驾您也想着点儿我……”{/layer}" id say_leaf06_72_4
label leaf06_72_5:
    $ book_id, part06, leaf06 = ('ch08_s01_p005', 5, 'leaf06_72_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et le petit prince, tout confus, ayant été chercher un arrosoir d’eau fraîche, avait servi la fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子慌忙取来一壶清水，伺候花儿用餐。{/layer}" id say_leaf06_72_5
label ch08_s02_p001:
label leaf06_73_1:
    $ book_id, part06, leaf06 = ('ch08_s02_p001', 1, 'leaf06_73_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ainsi l’avait-elle bien vite tourmenté par sa vanité un peu ombrageuse.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她那有点儿敏感的虚荣心，很快便叫他吃尽了苦头。{/layer}" id say_ch08_s02_p001
label leaf06_73_2:
    $ book_id, part06, leaf06 = ('ch08_s02_p001', 2, 'leaf06_73_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Un jour, par exemple, parlant de ses quatre épines, elle avait dit au petit prince :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}譬如有一天，说起自己的四根刺，她对小王子说：{/layer}" id say_leaf06_73_2
label leaf06_73_3:
    $ book_id, part06, leaf06 = ('ch08_s02_p001', 3, 'leaf06_73_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ils peuvent venir, les tigres, avec leurs griffes !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“让老虎带着爪子来好了！”{/layer}" id say_leaf06_73_3
label leaf06_73_4:
    $ book_id, part06, leaf06 = ('ch08_s02_p001', 4, 'leaf06_73_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il n’y a pas de tigres sur ma planète, avait objecté le petit prince, et puis les tigres ne mangent pas l’herbe.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我的星球上没有老虎，”小王子反驳道，“再说，老虎也不吃草。”{/layer}" id say_leaf06_73_4
label leaf06_73_5:
    $ book_id, part06, leaf06 = ('ch08_s02_p001', 5, 'leaf06_73_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne suis pas une herbe, avait doucement répondu la fleur.\n– Pardonnez-moi…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我可不是草。”花儿轻声回答。\n“请原谅……”{/layer}" id say_leaf06_73_5
label leaf06_73_6:
    $ book_id, part06, leaf06 = ('ch08_s02_p001', 6, 'leaf06_73_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne crains rien des tigres, mais j’ai horreur des courants d’air. Vous n’auriez pas un paravent ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“老虎我一点儿也不怕，可我最讨厌穿堂风。您有没有一架屏风呀？”{/layer}" id say_leaf06_73_6
label leaf06_73_7:
    $ book_id, part06, leaf06 = ('ch08_s02_p001', 7, 'leaf06_73_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Horreur des courants d’air… ce n’est pas de chance, pour une plante, avait remarqué le petit prince. Cette fleur est bien compliquée… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“讨厌穿堂风……身为一棵植物，真够倒霉的，”小王子心想，“这朵花真复杂……”{/layer}" id say_leaf06_73_7
label ch08_s02_p002:
label leaf06_74_1:
    $ book_id, part06, leaf06 = ('ch08_s02_p002', 1, 'leaf06_74_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Le soir vous me mettrez sous globe. Il fait très froid chez vous. C’est mal installé. Là d’où je viens…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“晚上您得给我罩上玻璃罩。您这儿太冷了。安顿得不大好。在我来的地方……”{/layer}" id say_ch08_s02_p002
label ch08_s02_p003:
label leaf06_75_1:
    $ book_id, part06, leaf06 = ('ch08_s02_p003', 1, 'leaf06_75_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais elle s’était interrompue. Elle était venue sous forme de graine. Elle n’avait rien pu connaître des autres mondes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她突然住了口。她来的时候还是一粒种子，哪里可能知道别的世界是什么样。{/layer}" id say_ch08_s02_p003
label leaf06_75_2:
    $ book_id, part06, leaf06 = ('ch08_s02_p003', 2, 'leaf06_75_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Humiliée de s’être laissé surprendre à préparer un mensonge aussi naïf,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她刚要编一个这么幼稚的谎，就给人撞破了，觉得很丢脸，{/layer}" id say_leaf06_75_2
label leaf06_75_3:
    $ book_id, part06, leaf06 = ('ch08_s02_p003', 3, 'leaf06_75_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}elle avait toussé deux ou trois fois, pour mettre le petit prince dans son tort :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是咳了两三声，好让理亏的变成小王子：{/layer}" id say_leaf06_75_3
label leaf06_75_4:
    $ book_id, part06, leaf06 = ('ch08_s02_p003', 4, 'leaf06_75_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce paravent ?…\n– J’allais le chercher mais vous me parliez !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“屏风呢？……”\n“我正要去找，可您在跟我说话呀！”{/layer}" id say_leaf06_75_4
label leaf06_75_5:
    $ book_id, part06, leaf06 = ('ch08_s02_p003', 5, 'leaf06_75_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors elle avait forcé sa toux pour lui infliger quand même des remords.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她就使劲咳起来，横竖得叫他心里过意不去。{/layer}" id say_leaf06_75_5
label ch08_s02_p004:
label leaf06_76_1:
    $ book_id, part06, leaf06 = ('ch08_s02_p004', 1, 'leaf06_76_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ainsi le petit prince, malgré la bonne volonté de son amour, avait vite douté d’elle.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就这样，小王子尽管满怀爱意，一心想待她好，还是很快就对她起了疑心。{/layer}" id say_ch08_s02_p004
label leaf06_76_2:
    $ book_id, part06, leaf06 = ('ch08_s02_p004', 2, 'leaf06_76_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il avait pris au sérieux des mots sans importance, et était devenu très malheureux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他把些无关紧要的话当了真，变得很不快活。{/layer}" id say_leaf06_76_2
label leaf06_76_3:
    $ book_id, part06, leaf06 = ('ch08_s02_p004', 3, 'leaf06_76_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« J’aurais dû ne pas l’écouter, me confia-t-il un jour, il ne faut jamais écouter les fleurs. Il faut les regarder et les respirer.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我那时不该听她说话，”有一天他向我吐露心事，“千万别听花儿说什么。该看看她们，闻闻她们。{/layer}" id say_leaf06_76_3
label leaf06_76_4:
    $ book_id, part06, leaf06 = ('ch08_s02_p004', 4, 'leaf06_76_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La mienne embaumait ma planète, mais je ne savais pas m’en réjouir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的花让整颗星球都香了，我却不知道该为这高兴。{/layer}" id say_leaf06_76_4
label leaf06_76_5:
    $ book_id, part06, leaf06 = ('ch08_s02_p004', 5, 'leaf06_76_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cette histoire de griffes, qui m’avait tellement agacé, eût dû m’attendrir… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她说爪子那件事，把我惹得那么烦，本该叫我心软才对……”{/layer}" id say_leaf06_76_5
label ch08_s02_p005:
label leaf06_77_1:
    $ book_id, part06, leaf06 = ('ch08_s02_p005', 1, 'leaf06_77_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me confia encore :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他还向我吐露说：{/layer}" id say_ch08_s02_p005
label leaf06_77_2:
    $ book_id, part06, leaf06 = ('ch08_s02_p005', 2, 'leaf06_77_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Je n’ai alors rien su comprendre ! J’aurais dû la juger sur les actes et non sur les mots. Elle m’embaumait et m’éclairait.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那时我什么也不懂！我该凭她做的事来判断她，不该凭她说的话。她给了我芬芳，给了我光亮。{/layer}" id say_leaf06_77_2
label leaf06_77_3:
    $ book_id, part06, leaf06 = ('ch08_s02_p005', 3, 'leaf06_77_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je n’aurais jamais dû m’enfuir ! J’aurais dû deviner sa tendresse derrière ses pauvres ruses.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我真不该逃走！在她那些笨拙的小花招背后，我该猜到她的温柔。{/layer}" id say_leaf06_77_3
label leaf06_77_4:
    $ book_id, part06, leaf06 = ('ch08_s02_p005', 4, 'leaf06_77_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les fleurs sont si contradictoires ! Mais j’étais trop jeune pour savoir l’aimer. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}花儿是那么自相矛盾！可我那时太小了，还不懂得怎样爱她。”{/layer}" id say_leaf06_77_4
label ch09_s01_p001:
label leaf06_78_1:
    $ book_id, part06, leaf06 = ('ch09_s01_p001', 1, 'leaf06_78_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je crois qu’il profita, pour son évasion, d’une migration d’oiseaux sauvages. Au matin du départ il mit sa planète bien en ordre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我想，他是趁着一群野鸟迁徙的机会出走的。动身那天早上，他把星球收拾得井井有条。{/layer}" id say_ch09_s01_p001
label ch09_s01_p002:
label leaf06_79_1:
    $ book_id, part06, leaf06 = ('ch09_s01_p002', 1, 'leaf06_79_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il ramona soigneusement ses volcans en activité. Il possédait deux volcans en activité.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他仔细疏通了还在燃烧的火山。他有两座活火山，{/layer}" id say_ch09_s01_p002
label leaf06_79_2:
    $ book_id, part06, leaf06 = ('ch09_s01_p002', 2, 'leaf06_79_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et c’était bien commode pour faire chauffer le petit déjeuner du matin. Il possédait aussi un volcan éteint.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}早上热一热早饭，方便极了。他还有一座死火山。{/layer}" id say_leaf06_79_2
label ch09_s01_p003:
label leaf06_80_1:
    $ book_id, part06, leaf06 = ('ch09_s01_p003', 1, 'leaf06_80_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais, comme il disait, « On ne sait jamais ! » Il ramona donc également le volcan éteint.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不过，照他的话说，“谁知道呢！”所以他连死火山也疏通了。{/layer}" id say_ch09_s01_p003
label leaf06_80_2:
    $ book_id, part06, leaf06 = ('ch09_s01_p003', 2, 'leaf06_80_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}S’ils sont bien ramonés, les volcans brûlent doucement et régulièrement, sans éruptions.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}火山要是疏通得好，就会文文静静、均均匀匀地烧着，不会喷发。{/layer}" id say_leaf06_80_2
label leaf06_80_3:
    $ book_id, part06, leaf06 = ('ch09_s01_p003', 3, 'leaf06_80_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les éruptions volcaniques sont comme des feux de cheminée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}火山喷发就跟烟囱里着了火一样。{/layer}" id say_leaf06_80_3
label leaf06_80_4:
    $ book_id, part06, leaf06 = ('ch09_s01_p003', 4, 'leaf06_80_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Évidemment sur notre terre nous sommes beaucoup trop petits pour ramoner nos volcans. C’est pourquoi ils nous causent des tas d’ennuis.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}当然，在地球上，我们个头太小，没法疏通我们的火山。所以它们给我们惹了许许多多麻烦。{/layer}" id say_leaf06_80_4
label ch09_s01_p004:
label leaf06_81_1:
    $ book_id, part06, leaf06 = ('ch09_s01_p004', 1, 'leaf06_81_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince arracha aussi, avec un peu de mélancolie, les dernières pousses de baobabs. Il croyait ne jamais devoir revenir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子还带着几分惆怅，拔掉了最后几株猴面包树苗。他以为自己再也不会回来了。{/layer}" id say_ch09_s01_p004
label leaf06_81_2:
    $ book_id, part06, leaf06 = ('ch09_s01_p004', 2, 'leaf06_81_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais tous ces travaux familiers lui parurent, ce matin-là, extrêmement doux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是那天早上，这些做惯了的活儿，在他看来竟分外亲切。{/layer}" id say_leaf06_81_2
label ch09_s02_p001:
label leaf06_82_1:
    $ book_id, part06, leaf06 = ('ch09_s02_p001', 1, 'leaf06_82_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et, quand il arrosa une dernière fois la fleur, et se prépara à la mettre à l’abri sous son globe, il se découvrit l’envie de pleurer.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}等他最后一次给花儿浇了水，准备把她护在玻璃罩底下，他才发觉自己想哭。{/layer}" id say_ch09_s02_p001
label leaf06_82_2:
    $ book_id, part06, leaf06 = ('ch09_s02_p001', 2, 'leaf06_82_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Adieu, dit-il à la fleur.\nMais elle ne lui répondit pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“再见。”他对花儿说。\n可是她没回答。{/layer}" id say_leaf06_82_2
label leaf06_82_3:
    $ book_id, part06, leaf06 = ('ch09_s02_p001', 3, 'leaf06_82_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Adieu, répéta-t-il.\nLa fleur toussa. Mais ce n’était pas à cause de son rhume.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“再见。”他又说了一遍。\n花儿咳嗽了。这回可不是因为伤风。{/layer}" id say_leaf06_82_3
label ch09_s02_p002:
label leaf06_83_1:
    $ book_id, part06, leaf06 = ('ch09_s02_p002', 1, 'leaf06_83_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’ai été sotte, lui dit-elle enfin. Je te demande pardon. Tâche d’être heureux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我从前真傻，”她终于开了口，“请你原谅我。要努力让自己幸福啊。”{/layer}" id say_ch09_s02_p002
label leaf06_83_2:
    $ book_id, part06, leaf06 = ('ch09_s02_p002', 2, 'leaf06_83_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il fut surpris par l’absence de reproches. Il restait là tout déconcerté, le globe en l’air. Il ne comprenait pas cette douceur calme.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她竟一句也没埋怨，叫他很意外。他不知所措地站在那里，玻璃罩还举在半空。他不懂这份平静的温柔。{/layer}" id say_leaf06_83_2
label leaf06_83_3:
    $ book_id, part06, leaf06 = ('ch09_s02_p002', 3, 'leaf06_83_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais oui, je t’aime, lui dit la fleur. Tu n’en as rien su, par ma faute. Cela n’a aucune importance.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“是呀，我爱你，”花儿对他说，“你一点儿也不知道，怪我。这都不要紧。{/layer}" id say_leaf06_83_3
label leaf06_83_4:
    $ book_id, part06, leaf06 = ('ch09_s02_p002', 4, 'leaf06_83_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais tu as été aussi sot que moi. Tâche d’être heureux… Laisse ce globe tranquille. Je n’en veux plus.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不过，你跟我一样傻。要努力让自己幸福啊……别管那个玻璃罩了。我不要它了。”{/layer}" id say_leaf06_83_4
label ch09_s02_p003:
label leaf06_84_1:
    $ book_id, part06, leaf06 = ('ch09_s02_p003', 1, 'leaf06_84_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais le vent…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可是风……”{/layer}" id say_ch09_s02_p003
label leaf06_84_2:
    $ book_id, part06, leaf06 = ('ch09_s02_p003', 2, 'leaf06_84_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne suis pas si enrhumée que ça… L’air frais de la nuit me fera du bien. Je suis une fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我的伤风没那么厉害……夜里的凉风对我有好处。我是一朵花呀。”{/layer}" id say_leaf06_84_2
label leaf06_84_3:
    $ book_id, part06, leaf06 = ('ch09_s02_p003', 3, 'leaf06_84_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais les bêtes…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可是野兽……”{/layer}" id say_leaf06_84_3
label ch09_s02_p004:
label leaf06_85_1:
    $ book_id, part06, leaf06 = ('ch09_s02_p004', 1, 'leaf06_85_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il faut bien que je supporte deux ou trois chenilles si je veux connaître les papillons. Il paraît que c’est tellement beau.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我要想认识蝴蝶，总得容忍两三条毛毛虫。听说蝴蝶美极了。{/layer}" id say_ch09_s02_p004
label leaf06_85_2:
    $ book_id, part06, leaf06 = ('ch09_s02_p004', 2, 'leaf06_85_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Sinon qui me rendra visite ? Tu seras loin, toi. Quant aux grosses bêtes, je ne crains rien. J’ai mes griffes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不然谁来看我呢？你呀，会在很远的地方。至于大野兽，我才不怕。我有爪子。”{/layer}" id say_leaf06_85_2
label leaf06_85_3:
    $ book_id, part06, leaf06 = ('ch09_s02_p004', 3, 'leaf06_85_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et elle montrait naïvement ses quatre épines. Puis elle ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她天真地亮出自己的四根刺。接着又说：{/layer}" id say_leaf06_85_3
label ch09_s02_p005:
label leaf06_86_1:
    $ book_id, part06, leaf06 = ('ch09_s02_p005', 1, 'leaf06_86_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ne traîne pas comme ça, c’est agaçant. Tu as décidé de partir. Va-t’en.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“别这么磨磨蹭蹭的，真烦人。你已经决定要走了。走吧。”{/layer}" id say_ch09_s02_p005
label leaf06_86_2:
    $ book_id, part06, leaf06 = ('ch09_s02_p005', 2, 'leaf06_86_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Car elle ne voulait pas qu’il la vît pleurer. C’était une fleur tellement orgueilleuse…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为她不想让他看见她哭。她是朵多么骄傲的花啊……{/layer}" id say_leaf06_86_2
label ch10_s01_p001:
label leaf06_87_1:
    $ book_id, part06, leaf06 = ('ch10_s01_p001', 1, 'leaf06_87_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il se trouvait dans la région des astéroïdes 325, 326, 327, 328, 329 et 330.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他当时在325、326、327、328、329和330号小行星附近。{/layer}" id say_ch10_s01_p001
label leaf06_87_2:
    $ book_id, part06, leaf06 = ('ch10_s01_p001', 2, 'leaf06_87_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il commença donc par les visiter pour y chercher une occupation et pour s’instruire.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是他先去挨个儿拜访，想找点事做，也长长见识。{/layer}" id say_leaf06_87_2
label leaf06_87_3:
    $ book_id, part06, leaf06 = ('ch10_s01_p001', 3, 'leaf06_87_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La première était habitée par un roi. Le roi siégeait, habillé de pourpre et d’hermine, sur un trône très simple et cependant majestueux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第一颗星球上住着一位国王。国王身披紫袍和白鼬皮，端坐在一张十分简朴却又威严的宝座上。{/layer}" id say_leaf06_87_3
label ch10_s01_p002:
label leaf06_88_1:
    $ book_id, part06, leaf06 = ('ch10_s01_p002', 1, 'leaf06_88_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! Voilà un sujet, s’écria le roi quand il aperçut le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！来了个臣民！”国王一看见小王子就喊了起来。{/layer}" id say_ch10_s01_p002
label leaf06_88_2:
    $ book_id, part06, leaf06 = ('ch10_s01_p002', 2, 'leaf06_88_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et le petit prince se demanda :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子心想：{/layer}" id say_leaf06_88_2
label leaf06_88_3:
    $ book_id, part06, leaf06 = ('ch10_s01_p002', 3, 'leaf06_88_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Comment peut-il me reconnaître puisqu’il ne m’a encore jamais vu ! »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他从没见过我，怎么就认得我呢！”{/layer}" id say_leaf06_88_3
label leaf06_88_4:
    $ book_id, part06, leaf06 = ('ch10_s01_p002', 4, 'leaf06_88_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il ne savait pas que, pour les rois, le monde est très simplifié. Tous les hommes sont des sujets.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他不知道，在国王眼里，世界简单多了。人人都是臣民。{/layer}" id say_leaf06_88_4
label leaf06_88_5:
    $ book_id, part06, leaf06 = ('ch10_s01_p002', 5, 'leaf06_88_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Approche-toi que je te voie mieux, lui dit le roi qui était tout fier d’être roi pour quelqu’un.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“走近些，让我看清楚你。”国王对他说。总算有个人让他当国王了，他可得意了。{/layer}" id say_leaf06_88_5
label ch10_s01_p003:
label leaf06_89_1:
    $ book_id, part06, leaf06 = ('ch10_s01_p003', 1, 'leaf06_89_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince chercha des yeux où s’asseoir, mais la planète était toute encombrée par le magnifique manteau d’hermine.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子四下找地方坐，可是那件华美的白鼬皮披风占满了整颗星球。{/layer}" id say_ch10_s01_p003
label leaf06_89_2:
    $ book_id, part06, leaf06 = ('ch10_s01_p003', 2, 'leaf06_89_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il resta donc debout, et, comme il était fatigué, il bâilla.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他只好站着。累了，就打了个呵欠。{/layer}" id say_leaf06_89_2
label ch10_s01_p004:
label leaf06_90_1:
    $ book_id, part06, leaf06 = ('ch10_s01_p004', 1, 'leaf06_90_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il est contraire à l’étiquette de bâiller en présence d’un roi, lui dit le monarque. Je te l’interdis.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当着国王的面打呵欠，有违礼仪，”君主对他说，“我禁止你打呵欠。”{/layer}" id say_ch10_s01_p004
label leaf06_90_2:
    $ book_id, part06, leaf06 = ('ch10_s01_p004', 2, 'leaf06_90_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne peux pas m’en empêcher, répondit le petit prince tout confus. J’ai fait un long voyage et je n’ai pas dormi…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我忍不住呀，”小王子窘得很，“我走了好远的路，都没睡觉……”{/layer}" id say_leaf06_90_2
label leaf06_90_3:
    $ book_id, part06, leaf06 = ('ch10_s01_p004', 3, 'leaf06_90_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors, lui dit le roi, je t’ordonne de bâiller. Je n’ai vu personne bâiller depuis des années.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那么，”国王说，“我命令你打呵欠。我好多年没见人打过呵欠了。{/layer}" id say_leaf06_90_3
label leaf06_90_4:
    $ book_id, part06, leaf06 = ('ch10_s01_p004', 4, 'leaf06_90_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les bâillements sont pour moi des curiosités. Allons ! bâille encore. C’est un ordre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}打呵欠对我来说可是稀罕事。来！再打一个。这是命令。”{/layer}" id say_leaf06_90_4
label ch10_s01_p005:
label leaf06_91_1:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 1, 'leaf06_91_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça m’intimide… je ne peux plus… fit le petit prince tout rougissant.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这叫我不好意思……我打不出来了……”小王子满脸通红地说。{/layer}" id say_ch10_s01_p005
label leaf06_91_2:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 2, 'leaf06_91_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Hum ! Hum ! répondit le roi. Alors je… je t’ordonne tantôt de bâiller et tantôt de…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“嗯！嗯！”国王答道，“那么我……我命令你一会儿打呵欠，一会儿……”{/layer}" id say_leaf06_91_2
label leaf06_91_3:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 3, 'leaf06_91_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il bredouillait un peu et paraissait vexé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他有点儿结巴，看来很不痛快。{/layer}" id say_leaf06_91_3
label leaf06_91_4:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 4, 'leaf06_91_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Car le roi tenait essentiellement à ce que son autorité fût respectée. Il ne tolérait pas la désobéissance.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为国王最在意的就是人家尊重他的权威。他容不得违抗。{/layer}" id say_leaf06_91_4
label leaf06_91_5:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 5, 'leaf06_91_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’était un monarque absolu. Mais, comme il était très bon, il donnait des ordres raisonnables.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他是一位专制君主。不过，他心地很好，下的命令也合情合理。{/layer}" id say_leaf06_91_5
label leaf06_91_6:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 6, 'leaf06_91_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Si j’ordonnais, disait-il couramment, si j’ordonnais à un général de se changer en oiseau de mer,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“假如我命令，”他常这么说，“假如我命令一位将军变成一只海鸟，{/layer}" id say_leaf06_91_6
label leaf06_91_7:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 7, 'leaf06_91_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et si le général n’obéissait pas, ce ne serait pas la faute du général. Ce serait ma faute. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}将军要是不服从，那就不是将军的错。那是我的错。”{/layer}" id say_leaf06_91_7
label leaf06_91_8:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 8, 'leaf06_91_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Puis-je m’asseoir ? s’enquit timidement le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我可以坐下吗？”小王子怯生生地问。{/layer}" id say_leaf06_91_8
label leaf06_91_9:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 9, 'leaf06_91_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je t’ordonne de t’asseoir, lui répondit le roi, qui ramena majestueusement un pan de son manteau d’hermine.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我命令你坐下。”国王威严地收起白鼬皮披风的一角，答道。{/layer}" id say_leaf06_91_9
label leaf06_91_10:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 10, 'leaf06_91_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais le petit prince s’étonnait. La planète était minuscule. Sur quoi le roi pouvait-il bien régner ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子却纳闷了。这颗星球小得很。国王究竟能统治些什么呢？{/layer}" id say_leaf06_91_10
label leaf06_91_11:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 11, 'leaf06_91_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Sire, lui dit-il… je vous demande pardon de vous interroger…\n– Je t’ordonne de m’interroger, se hâta de dire le roi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“陛下，”他说，“请恕我冒昧问您……”\n“我命令你问我。”国王赶紧说。{/layer}" id say_leaf06_91_11
label leaf06_91_12:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 12, 'leaf06_91_12')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Sire… sur quoi régnez-vous ?\n– Sur tout, répondit le roi, avec une grande simplicité.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“陛下……您统治些什么呢？”\n“统治一切。”国王极其自然地回答。{/layer}" id say_leaf06_91_12
label leaf06_91_13:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 13, 'leaf06_91_13')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Sur tout ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“一切？”{/layer}" id say_leaf06_91_13
label leaf06_91_14:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 14, 'leaf06_91_14')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le roi d’un geste discret désigna sa planète, les autres planètes et les étoiles.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}国王轻轻比了个手势，指指自己的星球、别的行星，还有满天的星星。{/layer}" id say_leaf06_91_14
label leaf06_91_15:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 15, 'leaf06_91_15')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Sur tout ça ? dit le petit prince.\n– Sur tout ça… répondit le roi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这一切？”小王子问。\n“这一切……”国王回答。{/layer}" id say_leaf06_91_15
label leaf06_91_16:
    $ book_id, part06, leaf06 = ('ch10_s01_p005', 16, 'leaf06_91_16')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Car non seulement c’était un monarque absolu mais c’était un monarque universel.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}原来他不光是位专制君主，还是位统治整个宇宙的君主。{/layer}" id say_leaf06_91_16
label ch10_s02_p001:
label leaf06_92_1:
    $ book_id, part06, leaf06 = ('ch10_s02_p001', 1, 'leaf06_92_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et les étoiles vous obéissent ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“星星也听您的话吗？”{/layer}" id say_ch10_s02_p001
label leaf06_92_2:
    $ book_id, part06, leaf06 = ('ch10_s02_p001', 2, 'leaf06_92_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr, lui dit le roi. Elles obéissent aussitôt. Je ne tolère pas l’indiscipline.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然，”国王说，“它们立刻服从。我容不得不守纪律。”{/layer}" id say_leaf06_92_2
label leaf06_92_3:
    $ book_id, part06, leaf06 = ('ch10_s02_p001', 3, 'leaf06_92_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Un tel pouvoir émerveilla le petit prince. S’il l’avait détenu lui-même, il aurait pu assister, non pas à quarante-quatre,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这样的权力叫小王子惊叹不已。换了他有这本事，一天里他能看的日落，可就不止四十四次，{/layer}" id say_leaf06_92_3
label leaf06_92_4:
    $ book_id, part06, leaf06 = ('ch10_s02_p001', 4, 'leaf06_92_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}mais à soixante-douze, ou même à cent, ou même à deux cents couchers de soleil dans la même journée,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可以看七十二次，甚至一百次，甚至两百次，{/layer}" id say_leaf06_92_4
label leaf06_92_5:
    $ book_id, part06, leaf06 = ('ch10_s02_p001', 5, 'leaf06_92_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}sans avoir jamais à tirer sa chaise !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}连椅子都用不着挪一下！{/layer}" id say_leaf06_92_5
label leaf06_92_6:
    $ book_id, part06, leaf06 = ('ch10_s02_p001', 6, 'leaf06_92_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et comme il se sentait un peu triste à cause du souvenir de sa petite planète abandonnée, il s’enhardit à solliciter une grâce du roi :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}想起自己离弃的那颗小星球，他有点儿难过，便壮起胆子向国王求个恩典：{/layer}" id say_leaf06_92_6
label leaf06_92_7:
    $ book_id, part06, leaf06 = ('ch10_s02_p001', 7, 'leaf06_92_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je voudrais voir un coucher de soleil… Faites-moi plaisir… Ordonnez au soleil de se coucher…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我想看一次日落……请您让我高兴一下吧……命令太阳落下去吧……”{/layer}" id say_leaf06_92_7
label ch10_s02_p002:
label leaf06_93_1:
    $ book_id, part06, leaf06 = ('ch10_s02_p002', 1, 'leaf06_93_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Si j’ordonnais à un général de voler d’une fleur à l’autre à la façon d’un papillon, ou d’écrire une tragédie,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“假如我命令一位将军像蝴蝶那样从一朵花飞到另一朵花上，或者写一出悲剧，{/layer}" id say_ch10_s02_p002
label leaf06_93_2:
    $ book_id, part06, leaf06 = ('ch10_s02_p002', 2, 'leaf06_93_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}ou de se changer en oiseau de mer, et si le général n’exécutait pas l’ordre reçu, qui, de lui ou de moi, serait dans son tort ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}或者变成一只海鸟，而将军不执行命令，他和我，究竟谁不对？”{/layer}" id say_leaf06_93_2
label leaf06_93_3:
    $ book_id, part06, leaf06 = ('ch10_s02_p002', 3, 'leaf06_93_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce serait vous, dit fermement le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“是您。”小王子斩钉截铁地说。{/layer}" id say_leaf06_93_3
label leaf06_93_4:
    $ book_id, part06, leaf06 = ('ch10_s02_p002', 4, 'leaf06_93_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Exact. Il faut exiger de chacun ce que chacun peut donner, reprit le roi. L’autorité repose d’abord sur la raison.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“对。要求一个人做的，应当是他能做到的事，”国王接着说，“权威首先得建立在道理上。{/layer}" id say_leaf06_93_4
label leaf06_93_5:
    $ book_id, part06, leaf06 = ('ch10_s02_p002', 5, 'leaf06_93_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Si tu ordonnes à ton peuple d’aller se jeter à la mer, il fera la révolution.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你要是命令你的百姓去跳海，他们就会起来革命。{/layer}" id say_leaf06_93_5
label leaf06_93_6:
    $ book_id, part06, leaf06 = ('ch10_s02_p002', 6, 'leaf06_93_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai le droit d’exiger l’obéissance parce que mes ordres sont raisonnables.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我有权要求服从，因为我的命令合情合理。”{/layer}" id say_leaf06_93_6
label ch10_s02_p003:
label leaf06_94_1:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 1, 'leaf06_94_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors mon coucher de soleil ? rappela le petit prince qui jamais n’oubliait une question une fois qu’il l’avait posée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那我的日落呢？”小王子提醒他。他一旦提出个问题，就从来不会忘。{/layer}" id say_ch10_s02_p003
label leaf06_94_2:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 2, 'leaf06_94_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ton coucher de soleil, tu l’auras. Je l’exigerai.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你的日落，会给你看的。我会下令。{/layer}" id say_leaf06_94_2
label leaf06_94_3:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 3, 'leaf06_94_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais j’attendrai, dans ma science du gouvernement, que les conditions soient favorables.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不过，凭我的治国之道，我得等到条件有利的时候。”{/layer}" id say_leaf06_94_3
label leaf06_94_4:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 4, 'leaf06_94_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Quand ça sera-t-il ? s’informa le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那是什么时候呢？”小王子问。{/layer}" id say_leaf06_94_4
label leaf06_94_5:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 5, 'leaf06_94_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Hem ! hem ! lui répondit le roi, qui consulta d’abord un gros calendrier, hem ! hem ! ce sera, vers…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“嗯！嗯！”国王先翻了翻一本厚厚的日历，答道，“嗯！嗯！大约在……{/layer}" id say_leaf06_94_5
label leaf06_94_6:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 6, 'leaf06_94_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}vers… ce sera ce soir vers sept heures quarante ! Et tu verras comme je suis bien obéi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}大约……就在今天晚上七点四十分左右！你就会看见，我的话多管用。”{/layer}" id say_leaf06_94_6
label leaf06_94_7:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 7, 'leaf06_94_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince bâilla. Il regrettait son coucher de soleil manqué. Et puis il s’ennuyait déjà un peu :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子打了个呵欠。他可惜自己没看成日落。而且他已经有些厌倦了：{/layer}" id say_leaf06_94_7
label leaf06_94_8:
    $ book_id, part06, leaf06 = ('ch10_s02_p003', 8, 'leaf06_94_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je n’ai plus rien à faire ici, dit-il au roi. Je vais repartir !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我在这儿没事可干了，”他对国王说，“我要接着赶路啦！”{/layer}" id say_leaf06_94_8
label ch10_s02_p004:
label leaf06_95_1:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 1, 'leaf06_95_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ne pars pas, répondit le roi qui était si fier d’avoir un sujet. Ne pars pas, je te fais ministre !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“别走，”国王说。他好不容易有了个臣民，多么得意呀。“别走，我封你做大臣！”{/layer}" id say_ch10_s02_p004
label leaf06_95_2:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 2, 'leaf06_95_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ministre de quoi ?\n– De… de la justice !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“什么大臣？”\n“司……司法大臣！”{/layer}" id say_leaf06_95_2
label leaf06_95_3:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 3, 'leaf06_95_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais il n’y a personne à juger !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可这儿没人可审呀！”{/layer}" id say_leaf06_95_3
label leaf06_95_4:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 4, 'leaf06_95_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– On ne sait pas, lui dit le roi. Je n’ai pas fait encore le tour de mon royaume.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那可说不准，”国王说，“我的王国，我还没走遍呢。{/layer}" id say_leaf06_95_4
label leaf06_95_5:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 5, 'leaf06_95_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je suis très vieux, je n’ai pas de place pour un carrosse, et ça me fatigue de marcher.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我年纪很大了，地方又不够摆一辆马车，走路我嫌累。”{/layer}" id say_leaf06_95_5
label leaf06_95_6:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 6, 'leaf06_95_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oh ! Mais j’ai déjà vu, dit le petit prince qui se pencha pour jeter encore un coup d’œil sur l’autre côté de la planète.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“噢！可我已经看过了。”小王子俯下身，朝星球另一面又望了一眼。{/layer}" id say_leaf06_95_6
label leaf06_95_7:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 7, 'leaf06_95_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il n’y a personne là-bas non plus…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那边也没人呀……”{/layer}" id say_leaf06_95_7
label leaf06_95_8:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 8, 'leaf06_95_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu te jugeras donc toi-même, lui répondit le roi. C’est le plus difficile.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那你就审判你自己吧，”国王回答，“这是最难的。{/layer}" id say_leaf06_95_8
label leaf06_95_9:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 9, 'leaf06_95_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il est bien plus difficile de se juger soi-même que de juger autrui. Si tu réussis à bien te juger, c’est que tu es un véritable sage.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}审判自己比审判别人难多了。你若能公正地审判自己，就是真正的智者。”{/layer}" id say_leaf06_95_9
label leaf06_95_10:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 10, 'leaf06_95_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Moi, dit le petit prince, je puis me juger moi-même n’importe où. Je n’ai pas besoin d’habiter ici.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我呀，”小王子说，“在哪儿都能审判自己。用不着住在这儿。”{/layer}" id say_leaf06_95_10
label leaf06_95_11:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 11, 'leaf06_95_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Hem ! Hem ! dit le roi, je crois bien que sur ma planète il y a quelque part un vieux rat. Je l’entends la nuit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“嗯！嗯！”国王说，“我这星球上准有什么地方住着一只老耗子。夜里我听见它响。{/layer}" id say_leaf06_95_11
label leaf06_95_12:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 12, 'leaf06_95_12')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tu pourras juger ce vieux rat. Tu le condamneras à mort de temps en temps.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你可以审那只老耗子。隔些时候就判它一次死刑。{/layer}" id say_leaf06_95_12
label leaf06_95_13:
    $ book_id, part06, leaf06 = ('ch10_s02_p004', 13, 'leaf06_95_13')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ainsi sa vie dépendra de ta justice. Mais tu le gracieras chaque fois pour l’économiser. Il n’y en a qu’un.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这样一来，它的性命就全看你怎么判了。不过你每次都得赦免它，好留着下回用。只有这么一只。”{/layer}" id say_leaf06_95_13
label ch10_s02_p005:
label leaf06_96_1:
    $ book_id, part06, leaf06 = ('ch10_s02_p005', 1, 'leaf06_96_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Moi, répondit le petit prince, je n’aime pas condamner à mort, et je crois bien que je m’en vais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我呀，”小王子回答，“我不爱判死刑，我想我还是走吧。”{/layer}" id say_ch10_s02_p005
label leaf06_96_2:
    $ book_id, part06, leaf06 = ('ch10_s02_p005', 2, 'leaf06_96_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non, dit le roi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“不行。”国王说。{/layer}" id say_leaf06_96_2
label leaf06_96_3:
    $ book_id, part06, leaf06 = ('ch10_s02_p005', 3, 'leaf06_96_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais le petit prince, ayant achevé ses préparatifs, ne voulut point peiner le vieux monarque :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子已经准备好动身了，可又不想叫老国王难过：{/layer}" id say_leaf06_96_3
label leaf06_96_4:
    $ book_id, part06, leaf06 = ('ch10_s02_p005', 4, 'leaf06_96_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Si Votre Majesté désirait être obéie ponctuellement, elle pourrait me donner un ordre raisonnable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“陛下要是希望有人一丝不差地照您的话办，可以给我下一道合情合理的命令。{/layer}" id say_leaf06_96_4
label leaf06_96_5:
    $ book_id, part06, leaf06 = ('ch10_s02_p005', 5, 'leaf06_96_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elle pourrait m’ordonner, par exemple, de partir avant une minute. Il me semble que les conditions sont favorables…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}譬如，您可以命令我一分钟以内动身。我看条件很有利……”{/layer}" id say_leaf06_96_5
label leaf06_96_6:
    $ book_id, part06, leaf06 = ('ch10_s02_p005', 6, 'leaf06_96_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le roi n’ayant rien répondu, le petit prince hésita d’abord, puis, avec un soupir, prit le départ.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}国王没回答。小王子迟疑了一下，随后叹了口气，动身走了。{/layer}" id say_leaf06_96_6
label ch10_s02_p006:
label leaf06_97_1:
    $ book_id, part06, leaf06 = ('ch10_s02_p006', 1, 'leaf06_97_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je te fais mon ambassadeur, se hâta alors de crier le roi.\nIl avait un grand air d’autorité.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我封你做我的大使！”国王这才赶紧喊道。\n他显得很有威严。{/layer}" id say_ch10_s02_p006
label leaf06_97_2:
    $ book_id, part06, leaf06 = ('ch10_s02_p006', 2, 'leaf06_97_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Les grandes personnes sont bien étranges », se dit le petit prince, en lui-même, durant son voyage.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“大人们真奇怪。”小王子在旅途中暗自想道。{/layer}" id say_leaf06_97_2
label ch11_s01_p001:
label leaf06_98_1:
    $ book_id, part06, leaf06 = ('ch11_s01_p001', 1, 'leaf06_98_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La seconde planète était habitée par un vaniteux :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第二颗星球上住着个爱慕虚荣的人。{/layer}" id say_ch11_s01_p001
label leaf06_98_2:
    $ book_id, part06, leaf06 = ('ch11_s01_p001', 2, 'leaf06_98_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! Ah ! Voilà la visite d’un admirateur ! s’écria de loin le vaniteux dès qu’il aperçut le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！啊！有位崇拜我的人来拜访我了！”虚荣的人一看见小王子，就远远地喊了起来。{/layer}" id say_leaf06_98_2
label leaf06_98_3:
    $ book_id, part06, leaf06 = ('ch11_s01_p001', 3, 'leaf06_98_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Car, pour les vaniteux, les autres hommes sont des admirateurs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为在爱慕虚荣的人眼里，旁人都是崇拜他们的。{/layer}" id say_leaf06_98_3
label leaf06_98_4:
    $ book_id, part06, leaf06 = ('ch11_s01_p001', 4, 'leaf06_98_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, dit le petit prince. Vous avez un drôle de chapeau.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“您好，”小王子说，“您的帽子真有意思。”{/layer}" id say_leaf06_98_4
label ch11_s01_p002:
label leaf06_99_1:
    $ book_id, part06, leaf06 = ('ch11_s01_p002', 1, 'leaf06_99_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est pour saluer, lui répondit le vaniteux. C’est pour saluer quand on m’acclame. Malheureusement il ne passe jamais personne par ici.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这是用来致意的，”虚荣的人答道，“人家为我欢呼，我就用它致意。可惜从来没人打这儿过。”{/layer}" id say_ch11_s01_p002
label leaf06_99_2:
    $ book_id, part06, leaf06 = ('ch11_s01_p002', 2, 'leaf06_99_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah oui ? dit le petit prince qui ne comprit pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊，是吗？”小王子说。他没听懂。{/layer}" id say_leaf06_99_2
label leaf06_99_3:
    $ book_id, part06, leaf06 = ('ch11_s01_p002', 3, 'leaf06_99_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Frappe tes mains l’une contre l’autre, conseilla donc le vaniteux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“把你的两只手对拍一下。”虚荣的人便建议说。{/layer}" id say_leaf06_99_3
label ch11_s01_p003:
label leaf06_100_1:
    $ book_id, part06, leaf06 = ('ch11_s01_p003', 1, 'leaf06_100_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince frappa ses mains l’une contre l’autre. Le vaniteux salua modestement en soulevant son chapeau.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子把两只手对拍了一下。虚荣的人举起帽子，谦虚地向他致意。{/layer}" id say_ch11_s01_p003
label leaf06_100_2:
    $ book_id, part06, leaf06 = ('ch11_s01_p003', 2, 'leaf06_100_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Ça c’est plus amusant que la visite au roi », se dit en lui-même le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这可比拜访国王好玩多了。”小王子心想。{/layer}" id say_leaf06_100_2
label leaf06_100_3:
    $ book_id, part06, leaf06 = ('ch11_s01_p003', 3, 'leaf06_100_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il recommença de frapper ses mains l’une contre l’autre. Le vaniteux recommença de saluer en soulevant son chapeau.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又拍起手来。虚荣的人又举起帽子致意。{/layer}" id say_leaf06_100_3
label ch11_s02_p001:
label leaf06_101_1:
    $ book_id, part06, leaf06 = ('ch11_s02_p001', 1, 'leaf06_101_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Après cinq minutes d’exercice le petit prince se fatigua de la monotonie du jeu :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这么练习了五分钟，小王子就玩腻了这单调的游戏：{/layer}" id say_ch11_s02_p001
label leaf06_101_2:
    $ book_id, part06, leaf06 = ('ch11_s02_p001', 2, 'leaf06_101_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et, pour que le chapeau tombe, demanda-t-il, que faut-il faire ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那要让帽子掉下来，”他问，“该怎么办呢？”{/layer}" id say_leaf06_101_2
label ch11_s02_p002:
label leaf06_102_1:
    $ book_id, part06, leaf06 = ('ch11_s02_p002', 1, 'leaf06_102_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais le vaniteux ne l’entendit pas. Les vaniteux n’entendent jamais que les louanges.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是虚荣的人没听见。爱慕虚荣的人只听得见赞美。{/layer}" id say_ch11_s02_p002
label leaf06_102_2:
    $ book_id, part06, leaf06 = ('ch11_s02_p002', 2, 'leaf06_102_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Est-ce que tu m’admires vraiment beaucoup ? demanda-t-il au petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你真的非常崇拜我吗？”他问小王子。{/layer}" id say_leaf06_102_2
label ch11_s02_p003:
label leaf06_103_1:
    $ book_id, part06, leaf06 = ('ch11_s02_p003', 1, 'leaf06_103_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Qu’est-ce que signifie admirer ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“崇拜是什么意思？”{/layer}" id say_ch11_s02_p003
label leaf06_103_2:
    $ book_id, part06, leaf06 = ('ch11_s02_p003', 2, 'leaf06_103_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Admirer signifie reconnaître que je suis l’homme le plus beau, le mieux habillé, le plus riche et le plus intelligent de la planète.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“崇拜就是承认我是这颗星球上最漂亮、穿得最好、最富有、最聪明的人。”{/layer}" id say_leaf06_103_2
label ch11_s02_p004:
label leaf06_104_1:
    $ book_id, part06, leaf06 = ('ch11_s02_p004', 1, 'leaf06_104_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais tu es seul sur ta planète !\n– Fais-moi ce plaisir. Admire-moi quand même !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可是你这颗星球上就你一个人呀！”\n“让我高兴高兴吧。就算这样，也崇拜我一下吧！”{/layer}" id say_ch11_s02_p004
label leaf06_104_2:
    $ book_id, part06, leaf06 = ('ch11_s02_p004', 2, 'leaf06_104_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je t’admire, dit le petit prince, en haussant un peu les épaules, mais en quoi cela peut-il bien t’intéresser ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我崇拜你，”小王子微微耸了耸肩，“可这对你究竟有什么意思呢？”{/layer}" id say_leaf06_104_2
label ch11_s02_p005:
label leaf06_105_1:
    $ book_id, part06, leaf06 = ('ch11_s02_p005', 1, 'leaf06_105_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et le petit prince s’en fut.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子就走了。{/layer}" id say_ch11_s02_p005
label leaf06_105_2:
    $ book_id, part06, leaf06 = ('ch11_s02_p005', 2, 'leaf06_105_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Les grandes personnes sont décidément bien bizarres », se dit-il simplement en lui-même durant son voyage.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“大人们的确古怪得很。”路上，他心里只这么想了一句。{/layer}" id say_leaf06_105_2
label ch12_s01_p001:
label leaf06_106_1:
    $ book_id, part06, leaf06 = ('ch12_s01_p001', 1, 'leaf06_106_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La planète suivante était habitée par un buveur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}下一颗星球上住着个酒鬼。{/layer}" id say_ch12_s01_p001
label leaf06_106_2:
    $ book_id, part06, leaf06 = ('ch12_s01_p001', 2, 'leaf06_106_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cette visite fut très courte, mais elle plongea le petit prince dans une grande mélancolie :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这次拜访很短，却叫小王子陷入了深深的忧郁。{/layer}" id say_leaf06_106_2
label ch12_s01_p002:
label leaf06_107_1:
    $ book_id, part06, leaf06 = ('ch12_s01_p002', 1, 'leaf06_107_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Que fais-tu là ? dit-il au buveur,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你在这儿干什么？”他问酒鬼。{/layer}" id say_ch12_s01_p002
label leaf06_107_2:
    $ book_id, part06, leaf06 = ('ch12_s01_p002', 2, 'leaf06_107_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}qu’il trouva installé en silence devant une collection de bouteilles vides et une collection de bouteilles pleines.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他看见酒鬼一声不响地坐在一堆空酒瓶和一堆满酒瓶跟前。{/layer}" id say_leaf06_107_2
label ch12_s01_p003:
label leaf06_108_1:
    $ book_id, part06, leaf06 = ('ch12_s01_p003', 1, 'leaf06_108_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je bois, répondit le buveur, d’un air lugubre.\n– Pourquoi bois-tu ? lui demanda le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我在喝酒。”酒鬼阴郁地回答。\n“你为什么喝酒？”小王子问。{/layer}" id say_ch12_s01_p003
label ch12_s01_p004:
label leaf06_109_1:
    $ book_id, part06, leaf06 = ('ch12_s01_p004', 1, 'leaf06_109_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pour oublier, répondit le buveur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“为了忘掉。”酒鬼回答。{/layer}" id say_ch12_s01_p004
label ch12_s02_p001:
label leaf06_110_1:
    $ book_id, part06, leaf06 = ('ch12_s02_p001', 1, 'leaf06_110_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pour oublier quoi ? s’enquit le petit prince qui déjà le plaignait.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“忘掉什么？”小王子问。他已经有些可怜他了。{/layer}" id say_ch12_s02_p001
label ch12_s02_p002:
label leaf06_111_1:
    $ book_id, part06, leaf06 = ('ch12_s02_p002', 1, 'leaf06_111_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pour oublier que j’ai honte, avoua le buveur en baissant la tête.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“忘掉我觉得丢脸。”酒鬼低下头承认。{/layer}" id say_ch12_s02_p002
label ch12_s02_p003:
label leaf06_112_1:
    $ book_id, part06, leaf06 = ('ch12_s02_p003', 1, 'leaf06_112_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Honte de quoi ? s’informa le petit prince qui désirait le secourir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“什么事叫你丢脸？”小王子想帮帮他，便问道。{/layer}" id say_ch12_s02_p003
label leaf06_112_2:
    $ book_id, part06, leaf06 = ('ch12_s02_p003', 2, 'leaf06_112_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Honte de boire ! acheva le buveur qui s’enferma définitivement dans le silence.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“喝酒丢脸！”酒鬼说完这句，就把自己关在沉默里，再也不开口了。{/layer}" id say_leaf06_112_2
label ch12_s02_p004:
label leaf06_113_1:
    $ book_id, part06, leaf06 = ('ch12_s02_p004', 1, 'leaf06_113_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et le petit prince s’en fut, perplexe.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子满心疑惑地走了。{/layer}" id say_ch12_s02_p004
label leaf06_113_2:
    $ book_id, part06, leaf06 = ('ch12_s02_p004', 2, 'leaf06_113_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Les grandes personnes sont décidément très très bizarres », se disait-il en lui-même durant le voyage.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“大人们的确非常非常古怪。”他一路上暗自想着。{/layer}" id say_leaf06_113_2
label ch13_s01_p001:
label leaf06_114_1:
    $ book_id, part06, leaf06 = ('ch13_s01_p001', 1, 'leaf06_114_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La quatrième planète était celle du businessman. Cet homme était si occupé qu’il ne leva même pas la tête à l’arrivée du petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第四颗星球是商人的。这个人忙得连小王子来了也没抬一下头。{/layer}" id say_ch13_s01_p001
label leaf06_114_2:
    $ book_id, part06, leaf06 = ('ch13_s01_p001', 2, 'leaf06_114_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, lui dit celui-ci. Votre cigarette est éteinte.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“您好，”小王子说，“您的烟灭了。”{/layer}" id say_leaf06_114_2
label ch13_s01_p002:
label leaf06_115_1:
    $ book_id, part06, leaf06 = ('ch13_s01_p002', 1, 'leaf06_115_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Trois et deux font cinq. Cinq et sept douze. Douze et trois quinze. Bonjour. Quinze et sept vingt-deux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“三加二，五。五加七，十二。十二加三，十五。你好。十五加七，二十二。{/layer}" id say_ch13_s01_p002
label leaf06_115_2:
    $ book_id, part06, leaf06 = ('ch13_s01_p002', 2, 'leaf06_115_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Vingt-deux et six vingt-huit. Pas le temps de la rallumer. Vingt-six et cinq trente et un.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}二十二加六，二十八。没空再点。二十六加五，三十一。{/layer}" id say_leaf06_115_2
label leaf06_115_3:
    $ book_id, part06, leaf06 = ('ch13_s01_p002', 3, 'leaf06_115_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ouf ! Ça fait donc cinq cent un millions six cent vingt-deux mille sept cent trente et un.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}呼！这样一共是五亿零一百六十二万二千七百三十一。”{/layer}" id say_leaf06_115_3
label ch13_s01_p003:
label leaf06_116_1:
    $ book_id, part06, leaf06 = ('ch13_s01_p003', 1, 'leaf06_116_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Cinq cents millions de quoi ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“五亿个什么？”{/layer}" id say_ch13_s01_p003
label leaf06_116_2:
    $ book_id, part06, leaf06 = ('ch13_s01_p003', 2, 'leaf06_116_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Hein ? Tu es toujours là ? Cinq cent un millions de… je ne sais plus… J’ai tellement de travail !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“嗯？你还在这儿？五亿零一百万个……我记不得了……我有那么多事要做！{/layer}" id say_leaf06_116_2
label leaf06_116_3:
    $ book_id, part06, leaf06 = ('ch13_s01_p003', 3, 'leaf06_116_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je suis sérieux, moi, je ne m’amuse pas à des balivernes ! Deux et cinq sept…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我可是个正经人，没工夫玩那些无聊的把戏！二加五，七……”{/layer}" id say_leaf06_116_3
label leaf06_116_4:
    $ book_id, part06, leaf06 = ('ch13_s01_p003', 4, 'leaf06_116_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Cinq cent un millions de quoi ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“五亿零一百万个什么？”{/layer}" id say_leaf06_116_4
label leaf06_116_5:
    $ book_id, part06, leaf06 = ('ch13_s01_p003', 5, 'leaf06_116_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}répéta le petit prince qui jamais de sa vie, n’avait renoncé à une question, une fois qu’il l’avait posée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子又问了一遍。他这辈子问出口的问题，还从没放弃过。{/layer}" id say_leaf06_116_5
label leaf06_116_6:
    $ book_id, part06, leaf06 = ('ch13_s01_p003', 6, 'leaf06_116_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le businessman leva la tête :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}商人抬起头来：{/layer}" id say_leaf06_116_6
label ch13_s01_p004:
label leaf06_117_1:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 1, 'leaf06_117_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Depuis cinquante-quatre ans que j’habite cette planète-ci, je n’ai été dérangé que trois fois.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我在这颗星球上住了五十四年，只被打扰过三次。{/layer}" id say_ch13_s01_p004
label leaf06_117_2:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 2, 'leaf06_117_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La première fois ç’a été, il y a vingt-deux ans, par un hanneton qui était tombé Dieu sait d’où.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}头一回是二十二年前，一只天知道从哪儿掉下来的金龟子。{/layer}" id say_leaf06_117_2
label leaf06_117_3:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 3, 'leaf06_117_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il répandait un bruit épouvantable, et j’ai fait quatre erreurs dans une addition.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}它闹得惊天动地，害得我一道加法算错了四处。{/layer}" id say_leaf06_117_3
label leaf06_117_4:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 4, 'leaf06_117_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La seconde fois ç’a été, il y a onze ans, par une crise de rhumatisme. Je manque d’exercice.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第二回是十一年前，风湿病发作。我缺少运动。{/layer}" id say_leaf06_117_4
label leaf06_117_5:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 5, 'leaf06_117_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je n’ai pas le temps de flâner. Je suis sérieux, moi. La troisième fois… la voici ! Je disais donc cinq cent un millions…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我没空闲逛。我可是个正经人。第三回……就是眼下！刚才我说到五亿零一百万……”{/layer}" id say_leaf06_117_5
label leaf06_117_6:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 6, 'leaf06_117_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Millions de quoi ?\nLe businessman comprit qu’il n’était point d’espoir de paix :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“几亿个什么？”\n商人明白，想清静是没指望了：{/layer}" id say_leaf06_117_6
label leaf06_117_7:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 7, 'leaf06_117_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Millions de ces petites choses que l’on voit quelquefois dans le ciel.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“几亿个有时候在天上看得见的小东西。”{/layer}" id say_leaf06_117_7
label leaf06_117_8:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 8, 'leaf06_117_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Des mouches ?\n– Mais non, des petites choses qui brillent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“苍蝇吗？”\n“哪儿呀，亮闪闪的小东西。”{/layer}" id say_leaf06_117_8
label leaf06_117_9:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 9, 'leaf06_117_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Des abeilles ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“蜜蜂吗？”{/layer}" id say_leaf06_117_9
label leaf06_117_10:
    $ book_id, part06, leaf06 = ('ch13_s01_p004', 10, 'leaf06_117_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais non. Des petites choses dorées qui font rêvasser les fainéants. Mais je suis sérieux, moi ! Je n’ai pas le temps de rêvasser.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“不是。金灿灿的小东西，叫懒汉们看了想入非非。我可是个正经人！我没工夫做白日梦。”{/layer}" id say_leaf06_117_10
label ch13_s02_p001:
label leaf06_118_1:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 1, 'leaf06_118_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! des étoiles ?\n– C’est bien ça. Des étoiles.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！星星吗？”\n“正是。星星。”{/layer}" id say_ch13_s02_p001
label leaf06_118_2:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 2, 'leaf06_118_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et que fais-tu de cinq cents millions d’étoiles ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你拿五亿颗星星做什么？”{/layer}" id say_leaf06_118_2
label leaf06_118_3:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 3, 'leaf06_118_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Cinq cent un millions six cent vingt-deux mille sept cent trente et un. Je suis sérieux, moi, je suis précis.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“五亿零一百六十二万二千七百三十一。我是个正经人，讲究精确。”{/layer}" id say_leaf06_118_3
label leaf06_118_4:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 4, 'leaf06_118_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et que fais-tu de ces étoiles ?\n– Ce que j’en fais ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那你拿这些星星做什么？”\n“我拿它们做什么？”{/layer}" id say_leaf06_118_4
label leaf06_118_5:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 5, 'leaf06_118_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oui.\n– Rien. Je les possède.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“嗯。”\n“什么也不做。我拥有它们。”{/layer}" id say_leaf06_118_5
label leaf06_118_6:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 6, 'leaf06_118_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu possèdes les étoiles ?\n– Oui.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你拥有星星？”\n“对。”{/layer}" id say_leaf06_118_6
label leaf06_118_7:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 7, 'leaf06_118_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais j’ai déjà vu un roi qui…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可我已经见过一个国王，他……”{/layer}" id say_leaf06_118_7
label leaf06_118_8:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 8, 'leaf06_118_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les rois ne possèdent pas. Ils « règnent » sur. C’est très différent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“国王不拥有。他们‘统治’。两码事。”{/layer}" id say_leaf06_118_8
label leaf06_118_9:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 9, 'leaf06_118_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et à quoi cela te sert-il de posséder les étoiles ?\n– Ça me sert à être riche.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那拥有星星对你有什么用？”\n“让我富有。”{/layer}" id say_leaf06_118_9
label leaf06_118_10:
    $ book_id, part06, leaf06 = ('ch13_s02_p001', 10, 'leaf06_118_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et à quoi cela te sert-il d’être riche ?\n– À acheter d’autres étoiles, si quelqu’un en trouve.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“富有对你又有什么用？”\n“万一有人找到别的星星，我就可以买下来。”{/layer}" id say_leaf06_118_10
label ch13_s02_p002:
label leaf06_119_1:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 1, 'leaf06_119_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Celui-là, se dit en lui-même le petit prince, il raisonne un peu comme mon ivrogne. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这人的道理，”小王子暗想，“有点像我那位酒鬼的道理。”{/layer}" id say_ch13_s02_p002
label leaf06_119_2:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 2, 'leaf06_119_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cependant il posa encore des questions :\n– Comment peut-on posséder les étoiles ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不过他还是接着问：\n“星星怎么能归一个人所有呢？”{/layer}" id say_leaf06_119_2
label leaf06_119_3:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 3, 'leaf06_119_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– À qui sont-elles ? riposta, grincheux, le businessman.\n– Je ne sais pas. À personne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“它们是谁的？”商人没好气地反问。\n“我不知道。谁的也不是。”{/layer}" id say_leaf06_119_3
label leaf06_119_4:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 4, 'leaf06_119_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors elles sont à moi, car j’y ai pensé le premier.\n– Ça suffit ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那就是我的，因为我是头一个想到的。”\n“这样就行了？”{/layer}" id say_leaf06_119_4
label leaf06_119_5:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 5, 'leaf06_119_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr. Quand tu trouves un diamant qui n’est à personne, il est à toi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然。你捡到一颗没主的钻石，就是你的。{/layer}" id say_leaf06_119_5
label leaf06_119_6:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 6, 'leaf06_119_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand tu trouves une île qui n’est à personne, elle est à toi. Quand tu as une idée le premier, tu la fais breveter : elle est à toi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你发现一座没主的岛，就是你的。你头一个想出一个点子，申请专利，就归你了。{/layer}" id say_leaf06_119_6
label leaf06_119_7:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 7, 'leaf06_119_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et moi je possède les étoiles, puisque jamais personne avant moi n’a songé à les posséder.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我拥有星星，因为在我以前，压根儿没人想过要拥有它们。”{/layer}" id say_leaf06_119_7
label leaf06_119_8:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 8, 'leaf06_119_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça c’est vrai, dit le petit prince. Et qu’en fais-tu ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这倒是真的，”小王子说，“那你拿它们做什么呢？”{/layer}" id say_leaf06_119_8
label leaf06_119_9:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 9, 'leaf06_119_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je les gère. Je les compte et je les recompte, dit le businessman. C’est difficile. Mais je suis un homme sérieux !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我管理它们。我数一遍，再数一遍，”商人说，“这很难。不过我是个正经人！”{/layer}" id say_leaf06_119_9
label leaf06_119_10:
    $ book_id, part06, leaf06 = ('ch13_s02_p002', 10, 'leaf06_119_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince n’était pas satisfait encore.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子还是不满意。{/layer}" id say_leaf06_119_10
label ch13_s02_p003:
label leaf06_120_1:
    $ book_id, part06, leaf06 = ('ch13_s02_p003', 1, 'leaf06_120_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Moi, si je possède un foulard, je puis le mettre autour de mon cou et l’emporter.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我要是有一条围巾，就能把它围在脖子上带走。{/layer}" id say_ch13_s02_p003
label leaf06_120_2:
    $ book_id, part06, leaf06 = ('ch13_s02_p003', 2, 'leaf06_120_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Moi, si je possède une fleur, je puis cueillir ma fleur et l’emporter. Mais tu ne peux pas cueillir les étoiles !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我要是有一朵花，就能把花摘下来带走。可你摘不下星星呀！”{/layer}" id say_leaf06_120_2
label leaf06_120_3:
    $ book_id, part06, leaf06 = ('ch13_s02_p003', 3, 'leaf06_120_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non, mais je puis les placer en banque.\n– Qu’est-ce que ça veut dire ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“摘不下，可我能把它们存进银行。”\n“这是什么意思？”{/layer}" id say_leaf06_120_3
label leaf06_120_4:
    $ book_id, part06, leaf06 = ('ch13_s02_p003', 4, 'leaf06_120_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça veut dire que j’écris sur un petit papier le nombre de mes étoiles. Et puis j’enferme à clef ce papier-là dans un tiroir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“意思是，我在一张小纸片上写下我的星星的数目。然后把那张纸片锁进抽屉。”{/layer}" id say_leaf06_120_4
label leaf06_120_5:
    $ book_id, part06, leaf06 = ('ch13_s02_p003', 5, 'leaf06_120_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et c’est tout ?\n– Ça suffit !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“就这样？”\n“这就够了！”{/layer}" id say_leaf06_120_5
label leaf06_120_6:
    $ book_id, part06, leaf06 = ('ch13_s02_p003', 6, 'leaf06_120_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« C’est amusant, pensa le petit prince. C’est assez poétique. Mais ce n’est pas très sérieux. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“挺有趣，”小王子想，“还挺有诗意。可不算多正经。”{/layer}" id say_leaf06_120_6
label leaf06_120_7:
    $ book_id, part06, leaf06 = ('ch13_s02_p003', 7, 'leaf06_120_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince avait sur les choses sérieuses des idées très différentes des idées des grandes personnes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}说到什么是正经事，小王子的想法和大人们的想法很不一样。{/layer}" id say_leaf06_120_7
label ch13_s02_p004:
label leaf06_121_1:
    $ book_id, part06, leaf06 = ('ch13_s02_p004', 1, 'leaf06_121_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Moi, dit-il encore, je possède une fleur que j’arrose tous les jours. Je possède trois volcans que je ramone toutes les semaines.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我呢，”他又说，“我有一朵花，每天给她浇水。我有三座火山，每星期都给它们清灰。{/layer}" id say_ch13_s02_p004
label leaf06_121_2:
    $ book_id, part06, leaf06 = ('ch13_s02_p004', 2, 'leaf06_121_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Car je ramone aussi celui qui est éteint. On ne sait jamais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为连熄了的那座我也清。谁知道呢。{/layer}" id say_leaf06_121_2
label leaf06_121_3:
    $ book_id, part06, leaf06 = ('ch13_s02_p004', 3, 'leaf06_121_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est utile à mes volcans, et c’est utile à ma fleur, que je les possède. Mais tu n’es pas utile aux étoiles…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}它们归我所有，对我的火山有好处，对我的花也有好处。可你对星星一点用也没有……”{/layer}" id say_leaf06_121_3
label ch13_s02_p005:
label leaf06_122_1:
    $ book_id, part06, leaf06 = ('ch13_s02_p005', 1, 'leaf06_122_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le businessman ouvrit la bouche mais ne trouva rien à répondre, et le petit prince s’en fut.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}商人张了张嘴，却找不到话来回答。小王子就走了。{/layer}" id say_ch13_s02_p005
label leaf06_122_2:
    $ book_id, part06, leaf06 = ('ch13_s02_p005', 2, 'leaf06_122_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Les grandes personnes sont décidément tout à fait extraordinaires », se disait-il simplement en lui-même durant le voyage.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“大人们的的确确非同寻常。”一路上他心里只这么想道。{/layer}" id say_leaf06_122_2
label ch14_s01_p001:
label leaf06_123_1:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 1, 'leaf06_123_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La cinquième planète était très curieuse. C’était la plus petite de toutes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第五颗星球很奇特。它是所有星球中最小的一颗。{/layer}" id say_ch14_s01_p001
label leaf06_123_2:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 2, 'leaf06_123_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il y avait là juste assez de place pour loger un réverbère et un allumeur de réverbères.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那儿刚好只容得下一盏路灯和一个点灯人。{/layer}" id say_leaf06_123_2
label leaf06_123_3:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 3, 'leaf06_123_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince ne parvenait pas à s’expliquer à quoi pouvaient servir, quelque part dans le ciel,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子怎么也想不通，在天空的某个角落，{/layer}" id say_leaf06_123_3
label leaf06_123_4:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 4, 'leaf06_123_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}sur une planète sans maison, ni population, un réverbère et un allumeur de réverbères. Cependant il se dit en lui-même :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}一颗没房屋、没居民的星球上，一盏路灯、一个点灯人能有什么用。不过他心想：{/layer}" id say_leaf06_123_4
label leaf06_123_5:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 5, 'leaf06_123_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Peut-être bien que cet homme est absurde. Cependant il est moins absurde que le roi, que le vaniteux,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“也许这人很荒唐。不过他总比国王、虚荣的人、{/layer}" id say_leaf06_123_5
label leaf06_123_6:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 6, 'leaf06_123_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}que le businessman et que le buveur. Au moins son travail a-t-il un sens.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}商人和酒鬼少些荒唐。他的工作至少有点儿意思。{/layer}" id say_leaf06_123_6
label leaf06_123_7:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 7, 'leaf06_123_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand il allume son réverbère, c’est comme s’il faisait naître une étoile de plus, ou une fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他点亮路灯的时候，就好像让天上多生出一颗星，或是一朵花。{/layer}" id say_leaf06_123_7
label leaf06_123_8:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 8, 'leaf06_123_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand il éteint son réverbère, ça endort la fleur ou l’étoile.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他熄灭路灯的时候，就把花儿或星星哄睡了。{/layer}" id say_leaf06_123_8
label leaf06_123_9:
    $ book_id, part06, leaf06 = ('ch14_s01_p001', 9, 'leaf06_123_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est une occupation très jolie. C’est véritablement utile puisque c’est joli. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这是件很美的差事。既然美，就真的有用。”{/layer}" id say_leaf06_123_9
label ch14_s01_p002:
label leaf06_124_1:
    $ book_id, part06, leaf06 = ('ch14_s01_p002', 1, 'leaf06_124_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Lorsqu’il aborda la planète il salua respectueusement l’allumeur :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}登上星球，他恭恭敬敬地向点灯人问好：{/layer}" id say_ch14_s01_p002
label leaf06_124_2:
    $ book_id, part06, leaf06 = ('ch14_s01_p002', 2, 'leaf06_124_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour. Pourquoi viens-tu d’éteindre ton réverbère ?\n– C’est la consigne, répondit l’allumeur. Bonjour.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“早安。你刚才为什么把路灯熄了？”\n“这是规矩，”点灯人回答，“早安。”{/layer}" id say_leaf06_124_2
label leaf06_124_3:
    $ book_id, part06, leaf06 = ('ch14_s01_p002', 3, 'leaf06_124_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Qu’est-ce que la consigne ?\n– C’est d’éteindre mon réverbère. Bonsoir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“什么规矩？”\n“熄掉我的路灯。晚上好。”{/layer}" id say_leaf06_124_3
label leaf06_124_4:
    $ book_id, part06, leaf06 = ('ch14_s01_p002', 4, 'leaf06_124_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il le ralluma.\n– Mais pourquoi viens-tu de le rallumer ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又把灯点亮了。\n“可你刚才为什么又点亮它？”{/layer}" id say_leaf06_124_4
label leaf06_124_5:
    $ book_id, part06, leaf06 = ('ch14_s01_p002', 5, 'leaf06_124_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est la consigne, répondit l’allumeur.\n– Je ne comprends pas, dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这是规矩。”点灯人回答。\n“我不懂。”小王子说。{/layer}" id say_leaf06_124_5
label ch14_s01_p003:
label leaf06_125_1:
    $ book_id, part06, leaf06 = ('ch14_s01_p003', 1, 'leaf06_125_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il n’y a rien à comprendre, dit l’allumeur. La consigne c’est la consigne. Bonjour.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没什么可懂的，”点灯人说，“规矩就是规矩。早安。”{/layer}" id say_ch14_s01_p003
label leaf06_125_2:
    $ book_id, part06, leaf06 = ('ch14_s01_p003', 2, 'leaf06_125_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il éteignit son réverbère.\nPuis il s’épongea le front avec un mouchoir à carreaux rouges.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他熄了路灯。\n随后掏出一块红格子手帕，擦了擦额头。{/layer}" id say_leaf06_125_2
label ch14_s01_p004:
label leaf06_126_1:
    $ book_id, part06, leaf06 = ('ch14_s01_p004', 1, 'leaf06_126_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je fais là un métier terrible. C’était raisonnable autrefois. J’éteignais le matin et j’allumais le soir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我这活儿真要命。从前还合情合理。早上我熄灯，晚上点灯。{/layer}" id say_ch14_s01_p004
label leaf06_126_2:
    $ book_id, part06, leaf06 = ('ch14_s01_p004', 2, 'leaf06_126_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’avais le reste du jour pour me reposer, et le reste de la nuit pour dormir…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}白天剩下的时间可以休息，夜里剩下的时间可以睡觉……”{/layer}" id say_leaf06_126_2
label leaf06_126_3:
    $ book_id, part06, leaf06 = ('ch14_s01_p004', 3, 'leaf06_126_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et, depuis cette époque, la consigne a changé ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“从那以后，规矩改了？”{/layer}" id say_leaf06_126_3
label ch14_s01_p005:
label leaf06_127_1:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 1, 'leaf06_127_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– La consigne n’a pas changé, dit l’allumeur. C’est bien là le drame !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“规矩没改，”点灯人说，“糟就糟在这儿！{/layer}" id say_ch14_s01_p005
label leaf06_127_2:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 2, 'leaf06_127_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La planète d’année en année a tourné de plus en plus vite, et la consigne n’a pas changé !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}星球一年比一年转得快，规矩却没改！”{/layer}" id say_leaf06_127_2
label leaf06_127_3:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 3, 'leaf06_127_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors ? dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那怎么办呢？”小王子问。{/layer}" id say_leaf06_127_3
label leaf06_127_4:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 4, 'leaf06_127_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors maintenant qu’elle fait un tour par minute, je n’ai plus une seconde de repos. J’allume et j’éteins une fois par minute !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“如今它一分钟转一圈，我连一秒钟也歇不了。每分钟我都得点一次灯，熄一次灯！”{/layer}" id say_leaf06_127_4
label leaf06_127_5:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 5, 'leaf06_127_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça c’est drôle ! Les jours chez toi durent une minute !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“真好玩！你这儿一天才一分钟！”{/layer}" id say_leaf06_127_5
label leaf06_127_6:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 6, 'leaf06_127_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce n’est pas drôle du tout, dit l’allumeur. Ça fait déjà un mois que nous parlons ensemble.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“一点儿也不好玩，”点灯人说，“咱们说话都说了一个月了。”{/layer}" id say_leaf06_127_6
label leaf06_127_7:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 7, 'leaf06_127_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Un mois ?\n– Oui. Trente minutes. Trente jours ! Bonsoir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“一个月？”\n“对。三十分钟。三十天！晚上好。”{/layer}" id say_leaf06_127_7
label leaf06_127_8:
    $ book_id, part06, leaf06 = ('ch14_s01_p005', 8, 'leaf06_127_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il ralluma son réverbère.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又点亮了路灯。{/layer}" id say_leaf06_127_8
label ch14_s02_p001:
label leaf06_128_1:
    $ book_id, part06, leaf06 = ('ch14_s02_p001', 1, 'leaf06_128_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince le regarda et il aima cet allumeur qui était tellement fidèle à la consigne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子望着他，喜欢上了这个如此忠于职守的点灯人。{/layer}" id say_ch14_s02_p001
label leaf06_128_2:
    $ book_id, part06, leaf06 = ('ch14_s02_p001', 2, 'leaf06_128_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il se souvint des couchers de soleil que lui-même allait autrefois chercher, en tirant sa chaise. Il voulut aider son ami :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他想起自己从前挪着椅子去追的那些日落。他想帮帮这位朋友：{/layer}" id say_leaf06_128_2
label leaf06_128_3:
    $ book_id, part06, leaf06 = ('ch14_s02_p001', 3, 'leaf06_128_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu sais… je connais un moyen de te reposer quand tu voudras…\n– Je veux toujours, dit l’allumeur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你知道吗……我有个办法，你想什么时候休息就能什么时候休息……”\n“我什么时候都想休息。”点灯人说。{/layer}" id say_leaf06_128_3
label leaf06_128_4:
    $ book_id, part06, leaf06 = ('ch14_s02_p001', 4, 'leaf06_128_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Car on peut être, à la fois, fidèle et paresseux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}一个人可以既尽忠职守，又爱偷懒。{/layer}" id say_leaf06_128_4
label ch14_s02_p002:
label leaf06_129_1:
    $ book_id, part06, leaf06 = ('ch14_s02_p002', 1, 'leaf06_129_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince poursuivit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子接着说：{/layer}" id say_ch14_s02_p002
label leaf06_129_2:
    $ book_id, part06, leaf06 = ('ch14_s02_p002', 2, 'leaf06_129_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ta planète est tellement petite que tu en fais le tour en trois enjambées.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你的星球这么小，你迈三大步就能绕它一圈。{/layer}" id say_leaf06_129_2
label leaf06_129_3:
    $ book_id, part06, leaf06 = ('ch14_s02_p002', 3, 'leaf06_129_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tu n’as qu’à marcher assez lentement pour rester toujours au soleil.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你只要走得够慢，就能一直待在阳光底下。{/layer}" id say_leaf06_129_3
label leaf06_129_4:
    $ book_id, part06, leaf06 = ('ch14_s02_p002', 4, 'leaf06_129_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand tu voudras te reposer tu marcheras… et le jour durera aussi longtemps que tu voudras.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}想休息了就走一走……这样，你想让白天有多长，它就有多长。”{/layer}" id say_leaf06_129_4
label ch14_s02_p003:
label leaf06_130_1:
    $ book_id, part06, leaf06 = ('ch14_s02_p003', 1, 'leaf06_130_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça ne m’avance pas à grand’chose, dit l’allumeur. Ce que j’aime dans la vie, c’est dormir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这可帮不了我多大忙，”点灯人说，“我这辈子最爱做的事，就是睡觉。”{/layer}" id say_ch14_s02_p003
label leaf06_130_2:
    $ book_id, part06, leaf06 = ('ch14_s02_p003', 2, 'leaf06_130_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce n’est pas de chance, dit le petit prince.\n– Ce n’est pas de chance, dit l’allumeur. Bonjour.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“真不巧。”小王子说。\n“真不巧，”点灯人说，“早安。”{/layer}" id say_leaf06_130_2
label leaf06_130_3:
    $ book_id, part06, leaf06 = ('ch14_s02_p003', 3, 'leaf06_130_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il éteignit son réverbère.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他熄了路灯。{/layer}" id say_leaf06_130_3
label ch14_s02_p004:
label leaf06_131_1:
    $ book_id, part06, leaf06 = ('ch14_s02_p004', 1, 'leaf06_131_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Celui-là, se dit le petit prince, tandis qu’il poursuivait plus loin son voyage, celui-là serait méprisé par tous les autres,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这个人，”小王子继续赶路时想，“其余那些人都会瞧不起他，{/layer}" id say_ch14_s02_p004
label leaf06_131_2:
    $ book_id, part06, leaf06 = ('ch14_s02_p004', 2, 'leaf06_131_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}par le roi, par le vaniteux, par le buveur, par le businessman. Cependant c’est le seul qui ne me paraisse pas ridicule.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}国王、虚荣的人、酒鬼、商人，都会。可我觉得，只有他一个人不可笑。{/layer}" id say_leaf06_131_2
label leaf06_131_3:
    $ book_id, part06, leaf06 = ('ch14_s02_p004', 3, 'leaf06_131_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est, peut-être, parce qu’il s’occupe d’autre chose que de soi-même. »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}也许是因为他操心的还有自己以外的事。”{/layer}" id say_leaf06_131_3
label ch14_s02_p005:
label leaf06_132_1:
    $ book_id, part06, leaf06 = ('ch14_s02_p005', 1, 'leaf06_132_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il eut un soupir de regret et se dit encore :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他惋惜地叹了口气，又想：{/layer}" id say_ch14_s02_p005
label leaf06_132_2:
    $ book_id, part06, leaf06 = ('ch14_s02_p005', 2, 'leaf06_132_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Celui-là est le seul dont j’eusse pu faire mon ami. Mais sa planète est vraiment trop petite. Il n’y a pas de place pour deux… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“只有这个人，我原可以跟他交朋友。可他的星球实在太小。没有两个人的地方……”{/layer}" id say_leaf06_132_2
label leaf06_132_3:
    $ book_id, part06, leaf06 = ('ch14_s02_p005', 3, 'leaf06_132_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ce que le petit prince n’osait pas s’avouer, c’est qu’il regrettait cette planète bénie à cause,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有件事小王子不敢向自己承认，他舍不得那颗得天独厚的星球，{/layer}" id say_leaf06_132_3
label leaf06_132_4:
    $ book_id, part06, leaf06 = ('ch14_s02_p005', 4, 'leaf06_132_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}surtout, des mille quatre cent quarante couchers de soleil par vingt-quatre heures !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}尤其是舍不得那里每二十四小时就能看上一千四百四十次日落！{/layer}" id say_leaf06_132_4
label ch15_s01_p001:
label leaf06_133_1:
    $ book_id, part06, leaf06 = ('ch15_s01_p001', 1, 'leaf06_133_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La sixième planète était une planète dix fois plus vaste. Elle était habitée par un vieux Monsieur qui écrivait d’énormes livres.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第六颗星球要大十倍。上面住着一位老先生，写着一本本大得惊人的书。{/layer}" id say_ch15_s01_p001
label ch15_s01_p002:
label leaf06_134_1:
    $ book_id, part06, leaf06 = ('ch15_s01_p002', 1, 'leaf06_134_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tiens ! voilà un explorateur ! s’écria-t-il, quand il aperçut le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“瞧！来了位探险家！”一看见小王子，他就嚷起来。{/layer}" id say_ch15_s01_p002
label leaf06_134_2:
    $ book_id, part06, leaf06 = ('ch15_s01_p002', 2, 'leaf06_134_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince s’assit sur la table et souffla un peu. Il avait déjà tant voyagé !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子坐在桌子上喘了口气。他已经走了那么远的路！{/layer}" id say_leaf06_134_2
label leaf06_134_3:
    $ book_id, part06, leaf06 = ('ch15_s01_p002', 3, 'leaf06_134_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– D’où viens-tu ? lui dit le vieux Monsieur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你从哪儿来？”老先生问他。{/layer}" id say_leaf06_134_3
label leaf06_134_4:
    $ book_id, part06, leaf06 = ('ch15_s01_p002', 4, 'leaf06_134_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Quel est ce gros livre ? dit le petit prince. Que faites-vous ici ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这本厚厚的是什么书？”小王子问，“您在这儿做什么？”{/layer}" id say_leaf06_134_4
label leaf06_134_5:
    $ book_id, part06, leaf06 = ('ch15_s01_p002', 5, 'leaf06_134_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je suis géographe, dit le vieux Monsieur.\n– Qu’est-ce qu’un géographe ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我是地理学家。”老先生说。\n“什么是地理学家？”{/layer}" id say_leaf06_134_5
label leaf06_134_6:
    $ book_id, part06, leaf06 = ('ch15_s01_p002', 6, 'leaf06_134_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est un savant qui connaît où se trouvent les mers, les fleuves, les villes, les montagnes et les déserts.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“就是知道海洋、河流、城市、山脉和沙漠都在哪儿的学者。”{/layer}" id say_leaf06_134_6
label leaf06_134_7:
    $ book_id, part06, leaf06 = ('ch15_s01_p002', 7, 'leaf06_134_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça c’est bien intéressant, dit le petit prince. Ça c’est enfin un véritable métier !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这倒挺有趣，”小王子说，“总算遇上一个真正的行当了！”{/layer}" id say_leaf06_134_7
label ch15_s01_p003:
label leaf06_135_1:
    $ book_id, part06, leaf06 = ('ch15_s01_p003', 1, 'leaf06_135_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il jeta un coup d’œil autour de lui sur la planète du géographe. Il n’avait jamais vu encore une planète aussi majestueuse.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他举目望了望地理学家的星球。他还从没见过这么壮丽的星球。{/layer}" id say_ch15_s01_p003
label leaf06_135_2:
    $ book_id, part06, leaf06 = ('ch15_s01_p003', 2, 'leaf06_135_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Elle est bien belle, votre planète. Est-ce qu’il y a des océans ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“您的星球真美。有大洋吗？”{/layer}" id say_leaf06_135_2
label leaf06_135_3:
    $ book_id, part06, leaf06 = ('ch15_s01_p003', 3, 'leaf06_135_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne puis pas le savoir, dit le géographe.\n– Ah ! (Le petit prince était déçu.) Et des montagnes ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这我无从知道。”地理学家说。\n“啊！”（小王子很失望。）“那有山吗？”{/layer}" id say_leaf06_135_3
label leaf06_135_4:
    $ book_id, part06, leaf06 = ('ch15_s01_p003', 4, 'leaf06_135_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne puis pas le savoir, dit le géographe.\n– Et des villes et des fleuves et des déserts ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这我无从知道。”地理学家说。\n“那城市、河流、沙漠呢？”{/layer}" id say_leaf06_135_4
label leaf06_135_5:
    $ book_id, part06, leaf06 = ('ch15_s01_p003', 5, 'leaf06_135_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne puis pas le savoir non plus, dit le géographe.\n– Mais vous êtes géographe !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这我也无从知道。”地理学家说。\n“可您是地理学家呀！”{/layer}" id say_leaf06_135_5
label ch15_s01_p004:
label leaf06_136_1:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 1, 'leaf06_136_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est exact, dit le géographe, mais je ne suis pas explorateur. Je manque absolument d’explorateurs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没错，”地理学家说，“可我不是探险家。我这儿一个探险家也没有。{/layer}" id say_ch15_s01_p004
label leaf06_136_2:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 2, 'leaf06_136_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ce n’est pas le géographe qui va faire le compte des villes, des fleuves, des montagnes, des mers, des océans et des déserts.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}清点城市、河流、山脉、海、大洋和沙漠的事，不归地理学家去做。{/layer}" id say_leaf06_136_2
label leaf06_136_3:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 3, 'leaf06_136_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le géographe est trop important pour flâner. Il ne quitte pas son bureau. Mais il y reçoit les explorateurs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}地理学家身份太重要，不能到处闲逛。他不离开办公桌。不过他在那里接待探险家，{/layer}" id say_leaf06_136_3
label leaf06_136_4:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 4, 'leaf06_136_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il les interroge, et il prend en note leurs souvenirs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}向他们提问，把他们记得的事记下来。{/layer}" id say_leaf06_136_4
label leaf06_136_5:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 5, 'leaf06_136_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et si les souvenirs de l’un d’entre eux lui paraissent intéressants,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}要是哪位探险家的回忆使他觉得有意思，{/layer}" id say_leaf06_136_5
label leaf06_136_6:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 6, 'leaf06_136_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}le géographe fait faire une enquête sur la moralité de l’explorateur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}地理学家就派人去调查这位探险家的品行。”{/layer}" id say_leaf06_136_6
label leaf06_136_7:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 7, 'leaf06_136_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pourquoi ça ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“为什么？”{/layer}" id say_leaf06_136_7
label leaf06_136_8:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 8, 'leaf06_136_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Parce qu’un explorateur qui mentirait entraînerait des catastrophes dans les livres de géographie.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“因为探险家要是说谎，就会给地理书带来灾难。{/layer}" id say_leaf06_136_8
label leaf06_136_9:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 9, 'leaf06_136_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et aussi un explorateur qui boirait trop.\n– Pourquoi ça ? fit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}探险家喝酒太多也一样。”\n“为什么呀？”小王子问。{/layer}" id say_leaf06_136_9
label leaf06_136_10:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 10, 'leaf06_136_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Parce que les ivrognes voient double. Alors le géographe noterait deux montagnes, là où il n’y en a qu’une seule.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“因为醉汉看东西有重影。明明只有一座山，地理学家就会记下两座。”{/layer}" id say_leaf06_136_10
label leaf06_136_11:
    $ book_id, part06, leaf06 = ('ch15_s01_p004', 11, 'leaf06_136_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je connais quelqu’un, dit le petit prince, qui serait mauvais explorateur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我认识一个人，”小王子说，“他可当不好探险家。”{/layer}" id say_leaf06_136_11
label ch15_s01_p005:
label leaf06_137_1:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 1, 'leaf06_137_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est possible. Donc, quand la moralité de l’explorateur paraît bonne, on fait une enquête sur sa découverte.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“有可能。那么，探险家品行看来不错，就调查他的发现。”{/layer}" id say_ch15_s01_p005
label leaf06_137_2:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 2, 'leaf06_137_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– On va voir ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“去看一看吗？”{/layer}" id say_leaf06_137_2
label leaf06_137_3:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 3, 'leaf06_137_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non. C’est trop compliqué. Mais on exige de l’explorateur qu’il fournisse des preuves.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“不，那太麻烦。我们要求探险家拿出证据。{/layer}" id say_leaf06_137_3
label leaf06_137_4:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 4, 'leaf06_137_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}S’il s’agit par exemple de la découverte d’une grosse montagne, on exige qu’il en rapporte de grosses pierres.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}譬如发现了一座大山，就得从山上带些大石头回来。”{/layer}" id say_leaf06_137_4
label leaf06_137_5:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 5, 'leaf06_137_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le géographe soudain s’émut.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}地理学家忽然激动起来。{/layer}" id say_leaf06_137_5
label leaf06_137_6:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 6, 'leaf06_137_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais toi, tu viens de loin ! Tu es explorateur ! Tu vas me décrire ta planète !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可你，你从远方来！你就是探险家！快给我讲讲你的星球！”{/layer}" id say_leaf06_137_6
label leaf06_137_7:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 7, 'leaf06_137_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et le géographe, ayant ouvert son registre, tailla son crayon. On note d’abord au crayon les récits des explorateurs.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}地理学家翻开登记簿，削尖了铅笔。探险家的叙述，起初都用铅笔记。{/layer}" id say_leaf06_137_7
label leaf06_137_8:
    $ book_id, part06, leaf06 = ('ch15_s01_p005', 8, 'leaf06_137_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}On attend, pour noter à l’encre, que l’explorateur ait fourni des preuves.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}等探险家拿出证据，才用墨水记下来。{/layer}" id say_leaf06_137_8
label ch15_s02_p001:
label leaf06_138_1:
    $ book_id, part06, leaf06 = ('ch15_s02_p001', 1, 'leaf06_138_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors ? interrogea le géographe.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那么？”地理学家问。{/layer}" id say_ch15_s02_p001
label leaf06_138_2:
    $ book_id, part06, leaf06 = ('ch15_s02_p001', 2, 'leaf06_138_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oh ! chez moi, dit le petit prince, ce n’est pas très intéressant, c’est tout petit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“噢！我家呀，”小王子说，“没多大意思，小得很。{/layer}" id say_leaf06_138_2
label leaf06_138_3:
    $ book_id, part06, leaf06 = ('ch15_s02_p001', 3, 'leaf06_138_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai trois volcans. Deux volcans en activité, et un volcan éteint. Mais on ne sait jamais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我有三座火山。两座活的，一座死的。不过谁知道呢。”{/layer}" id say_leaf06_138_3
label leaf06_138_4:
    $ book_id, part06, leaf06 = ('ch15_s02_p001', 4, 'leaf06_138_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– On ne sait jamais, dit le géographe.\n– J’ai aussi une fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“谁知道呢。”地理学家说。\n“我还有一朵花。”{/layer}" id say_leaf06_138_4
label ch15_s02_p002:
label leaf06_139_1:
    $ book_id, part06, leaf06 = ('ch15_s02_p002', 1, 'leaf06_139_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Nous ne notons pas les fleurs, dit le géographe.\n– Pourquoi ça ! c’est le plus joli !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我们不记花。”地理学家说。\n“为什么呀！花最美了！”{/layer}" id say_ch15_s02_p002
label leaf06_139_2:
    $ book_id, part06, leaf06 = ('ch15_s02_p002', 2, 'leaf06_139_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Parce que les fleurs sont éphémères.\n– Qu’est-ce que signifie : « éphémère » ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“因为花是短暂的。”\n“‘短暂的’是什么意思？”{/layer}" id say_leaf06_139_2
label leaf06_139_3:
    $ book_id, part06, leaf06 = ('ch15_s02_p002', 3, 'leaf06_139_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les géographies, dit le géographe, sont les livres les plus précieux de tous les livres. Elles ne se démodent jamais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“地理书，”地理学家说，“是所有书里最宝贵的书。它们永远不会过时。{/layer}" id say_leaf06_139_3
label leaf06_139_4:
    $ book_id, part06, leaf06 = ('ch15_s02_p002', 4, 'leaf06_139_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il est très rare qu’une montagne change de place. Il est très rare qu’un océan se vide de son eau. Nous écrivons des choses éternelles.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}一座山极少挪地方。一片大洋的水也极少流干。我们写的都是永恒的事物。”{/layer}" id say_leaf06_139_4
label leaf06_139_5:
    $ book_id, part06, leaf06 = ('ch15_s02_p002', 5, 'leaf06_139_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais les volcans éteints peuvent se réveiller, interrompit le petit prince. Qu’est-ce que signifie « éphémère » ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可死火山会苏醒呀，”小王子打断他，“‘短暂的’是什么意思？”{/layer}" id say_leaf06_139_5
label leaf06_139_6:
    $ book_id, part06, leaf06 = ('ch15_s02_p002', 6, 'leaf06_139_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Que les volcans soient éteints ou soient éveillés, ça revient au même pour nous autres, dit le géographe.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“火山睡了还是醒了，对我们都一样，”地理学家说，{/layer}" id say_leaf06_139_6
label leaf06_139_7:
    $ book_id, part06, leaf06 = ('ch15_s02_p002', 7, 'leaf06_139_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ce qui compte pour nous, c’est la montagne. Elle ne change pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我们看重的是山。山不会变。”{/layer}" id say_leaf06_139_7
label ch15_s02_p003:
label leaf06_140_1:
    $ book_id, part06, leaf06 = ('ch15_s02_p003', 1, 'leaf06_140_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais qu’est-ce que signifie « éphémère » ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可是，‘短暂的’到底是什么意思？”{/layer}" id say_ch15_s02_p003
label leaf06_140_2:
    $ book_id, part06, leaf06 = ('ch15_s02_p003', 2, 'leaf06_140_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}répéta le petit prince qui, de sa vie, n’avait renoncé à une question, une fois qu’il l’avait posée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子又问了一遍。他一辈子还没放弃过一个已经问出口的问题。{/layer}" id say_leaf06_140_2
label leaf06_140_3:
    $ book_id, part06, leaf06 = ('ch15_s02_p003', 3, 'leaf06_140_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ça signifie « qui est menacé de disparition prochaine ».\n– Ma fleur est menacée de disparition prochaine ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“意思就是‘有可能很快消失的’。”\n“我的花有可能很快就消失吗？”{/layer}" id say_leaf06_140_3
label ch15_s02_p004:
label leaf06_141_1:
    $ book_id, part06, leaf06 = ('ch15_s02_p004', 1, 'leaf06_141_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然。”{/layer}" id say_ch15_s02_p004
label leaf06_141_2:
    $ book_id, part06, leaf06 = ('ch15_s02_p004', 2, 'leaf06_141_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ma fleur est éphémère, se dit le petit prince, et elle n’a que quatre épines pour se défendre contre le monde !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我的花是短暂的，小王子想，她只有四根刺来抵御整个世界！{/layer}" id say_leaf06_141_2
label leaf06_141_3:
    $ book_id, part06, leaf06 = ('ch15_s02_p004', 3, 'leaf06_141_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je l’ai laissée toute seule chez moi !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}而我竟把她独自留在家里！{/layer}" id say_leaf06_141_3
label leaf06_141_4:
    $ book_id, part06, leaf06 = ('ch15_s02_p004', 4, 'leaf06_141_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ce fut là son premier mouvement de regret. Mais il reprit courage :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这是他头一回感到后悔。不过他又鼓起勇气：{/layer}" id say_leaf06_141_4
label ch15_s02_p005:
label leaf06_142_1:
    $ book_id, part06, leaf06 = ('ch15_s02_p005', 1, 'leaf06_142_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Que me conseillez-vous d’aller visiter ? demanda-t-il.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“您劝我到哪儿去看看呢？”他问。{/layer}" id say_ch15_s02_p005
label leaf06_142_2:
    $ book_id, part06, leaf06 = ('ch15_s02_p005', 2, 'leaf06_142_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– La planète Terre, lui répondit le géographe. Elle a une bonne réputation…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“地球，”地理学家回答，“它的名声很好……”{/layer}" id say_leaf06_142_2
label leaf06_142_3:
    $ book_id, part06, leaf06 = ('ch15_s02_p005', 3, 'leaf06_142_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et le petit prince s’en fut, songeant à sa fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子就这样走了，心里惦念着他的花。{/layer}" id say_leaf06_142_3
label ch16_s01_p001:
label leaf06_143_1:
    $ book_id, part06, leaf06 = ('ch16_s01_p001', 1, 'leaf06_143_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La septième planète fut donc la Terre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第七颗星球便是地球。{/layer}" id say_ch16_s01_p001
label leaf06_143_2:
    $ book_id, part06, leaf06 = ('ch16_s01_p001', 2, 'leaf06_143_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La Terre n’est pas une planète quelconque ! On y compte cent onze rois (en n’oubliant pas, bien sûr, les rois nègres),{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}地球可不是颗寻常的星球！这里有一百一十一位国王（当然，黑人国王也没忘了算在内），{/layer}" id say_leaf06_143_2
label leaf06_143_3:
    $ book_id, part06, leaf06 = ('ch16_s01_p001', 3, 'leaf06_143_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}sept mille géographes, neuf cent mille businessmen, sept millions et demi d’ivrognes,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}七千名地理学家，九十万名商人，七百五十万个酒鬼，{/layer}" id say_leaf06_143_3
label leaf06_143_4:
    $ book_id, part06, leaf06 = ('ch16_s01_p001', 4, 'leaf06_143_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}trois cent onze millions de vaniteux, c’est-à-dire environ deux milliards de grandes personnes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}三亿一千一百万个爱慕虚荣的人，也就是说，大约二十亿个大人。{/layer}" id say_leaf06_143_4
label ch16_s01_p002:
label leaf06_144_1:
    $ book_id, part06, leaf06 = ('ch16_s01_p002', 1, 'leaf06_144_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Pour vous donner une idée des dimensions de la Terre je vous dirai qu’avant l’invention de l’électricité on y devait entretenir,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}为了让你们知道地球有多大，我得告诉你们，在发明电以前，{/layer}" id say_ch16_s01_p002
label leaf06_144_2:
    $ book_id, part06, leaf06 = ('ch16_s01_p002', 2, 'leaf06_144_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}sur l’ensemble des six continents, une véritable armée de quatre cent soixante-deux mille cinq cent onze allumeurs de réverbères.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}六大洲一共得养活一支名副其实的大军，足有四十六万二千五百一十一名点灯人。{/layer}" id say_leaf06_144_2
label leaf06_144_3:
    $ book_id, part06, leaf06 = ('ch16_s01_p002', 3, 'leaf06_144_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Vu d’un peu loin ça faisait un effet splendide. Les mouvements de cette armée étaient réglés comme ceux d’un ballet d’opéra.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}隔得稍远些看去，那景象灿烂极了。这支大军的动作，像歌剧院里的芭蕾舞一样井然有序。{/layer}" id say_leaf06_144_3
label ch16_s01_p003:
label leaf06_145_1:
    $ book_id, part06, leaf06 = ('ch16_s01_p003', 1, 'leaf06_145_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}D’abord venait le tour des allumeurs de réverbères de Nouvelle-Zélande et d’Australie.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}先轮到新西兰和澳大利亚的点灯人。{/layer}" id say_ch16_s01_p003
label leaf06_145_2:
    $ book_id, part06, leaf06 = ('ch16_s01_p003', 2, 'leaf06_145_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puis ceux-ci, ayant allumé leurs lampions, s’en allaient dormir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们点亮了小灯笼，就去睡觉。{/layer}" id say_leaf06_145_2
label ch16_s02_p001:
label leaf06_146_1:
    $ book_id, part06, leaf06 = ('ch16_s02_p001', 1, 'leaf06_146_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors entraient à leur tour dans la danse les allumeurs de réverbères de Chine et de Sibérie.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是中国和西伯利亚的点灯人又加入了舞蹈。{/layer}" id say_ch16_s02_p001
label ch16_s02_p002:
label leaf06_147_1:
    $ book_id, part06, leaf06 = ('ch16_s02_p002', 1, 'leaf06_147_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puis eux aussi s’escamotaient dans les coulisses. Alors venait le tour des allumeurs de réverbères de Russie et des Indes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}接着他们也一闪身退到幕后。该轮到俄罗斯和印度的点灯人了。{/layer}" id say_ch16_s02_p002
label leaf06_147_2:
    $ book_id, part06, leaf06 = ('ch16_s02_p002', 2, 'leaf06_147_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puis de ceux d’Afrique et d’Europe. Puis de ceux d’Amérique du Sud. Puis de ceux d’Amérique du Nord.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}再往后是非洲和欧洲的，南美洲的，北美洲的。{/layer}" id say_leaf06_147_2
label leaf06_147_3:
    $ book_id, part06, leaf06 = ('ch16_s02_p002', 3, 'leaf06_147_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et jamais ils ne se trompaient dans leur ordre d’entrée en scène. C’était grandiose.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们的出场次序从来没弄错过。真是壮观。{/layer}" id say_leaf06_147_3
label ch16_s02_p003:
label leaf06_148_1:
    $ book_id, part06, leaf06 = ('ch16_s02_p003', 1, 'leaf06_148_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Seuls, l’allumeur de l’unique réverbère du pôle Nord, et son confrère de l’unique réverbère du pôle Sud,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}唯有负责北极那盏独一无二的路灯的点灯人，和他那位负责南极唯一一盏路灯的同行，{/layer}" id say_ch16_s02_p003
label ch16_s02_p004:
label leaf06_149_1:
    $ book_id, part06, leaf06 = ('ch16_s02_p004', 1, 'leaf06_149_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}menaient des vies d’oisiveté et de nonchalance : ils travaillaient deux fois par an.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}过着闲散悠哉的日子。他们一年只干两次活儿。{/layer}" id say_ch16_s02_p004
label ch17_s01_p001:
label leaf06_150_1:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 1, 'leaf06_150_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand on veut faire de l’esprit, il arrive que l’on mente un peu.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}想说点俏皮话，有时免不了撒点小谎。{/layer}" id say_ch17_s01_p001
label leaf06_150_2:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 2, 'leaf06_150_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je n’ai pas été très honnête en vous parlant des allumeurs de réverbères.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}讲点灯人的时候，我对你们不大老实。{/layer}" id say_leaf06_150_2
label leaf06_150_3:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 3, 'leaf06_150_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je risque de donner une fausse idée de notre planète à ceux qui ne la connaissent pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}没来过我们星球的人，听了我的话，怕是会弄错我们星球的模样。{/layer}" id say_leaf06_150_3
label leaf06_150_4:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 4, 'leaf06_150_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les hommes occupent très peu de place sur la terre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}人类在地球上占的地方很少。{/layer}" id say_leaf06_150_4
label leaf06_150_5:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 5, 'leaf06_150_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Si les deux milliards d’habitants qui peuplent la terre se tenaient debout et un peu serrés, comme pour un meeting,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}住在地球上的二十亿人，要是像开大会那样站着，稍稍挤一挤，{/layer}" id say_leaf06_150_5
label leaf06_150_6:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 6, 'leaf06_150_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}ils logeraient aisément sur une place publique de vingt milles de long sur vingt milles de large.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}一座长二十英里、宽二十英里的广场就能轻轻松松容下他们。{/layer}" id say_leaf06_150_6
label leaf06_150_7:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 7, 'leaf06_150_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}On pourrait entasser l’humanité sur le moindre petit îlot du Pacifique.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}太平洋上随便一个小小的岛，就能挤下全人类。{/layer}" id say_leaf06_150_7
label leaf06_150_8:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 8, 'leaf06_150_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les grandes personnes, bien sûr, ne vous croiront pas. Elles s’imaginent tenir beaucoup de place.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}大人们当然不会信你们。他们以为自己占的地方可大了。{/layer}" id say_leaf06_150_8
label leaf06_150_9:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 9, 'leaf06_150_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles se voient importantes comme des baobabs. Vous leur conseillerez donc de faire le calcul.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们觉得自己跟猴面包树一样了不起。你们不妨劝他们算算看。{/layer}" id say_leaf06_150_9
label leaf06_150_10:
    $ book_id, part06, leaf06 = ('ch17_s01_p001', 10, 'leaf06_150_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Elles adorent les chiffres : ça leur plaira. Mais ne perdez pas votre temps à ce pensum. C’est inutile. Vous avez confiance en moi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们酷爱数字，准会喜欢。你们可别在这苦差事上浪费时间。用不着。你们信得过我。{/layer}" id say_leaf06_150_10
label ch17_s01_p002:
label leaf06_151_1:
    $ book_id, part06, leaf06 = ('ch17_s01_p002', 1, 'leaf06_151_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince, une fois sur terre, fut donc bien surpris de ne voir personne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所以小王子落在地球上，竟连个人影都见不着，着实吃了一惊。{/layer}" id say_ch17_s01_p002
label leaf06_151_2:
    $ book_id, part06, leaf06 = ('ch17_s01_p002', 2, 'leaf06_151_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il avait déjà peur de s’être trompé de planète, quand un anneau couleur de lune remua dans le sable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他已经有点儿担心自己弄错了星球，就在这时，沙地里一个月亮颜色的圆环动了一下。{/layer}" id say_leaf06_151_2
label ch17_s01_p003:
label leaf06_152_1:
    $ book_id, part06, leaf06 = ('ch17_s01_p003', 1, 'leaf06_152_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonne nuit, fit le petit prince à tout hasard.\n– Bonne nuit, fit le serpent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“晚安。”小王子姑且招呼了一声。\n“晚安。”蛇说。{/layer}" id say_ch17_s01_p003
label leaf06_152_2:
    $ book_id, part06, leaf06 = ('ch17_s01_p003', 2, 'leaf06_152_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Sur quelle planète suis-je tombé ? demanda le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我落在哪颗星球上了？”小王子问。{/layer}" id say_leaf06_152_2
label ch17_s01_p004:
label leaf06_153_1:
    $ book_id, part06, leaf06 = ('ch17_s01_p004', 1, 'leaf06_153_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Sur la Terre, en Afrique, répondit le serpent.\n– Ah !… Il n’y a donc personne sur la Terre ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“地球，非洲。”蛇回答。\n“啊！……地球上原来没有人吗？”{/layer}" id say_ch17_s01_p004
label leaf06_153_2:
    $ book_id, part06, leaf06 = ('ch17_s01_p004', 2, 'leaf06_153_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ici c’est le désert. Il n’y a personne dans les déserts. La Terre est grande, dit le serpent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这儿是沙漠。沙漠里没有人。地球大着呢。”蛇说。{/layer}" id say_leaf06_153_2
label ch17_s01_p005:
label leaf06_154_1:
    $ book_id, part06, leaf06 = ('ch17_s01_p005', 1, 'leaf06_154_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince s’assit sur une pierre et leva les yeux vers le ciel :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子在一块石头上坐下，抬起眼睛望着天空。{/layer}" id say_ch17_s01_p005
label leaf06_154_2:
    $ book_id, part06, leaf06 = ('ch17_s01_p005', 2, 'leaf06_154_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je me demande, dit-il, si les étoiles sont éclairées afin que chacun puisse un jour retrouver la sienne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我在想，”他说，“星星亮着，是不是为了让每个人有一天都能找回自己的那一颗。{/layer}" id say_leaf06_154_2
label leaf06_154_3:
    $ book_id, part06, leaf06 = ('ch17_s01_p005', 3, 'leaf06_154_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Regarde ma planète. Elle est juste au-dessus de nous… Mais comme elle est loin !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}瞧我的星球。就在我们头顶上……可它多远啊！”{/layer}" id say_leaf06_154_3
label leaf06_154_4:
    $ book_id, part06, leaf06 = ('ch17_s01_p005', 4, 'leaf06_154_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Elle est belle, dit le serpent. Que viens-tu faire ici ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“它真美，”蛇说，“你来这儿做什么？”{/layer}" id say_leaf06_154_4
label ch17_s02_p001:
label leaf06_155_1:
    $ book_id, part06, leaf06 = ('ch17_s02_p001', 1, 'leaf06_155_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’ai des difficultés avec une fleur, dit le petit prince.\n– Ah ! fit le serpent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我跟一朵花闹了点别扭。”小王子说。\n“啊！”蛇说。{/layer}" id say_ch17_s02_p001
label leaf06_155_2:
    $ book_id, part06, leaf06 = ('ch17_s02_p001', 2, 'leaf06_155_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et ils se turent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们不说话了。{/layer}" id say_leaf06_155_2
label leaf06_155_3:
    $ book_id, part06, leaf06 = ('ch17_s02_p001', 3, 'leaf06_155_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Où sont les hommes ? reprit enfin le petit prince. On est un peu seul dans le désert…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“人都在哪儿呢？”小王子终于又开口了，“沙漠里有点儿孤单……”{/layer}" id say_leaf06_155_3
label ch17_s02_p002:
label leaf06_156_1:
    $ book_id, part06, leaf06 = ('ch17_s02_p002', 1, 'leaf06_156_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– On est seul aussi chez les hommes, dit le serpent.\nLe petit prince le regarda longtemps :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“在人群里也孤单。”蛇说。\n小王子看了它好久。{/layer}" id say_ch17_s02_p002
label leaf06_156_2:
    $ book_id, part06, leaf06 = ('ch17_s02_p002', 2, 'leaf06_156_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu es une drôle de bête, lui dit-il enfin, mince comme un doigt…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你真是只奇怪的动物，”他终于说，“细得像根手指……”{/layer}" id say_leaf06_156_2
label leaf06_156_3:
    $ book_id, part06, leaf06 = ('ch17_s02_p002', 3, 'leaf06_156_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais je suis plus puissant que le doigt d’un roi, dit le serpent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可我比国王的手指更有力量。”蛇说。{/layer}" id say_leaf06_156_3
label ch17_s02_p003:
label leaf06_157_1:
    $ book_id, part06, leaf06 = ('ch17_s02_p003', 1, 'leaf06_157_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince eut un sourire :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子微微一笑。{/layer}" id say_ch17_s02_p003
label leaf06_157_2:
    $ book_id, part06, leaf06 = ('ch17_s02_p003', 2, 'leaf06_157_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu n’es pas bien puissant… tu n’as même pas de pattes… tu ne peux même pas voyager…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你可没多大力量……你连脚都没有……连旅行都不能……”{/layer}" id say_leaf06_157_2
label leaf06_157_3:
    $ book_id, part06, leaf06 = ('ch17_s02_p003', 3, 'leaf06_157_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je puis t’emporter plus loin qu’un navire, dit le serpent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我能带你去比船能到的还远的地方。”蛇说。{/layer}" id say_leaf06_157_3
label leaf06_157_4:
    $ book_id, part06, leaf06 = ('ch17_s02_p003', 4, 'leaf06_157_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il s’enroula autour de la cheville du petit prince, comme un bracelet d’or :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}它像只金镯子，缠住了小王子的脚踝。{/layer}" id say_leaf06_157_4
label ch17_s02_p004:
label leaf06_158_1:
    $ book_id, part06, leaf06 = ('ch17_s02_p004', 1, 'leaf06_158_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Celui que je touche, je le rends à la terre dont il est sorti, dit-il encore. Mais tu es pur et tu viens d’une étoile…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我碰到谁，就把谁还给生他的泥土，”它又说，“可你是纯洁的，你来自一颗星星……”{/layer}" id say_ch17_s02_p004
label leaf06_158_2:
    $ book_id, part06, leaf06 = ('ch17_s02_p004', 2, 'leaf06_158_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince ne répondit rien.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子没回答。{/layer}" id say_leaf06_158_2
label leaf06_158_3:
    $ book_id, part06, leaf06 = ('ch17_s02_p004', 3, 'leaf06_158_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu me fais pitié, toi si faible, sur cette Terre de granit. Je puis t’aider un jour si tu regrettes trop ta planète. Je puis…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“在这花岗岩的地球上，你这么柔弱，真叫我心疼。哪天你太想念自己的星球，我可以帮你。我可以……”{/layer}" id say_leaf06_158_3
label ch17_s02_p005:
label leaf06_159_1:
    $ book_id, part06, leaf06 = ('ch17_s02_p005', 1, 'leaf06_159_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oh ! J’ai très bien compris, fit le petit prince, mais pourquoi parles-tu toujours par énigmes ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“噢！我全明白了，”小王子说，“可你为什么老是打哑谜？”{/layer}" id say_ch17_s02_p005
label leaf06_159_2:
    $ book_id, part06, leaf06 = ('ch17_s02_p005', 2, 'leaf06_159_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je les résous toutes, dit le serpent.\nEt ils se turent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我什么谜都解得开。”蛇说。\n他们不说话了。{/layer}" id say_leaf06_159_2
label ch18_s01_p001:
label leaf06_160_1:
    $ book_id, part06, leaf06 = ('ch18_s01_p001', 1, 'leaf06_160_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince traversa le désert et ne rencontra qu’une fleur. Une fleur à trois pétales, une fleur de rien du tout…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子穿过沙漠，只遇见了一朵花。一朵三片花瓣的花，一朵毫不起眼的花……{/layer}" id say_ch18_s01_p001
label ch18_s01_p002:
label leaf06_161_1:
    $ book_id, part06, leaf06 = ('ch18_s01_p002', 1, 'leaf06_161_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, dit le petit prince.\n– Bonjour, dit la fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你好。”小王子说。\n“你好。”花儿说。{/layer}" id say_ch18_s01_p002
label leaf06_161_2:
    $ book_id, part06, leaf06 = ('ch18_s01_p002', 2, 'leaf06_161_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Où sont les hommes ? demanda poliment le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“人都在哪儿呢？”小王子彬彬有礼地问。{/layer}" id say_leaf06_161_2
label ch18_s01_p003:
label leaf06_162_1:
    $ book_id, part06, leaf06 = ('ch18_s01_p003', 1, 'leaf06_162_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}La fleur, un jour, avait vu passer une caravane :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有一天，花儿曾看见一支商队经过。{/layer}" id say_ch18_s01_p003
label ch18_s02_p001:
label leaf06_163_1:
    $ book_id, part06, leaf06 = ('ch18_s02_p001', 1, 'leaf06_163_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les hommes ? Il en existe, je crois, six ou sept. Je les ai aperçus il y a des années.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“人吗？我想，世上有六七个吧。好多年前我远远见过他们。{/layer}" id say_ch18_s02_p001
label ch18_s02_p002:
label leaf06_164_1:
    $ book_id, part06, leaf06 = ('ch18_s02_p002', 1, 'leaf06_164_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais on ne sait jamais où les trouver. Le vent les promène. Ils manquent de racines, ça les gêne beaucoup.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可从来不知道上哪儿去找他们。风带着他们到处跑。他们没有根，这可给他们添了不少麻烦。”{/layer}" id say_ch18_s02_p002
label ch18_s02_p003:
label leaf06_165_1:
    $ book_id, part06, leaf06 = ('ch18_s02_p003', 1, 'leaf06_165_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Adieu, fit le petit prince.\n– Adieu, dit la fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“再见。”小王子说。\n“再见。”花儿说。{/layer}" id say_ch18_s02_p003
label ch19_s01_p001:
label leaf06_166_1:
    $ book_id, part06, leaf06 = ('ch19_s01_p001', 1, 'leaf06_166_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince fit l’ascension d’une haute montagne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子爬上了一座高山。{/layer}" id say_ch19_s01_p001
label leaf06_166_2:
    $ book_id, part06, leaf06 = ('ch19_s01_p001', 2, 'leaf06_166_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les seules montagnes qu’il eût jamais connues étaient les trois volcans qui lui arrivaient au genou.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他从前见过的山，就只有那三座才到他膝盖的火山。{/layer}" id say_leaf06_166_2
label ch19_s01_p002:
label leaf06_167_1:
    $ book_id, part06, leaf06 = ('ch19_s01_p002', 1, 'leaf06_167_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il se servait du volcan éteint comme d’un tabouret. « D’une montagne haute comme celle-ci, se dit-il donc,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那座死火山，他还拿来当凳子坐。所以他想：“从这么高的山上，{/layer}" id say_ch19_s01_p002
label ch19_s01_p003:
label leaf06_168_1:
    $ book_id, part06, leaf06 = ('ch19_s01_p003', 1, 'leaf06_168_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}j’apercevrai d’un coup toute la planète et tous les hommes… » Mais il n’aperçut rien que des aiguilles de roc bien aiguisées.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我一眼就能看见整颗星球和所有的人……”可他看见的，只有些尖得像针的岩石。{/layer}" id say_ch19_s01_p003
label leaf06_168_2:
    $ book_id, part06, leaf06 = ('ch19_s01_p003', 2, 'leaf06_168_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, dit-il à tout hasard.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你们好。”他姑且招呼了一声。{/layer}" id say_leaf06_168_2
label ch19_s02_p001:
label leaf06_169_1:
    $ book_id, part06, leaf06 = ('ch19_s02_p001', 1, 'leaf06_169_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour… Bonjour… Bonjour… répondit l’écho.\n– Qui êtes-vous ? dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你们好……你们好……你们好……”回声答道。\n“你们是谁？”小王子问。{/layer}" id say_ch19_s02_p001
label leaf06_169_2:
    $ book_id, part06, leaf06 = ('ch19_s02_p001', 2, 'leaf06_169_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Qui êtes-vous… qui êtes-vous… qui êtes-vous… répondit l’écho.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你们是谁……你们是谁……你们是谁……”回声答道。{/layer}" id say_leaf06_169_2
label ch19_s02_p002:
label leaf06_170_1:
    $ book_id, part06, leaf06 = ('ch19_s02_p002', 1, 'leaf06_170_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Soyez mes amis, je suis seul, dit-il.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“跟我做朋友吧，我很孤单。”他说。{/layer}" id say_ch19_s02_p002
label ch19_s02_p003:
label leaf06_171_1:
    $ book_id, part06, leaf06 = ('ch19_s02_p003', 1, 'leaf06_171_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je suis seul… je suis seul… je suis seul… répondit l’écho.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我很孤单……我很孤单……我很孤单……”回声答道。{/layer}" id say_ch19_s02_p003
label ch19_s02_p004:
label leaf06_172_1:
    $ book_id, part06, leaf06 = ('ch19_s02_p004', 1, 'leaf06_172_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Quelle drôle de planète ! pensa-t-il alors. Elle est toute sèche, et toute pointue et toute salée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“多奇怪的星球啊！”他想，“到处干巴巴的，尖尖的，咸咸的。{/layer}" id say_ch19_s02_p004
label leaf06_172_2:
    $ book_id, part06, leaf06 = ('ch19_s02_p004', 2, 'leaf06_172_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et les hommes manquent d’imagination. Ils répètent ce qu’on leur dit… Chez moi j’avais une fleur : elle parlait toujours la première… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}人也缺少想象力。你跟他们说什么，他们就重复什么……在家里，我有一朵花，她总是先开口……”{/layer}" id say_leaf06_172_2
label ch20_s01_p001:
label leaf06_173_1:
    $ book_id, part06, leaf06 = ('ch20_s01_p001', 1, 'leaf06_173_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais il arriva que le petit prince, ayant longtemps marché à travers les sables, les rocs et les neiges, découvrit enfin une route.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是小王子在沙地、岩石和积雪间走了很久很久之后，终于发现了一条大路。{/layer}" id say_ch20_s01_p001
label leaf06_173_2:
    $ book_id, part06, leaf06 = ('ch20_s01_p001', 2, 'leaf06_173_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et les routes vont toutes chez les hommes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所有的路都通往有人烟的地方。{/layer}" id say_leaf06_173_2
label ch20_s01_p002:
label leaf06_174_1:
    $ book_id, part06, leaf06 = ('ch20_s01_p002', 1, 'leaf06_174_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, dit-il.\nC’était un jardin fleuri de roses.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你们好。”他说。\n那是座开满玫瑰的花园。{/layer}" id say_ch20_s01_p002
label ch20_s01_p003:
label leaf06_175_1:
    $ book_id, part06, leaf06 = ('ch20_s01_p003', 1, 'leaf06_175_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, dirent les roses.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你好。”玫瑰们说。{/layer}" id say_ch20_s01_p003
label leaf06_175_2:
    $ book_id, part06, leaf06 = ('ch20_s01_p003', 2, 'leaf06_175_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince les regarda. Elles ressemblaient toutes à sa fleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子望着她们。她们全都像他的花。{/layer}" id say_leaf06_175_2
label ch20_s01_p004:
label leaf06_176_1:
    $ book_id, part06, leaf06 = ('ch20_s01_p004', 1, 'leaf06_176_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Qui êtes-vous ? leur demanda-t-il, stupéfait.\n– Nous sommes des roses, dirent les roses.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你们是谁？”他惊愕地问。\n“我们是玫瑰。”玫瑰们说。{/layer}" id say_ch20_s01_p004
label leaf06_176_2:
    $ book_id, part06, leaf06 = ('ch20_s01_p004', 2, 'leaf06_176_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! fit le petit prince…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！”小王子说……{/layer}" id say_leaf06_176_2
label ch20_s02_p001:
label leaf06_177_1:
    $ book_id, part06, leaf06 = ('ch20_s02_p001', 1, 'leaf06_177_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il se sentit très malheureux. Sa fleur lui avait raconté qu’elle était seule de son espèce dans l’univers.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他觉得自己很不幸。他的花告诉过他，整个宇宙里，像她这样的花只有她一朵。{/layer}" id say_ch20_s02_p001
label leaf06_177_2:
    $ book_id, part06, leaf06 = ('ch20_s02_p001', 2, 'leaf06_177_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et voici qu’il en était cinq mille, toutes semblables, dans un seul jardin !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可眼前，光是一座花园里就有五千朵一模一样的花！{/layer}" id say_leaf06_177_2
label ch20_s02_p002:
label leaf06_178_1:
    $ book_id, part06, leaf06 = ('ch20_s02_p002', 1, 'leaf06_178_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Elle serait bien vexée, se dit-il, si elle voyait ça…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“她要是看见了，准会觉得很没面子……”他心想，{/layer}" id say_ch20_s02_p002
label leaf06_178_2:
    $ book_id, part06, leaf06 = ('ch20_s02_p002', 2, 'leaf06_178_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}elle tousserait énormément et ferait semblant de mourir pour échapper au ridicule.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“为了不让人笑话，她会拼命咳嗽，装作快要死了。{/layer}" id say_leaf06_178_2
label leaf06_178_3:
    $ book_id, part06, leaf06 = ('ch20_s02_p002', 3, 'leaf06_178_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je serais bien obligé de faire semblant de la soigner, car, sinon, pour m’humilier moi aussi, elle se laisserait vraiment mourir… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我就非得装作照料她不可。否则，为了也叫我下不来台，她说不定真会由着自己死去……”{/layer}" id say_leaf06_178_3
label ch20_s02_p003:
label leaf06_179_1:
    $ book_id, part06, leaf06 = ('ch20_s02_p003', 1, 'leaf06_179_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puis il se dit encore : « Je me croyais riche d’une fleur unique, et je ne possède qu’une rose ordinaire.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}随后他又想：“我以为我很富有，因为有一朵独一无二的花，原来我只有一朵普普通通的玫瑰。{/layer}" id say_ch20_s02_p003
label leaf06_179_2:
    $ book_id, part06, leaf06 = ('ch20_s02_p003', 2, 'leaf06_179_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ça et mes trois volcans qui m’arrivent au genou, et dont l’un, peut-être, est éteint pour toujours,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就这么一朵花，再加上三座才到我膝盖的火山，其中一座也许永远熄灭了，{/layer}" id say_leaf06_179_2
label ch20_s02_p004:
label leaf06_180_1:
    $ book_id, part06, leaf06 = ('ch20_s02_p004', 1, 'leaf06_180_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}ça ne fait pas de moi un bien grand prince… » Et, couché dans l’herbe, il pleura.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}凭这些，我可算不上多了不起的王子……”他趴在草地上，哭了。{/layer}" id say_ch20_s02_p004
label ch21_s01_p001:
label leaf06_181_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p001', 1, 'leaf06_181_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est alors qu’apparut le renard.\n– Bonjour, dit le renard.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就在这时，狐狸出现了。\n“你好。”狐狸说。{/layer}" id say_ch21_s01_p001
label leaf06_181_2:
    $ book_id, part06, leaf06 = ('ch21_s01_p001', 2, 'leaf06_181_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, répondit poliment le petit prince, qui se retourna mais ne vit rien.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你好。”小王子有礼貌地回答。他转过身来，却什么也没看见。{/layer}" id say_leaf06_181_2
label leaf06_181_3:
    $ book_id, part06, leaf06 = ('ch21_s01_p001', 3, 'leaf06_181_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je suis là, dit la voix, sous le pommier.\n– Qui es-tu ? dit le petit prince. Tu es bien joli…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我在这儿，”那声音说，“在苹果树底下。”\n“你是谁呀？”小王子说，“你真漂亮……”{/layer}" id say_leaf06_181_3
label leaf06_181_4:
    $ book_id, part06, leaf06 = ('ch21_s01_p001', 4, 'leaf06_181_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je suis un renard, dit le renard.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我是狐狸。”狐狸说。{/layer}" id say_leaf06_181_4
label ch21_s01_p002:
label leaf06_182_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p002', 1, 'leaf06_182_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Viens jouer avec moi, lui proposa le petit prince. Je suis tellement triste…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“来跟我玩吧，”小王子邀他，“我心里好难过……”{/layer}" id say_ch21_s01_p002
label ch21_s01_p003:
label leaf06_183_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p003', 1, 'leaf06_183_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne puis pas jouer avec toi, dit le renard. Je ne suis pas apprivoisé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我不能跟你玩，”狐狸说，“我还没被驯服。”{/layer}" id say_ch21_s01_p003
label leaf06_183_2:
    $ book_id, part06, leaf06 = ('ch21_s01_p003', 2, 'leaf06_183_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! pardon, fit le petit prince.\nMais, après réflexion, il ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！对不起。”小王子说。\n不过想了想，他又问：{/layer}" id say_leaf06_183_2
label leaf06_183_3:
    $ book_id, part06, leaf06 = ('ch21_s01_p003', 3, 'leaf06_183_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Qu’est-ce que signifie « apprivoiser » ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“‘驯服’是什么意思？”{/layer}" id say_leaf06_183_3
label ch21_s01_p004:
label leaf06_184_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p004', 1, 'leaf06_184_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu n’es pas d’ici, dit le renard, que cherches-tu ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你不是这儿的人，”狐狸说，“你在找什么？”{/layer}" id say_ch21_s01_p004
label leaf06_184_2:
    $ book_id, part06, leaf06 = ('ch21_s01_p004', 2, 'leaf06_184_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je cherche les hommes, dit le petit prince. Qu’est-ce que signifie « apprivoiser » ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我在找人，”小王子说，“‘驯服’是什么意思？”{/layer}" id say_leaf06_184_2
label leaf06_184_3:
    $ book_id, part06, leaf06 = ('ch21_s01_p004', 3, 'leaf06_184_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les hommes, dit le renard, ils ont des fusils et ils chassent. C’est bien gênant !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“人哪，”狐狸说，“他们有枪，还打猎。真讨厌！{/layer}" id say_leaf06_184_3
label leaf06_184_4:
    $ book_id, part06, leaf06 = ('ch21_s01_p004', 4, 'leaf06_184_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ils élèvent aussi des poules. C’est leur seul intérêt. Tu cherches des poules ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们也养鸡。这是他们唯一的可取之处。你找鸡吗？”{/layer}" id say_leaf06_184_4
label leaf06_184_5:
    $ book_id, part06, leaf06 = ('ch21_s01_p004', 5, 'leaf06_184_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non, dit le petit prince. Je cherche des amis. Qu’est-ce que signifie « apprivoiser » ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“不，”小王子说，“我找朋友。‘驯服’是什么意思？”{/layer}" id say_leaf06_184_5
label ch21_s01_p005:
label leaf06_185_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p005', 1, 'leaf06_185_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est une chose trop oubliée, dit le renard. Ça signifie « créer des liens… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这是一件人们差不多忘光了的事，”狐狸说，“意思是‘建立联系……’”{/layer}" id say_ch21_s01_p005
label leaf06_185_2:
    $ book_id, part06, leaf06 = ('ch21_s01_p005', 2, 'leaf06_185_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Créer des liens ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“建立联系？”{/layer}" id say_leaf06_185_2
label leaf06_185_3:
    $ book_id, part06, leaf06 = ('ch21_s01_p005', 3, 'leaf06_185_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr, dit le renard. Tu n’es encore pour moi qu’un petit garçon tout semblable à cent mille petits garçons.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然，”狐狸说，“对我来说，你还只是个小男孩，跟十万个小男孩一模一样。{/layer}" id say_leaf06_185_3
label leaf06_185_4:
    $ book_id, part06, leaf06 = ('ch21_s01_p005', 4, 'leaf06_185_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je n’ai pas besoin de toi. Et tu n’as pas besoin de moi non plus. Je ne suis pour toi qu’un renard semblable à cent mille renards.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我用不着你。你也用不着我。对你来说，我也只是一只狐狸，跟十万只狐狸一模一样。{/layer}" id say_leaf06_185_4
label leaf06_185_5:
    $ book_id, part06, leaf06 = ('ch21_s01_p005', 5, 'leaf06_185_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais, si tu m’apprivoises, nous aurons besoin l’un de l’autre. Tu seras pour moi unique au monde. Je serai pour toi unique au monde…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是，你要是驯服了我，我们就会彼此需要。对我来说，你将是世上独一无二的。对你来说，我也将是世上独一无二的……”{/layer}" id say_leaf06_185_5
label ch21_s01_p006:
label leaf06_186_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p006', 1, 'leaf06_186_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je commence à comprendre, dit le petit prince. Il y a une fleur… je crois qu’elle m’a apprivoisé…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我有点儿懂了，”小王子说，“有一朵花……我想是她驯服了我……”{/layer}" id say_ch21_s01_p006
label leaf06_186_2:
    $ book_id, part06, leaf06 = ('ch21_s01_p006', 2, 'leaf06_186_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est possible, dit le renard. On voit sur la Terre toutes sortes de choses…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“有可能，”狐狸说，“地球上什么事都有……”{/layer}" id say_leaf06_186_2
label leaf06_186_3:
    $ book_id, part06, leaf06 = ('ch21_s01_p006', 3, 'leaf06_186_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oh ! ce n’est pas sur la Terre, dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“噢！可那不是在地球上。”小王子说。{/layer}" id say_leaf06_186_3
label ch21_s01_p007:
label leaf06_187_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p007', 1, 'leaf06_187_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le renard parut très intrigué :\n– Sur une autre planète ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}狐狸显得很好奇：\n“在另一颗星球上？”{/layer}" id say_ch21_s01_p007
label leaf06_187_2:
    $ book_id, part06, leaf06 = ('ch21_s01_p007', 2, 'leaf06_187_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oui.\n– Il y a des chasseurs, sur cette planète-là ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“对。”\n“那颗星球上有猎人吗？”{/layer}" id say_leaf06_187_2
label leaf06_187_3:
    $ book_id, part06, leaf06 = ('ch21_s01_p007', 3, 'leaf06_187_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non.\n– Ça, c’est intéressant ! Et des poules ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没有。”\n“这倒好！那鸡呢？”{/layer}" id say_leaf06_187_3
label leaf06_187_4:
    $ book_id, part06, leaf06 = ('ch21_s01_p007', 4, 'leaf06_187_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Non.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没有。”{/layer}" id say_leaf06_187_4
label ch21_s01_p008:
label leaf06_188_1:
    $ book_id, part06, leaf06 = ('ch21_s01_p008', 1, 'leaf06_188_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Rien n’est parfait, soupira le renard.\nMais le renard revint à son idée :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没有十全十美的事呀。”狐狸叹了口气。\n不过狐狸又转回到原来的话头：{/layer}" id say_ch21_s01_p008
label leaf06_188_2:
    $ book_id, part06, leaf06 = ('ch21_s01_p008', 2, 'leaf06_188_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ma vie est monotone. Je chasse les poules, les hommes me chassent. Toutes les poules se ressemblent, et tous les hommes se ressemblent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我的日子很单调。我追鸡，人追我。鸡都长得一个样，人也都长得一个样。{/layer}" id say_leaf06_188_2
label leaf06_188_3:
    $ book_id, part06, leaf06 = ('ch21_s01_p008', 3, 'leaf06_188_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je m’ennuie donc un peu. Mais, si tu m’apprivoises, ma vie sera comme ensoleillée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所以我有点儿闷。可你要是驯服了我，我的日子就会像照进了阳光。{/layer}" id say_leaf06_188_3
label leaf06_188_4:
    $ book_id, part06, leaf06 = ('ch21_s01_p008', 4, 'leaf06_188_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je connaîtrai un bruit de pas qui sera différent de tous les autres. Les autres pas me font rentrer sous terre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我会认得一种脚步声，跟所有别的脚步声都不一样。别的脚步声会让我钻回地下去。{/layer}" id say_leaf06_188_4
label ch21_s02_p001:
label leaf06_189_1:
    $ book_id, part06, leaf06 = ('ch21_s02_p001', 1, 'leaf06_189_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le tien m’appellera hors du terrier, comme une musique. Et puis regarde ! Tu vois, là-bas, les champs de blé ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你的脚步声会像音乐一样，唤我走出洞来。还有，瞧！你看见那边的麦田了吗？{/layer}" id say_ch21_s02_p001
label leaf06_189_2:
    $ book_id, part06, leaf06 = ('ch21_s02_p001', 2, 'leaf06_189_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je ne mange pas de pain. Le blé pour moi est inutile. Les champs de blé ne me rappellent rien. Et ça, c’est triste !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我不吃面包。麦子对我没有用。看见麦田，我什么也想不起。这可真叫人伤心！{/layer}" id say_leaf06_189_2
label ch21_s02_p002:
label leaf06_190_1:
    $ book_id, part06, leaf06 = ('ch21_s02_p002', 1, 'leaf06_190_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais tu as des cheveux couleur d’or. Alors ce sera merveilleux quand tu m’auras apprivoisé !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可你的头发是金子的颜色。等你驯服了我，那可就妙极了！{/layer}" id say_ch21_s02_p002
label ch21_s02_p003:
label leaf06_191_1:
    $ book_id, part06, leaf06 = ('ch21_s02_p003', 1, 'leaf06_191_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le blé, qui est doré, me fera souvenir de toi. Et j’aimerai le bruit du vent dans le blé…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}麦子是金黄的，会叫我想起你。我也会喜欢上风吹麦子的声音……”{/layer}" id say_ch21_s02_p003
label leaf06_191_2:
    $ book_id, part06, leaf06 = ('ch21_s02_p003', 2, 'leaf06_191_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le renard se tut et regarda longtemps le petit prince :\n– S’il te plaît… apprivoise-moi ! dit-il.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}狐狸不说话了，望着小王子望了好久。\n“求求你……驯服我吧！”他说。{/layer}" id say_leaf06_191_2
label ch21_s02_p004:
label leaf06_192_1:
    $ book_id, part06, leaf06 = ('ch21_s02_p004', 1, 'leaf06_192_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je veux bien, répondit le petit prince, mais je n’ai pas beaucoup de temps.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我很愿意，”小王子回答，“可是我的时间不多。{/layer}" id say_ch21_s02_p004
label leaf06_192_2:
    $ book_id, part06, leaf06 = ('ch21_s02_p004', 2, 'leaf06_192_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’ai des amis à découvrir et beaucoup de choses à connaître.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我还得去找朋友，还有好多东西要认识。”{/layer}" id say_leaf06_192_2
label leaf06_192_3:
    $ book_id, part06, leaf06 = ('ch21_s02_p004', 3, 'leaf06_192_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– On ne connaît que les choses que l’on apprivoise, dit le renard. Les hommes n’ont plus le temps de rien connaître.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“只有你驯服了的，你才会真正认识，”狐狸说，“人们已经没时间去认识任何东西了。{/layer}" id say_leaf06_192_3
label leaf06_192_4:
    $ book_id, part06, leaf06 = ('ch21_s02_p004', 4, 'leaf06_192_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ils achètent des choses toutes faites chez les marchands.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他们到商人那里，买的都是现成的东西。{/layer}" id say_leaf06_192_4
label leaf06_192_5:
    $ book_id, part06, leaf06 = ('ch21_s02_p004', 5, 'leaf06_192_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais comme il n’existe point de marchands d’amis, les hommes n’ont plus d’amis. Si tu veux un ami, apprivoise-moi !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可世上没有卖朋友的商人，人们也就没有朋友了。你想有个朋友，就驯服我吧！”{/layer}" id say_leaf06_192_5
label ch21_s02_p005:
label leaf06_193_1:
    $ book_id, part06, leaf06 = ('ch21_s02_p005', 1, 'leaf06_193_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Que faut-il faire ? dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“该怎么做呢？”小王子问。{/layer}" id say_ch21_s02_p005
label leaf06_193_2:
    $ book_id, part06, leaf06 = ('ch21_s02_p005', 2, 'leaf06_193_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il faut être très patient, répondit le renard. Tu t’assoiras d’abord un peu loin de moi, comme ça, dans l’herbe.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“得非常有耐心，”狐狸回答，“起初你要坐得离我远一点儿，像这样，坐在草丛里。{/layer}" id say_leaf06_193_2
label ch21_s02_p006:
label leaf06_194_1:
    $ book_id, part06, leaf06 = ('ch21_s02_p006', 1, 'leaf06_194_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je te regarderai du coin de l’œil et tu ne diras rien. Le langage est source de malentendus.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我会用眼角偷偷看你，你什么也别说。语言是误会的根源。{/layer}" id say_ch21_s02_p006
label leaf06_194_2:
    $ book_id, part06, leaf06 = ('ch21_s02_p006', 2, 'leaf06_194_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais, chaque jour, tu pourras t’asseoir un peu plus près…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不过，每一天，你都可以坐得离我近一点儿……”{/layer}" id say_leaf06_194_2
label ch21_s02_p007:
label leaf06_195_1:
    $ book_id, part06, leaf06 = ('ch21_s02_p007', 1, 'leaf06_195_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le lendemain revint le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第二天，小王子又来了。{/layer}" id say_ch21_s02_p007
label ch21_s03_p001:
label leaf06_196_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p001', 1, 'leaf06_196_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il eût mieux valu revenir à la même heure, dit le renard. Si tu viens, par exemple, à quatre heures de l’après-midi,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你要是在同一个钟点来就更好了，”狐狸说，“比方说，你下午四点钟来，{/layer}" id say_ch21_s03_p001
label leaf06_196_2:
    $ book_id, part06, leaf06 = ('ch21_s03_p001', 2, 'leaf06_196_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}dès trois heures je commencerai d’être heureux. Plus l’heure avancera, plus je me sentirai heureux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我从三点钟起就会开始感到幸福。时间越近，我就越幸福。{/layer}" id say_leaf06_196_2
label leaf06_196_3:
    $ book_id, part06, leaf06 = ('ch21_s03_p001', 3, 'leaf06_196_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}À quatre heures, déjà, je m’agiterai et m’inquiéterai ; je découvrirai le prix du bonheur !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}到了四点，我已经坐立不安，牵肠挂肚了。我就会知道幸福有多珍贵！{/layer}" id say_leaf06_196_3
label ch21_s03_p002:
label leaf06_197_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p002', 1, 'leaf06_197_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais si tu viens n’importe quand, je ne saurai jamais à quelle heure m’habiller le cœur… Il faut des rites.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可你要是什么时候来都没个准，我就永远不知道该在几点钟给我的心穿上盛装……得有仪式才行。”{/layer}" id say_ch21_s03_p002
label leaf06_197_2:
    $ book_id, part06, leaf06 = ('ch21_s03_p002', 2, 'leaf06_197_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Qu’est-ce qu’un rite ? dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“什么是仪式？”小王子问。{/layer}" id say_leaf06_197_2
label ch21_s03_p003:
label leaf06_198_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p003', 1, 'leaf06_198_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est aussi quelque chose de trop oublié, dit le renard. C’est ce qui fait qu’un jour est différent des autres jours,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这也是一件人们差不多忘光了的事，”狐狸说，“它使某一天跟别的日子不同，{/layer}" id say_ch21_s03_p003
label leaf06_198_2:
    $ book_id, part06, leaf06 = ('ch21_s03_p003', 2, 'leaf06_198_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}une heure, des autres heures. Il y a un rite, par exemple, chez mes chasseurs. Ils dansent le jeudi avec les filles du village.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}使某一个钟点跟别的钟点不同。比方说，我这儿的猎人就有个仪式。每逢星期四，他们跟村里的姑娘们跳舞。{/layer}" id say_leaf06_198_2
label ch21_s03_p004:
label leaf06_199_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p004', 1, 'leaf06_199_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors le jeudi est jour merveilleux ! Je vais me promener jusqu’à la vigne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是星期四就成了美妙的日子！我可以一直散步到葡萄园去。{/layer}" id say_ch21_s03_p004
label leaf06_199_2:
    $ book_id, part06, leaf06 = ('ch21_s03_p004', 2, 'leaf06_199_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Si les chasseurs dansaient n’importe quand, les jours se ressembleraient tous, et je n’aurais point de vacances.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}要是猎人想什么时候跳舞就什么时候跳，那么每天都会一模一样，我就没有假日了。”{/layer}" id say_leaf06_199_2
label ch21_s03_p005:
label leaf06_200_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p005', 1, 'leaf06_200_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ainsi le petit prince apprivoisa le renard. Et quand l’heure du départ fut proche :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子就这样驯服了狐狸。等到离别的时候快到了，{/layer}" id say_ch21_s03_p005
label ch21_s03_p006:
label leaf06_201_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p006', 1, 'leaf06_201_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! dit le renard… Je pleurerai.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“唉！”狐狸说，“我会哭的。”{/layer}" id say_ch21_s03_p006
label ch21_s03_p007:
label leaf06_202_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p007', 1, 'leaf06_202_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est ta faute, dit le petit prince, je ne te souhaitais point de mal, mais tu as voulu que je t’apprivoise…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这可怪你，”小王子说，“我原不想叫你难过，可你偏要我驯服你……”{/layer}" id say_ch21_s03_p007
label leaf06_202_2:
    $ book_id, part06, leaf06 = ('ch21_s03_p007', 2, 'leaf06_202_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr, dit le renard.\n– Mais tu vas pleurer ! dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然。”狐狸说。\n“可你要哭的呀！”小王子说。{/layer}" id say_leaf06_202_2
label leaf06_202_3:
    $ book_id, part06, leaf06 = ('ch21_s03_p007', 3, 'leaf06_202_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr, dit le renard.\n– Alors tu n’y gagnes rien !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然。”狐狸说。\n“那你什么也没得到呀！”{/layer}" id say_leaf06_202_3
label ch21_s03_p008:
label leaf06_203_1:
    $ book_id, part06, leaf06 = ('ch21_s03_p008', 1, 'leaf06_203_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’y gagne, dit le renard, à cause de la couleur du blé.\nPuis il ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我有收获呀，”狐狸说，“因为麦子的颜色。”\n随后他又说：{/layer}" id say_ch21_s03_p008
label leaf06_203_2:
    $ book_id, part06, leaf06 = ('ch21_s03_p008', 2, 'leaf06_203_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Va revoir les roses. Tu comprendras que la tienne est unique au monde. Tu reviendras me dire adieu, et je te ferai cadeau d’un secret.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“再去看看那些玫瑰吧。你就会明白，你的那一朵是世上独一无二的。回来跟我道别时，我会送你一个秘密。”{/layer}" id say_leaf06_203_2
label ch21_s04_p001:
label leaf06_204_1:
    $ book_id, part06, leaf06 = ('ch21_s04_p001', 1, 'leaf06_204_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince s’en fut revoir les roses.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子又去看那些玫瑰了。{/layer}" id say_ch21_s04_p001
label leaf06_204_2:
    $ book_id, part06, leaf06 = ('ch21_s04_p001', 2, 'leaf06_204_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Vous n’êtes pas du tout semblables à ma rose, vous n’êtes rien encore, leur dit-il.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你们跟我的玫瑰一点儿也不像，你们还什么都不是呢。”他告诉她们。{/layer}" id say_leaf06_204_2
label ch21_s04_p002:
label leaf06_205_1:
    $ book_id, part06, leaf06 = ('ch21_s04_p002', 1, 'leaf06_205_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Personne ne vous a apprivoisées et vous n’avez apprivoisé personne. Vous êtes comme était mon renard.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“没有谁驯服过你们，你们也没驯服过谁。你们就像我的狐狸从前那样。{/layer}" id say_ch21_s04_p002
label leaf06_205_2:
    $ book_id, part06, leaf06 = ('ch21_s04_p002', 2, 'leaf06_205_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ce n’était qu’un renard semblable à cent mille autres. Mais j’en ai fait mon ami, et il est maintenant unique au monde.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那时他只是一只跟十万只别的狐狸一样的狐狸。可我和他交了朋友，如今他就是世上独一无二的了。”{/layer}" id say_leaf06_205_2
label leaf06_205_3:
    $ book_id, part06, leaf06 = ('ch21_s04_p002', 3, 'leaf06_205_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et les roses étaient bien gênées.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}玫瑰们很难为情。{/layer}" id say_leaf06_205_3
label leaf06_205_4:
    $ book_id, part06, leaf06 = ('ch21_s04_p002', 4, 'leaf06_205_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Vous êtes belles, mais vous êtes vides, leur dit-il encore. On ne peut pas mourir pour vous.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你们很美，可你们是空的，”他又说，“人没法为你们去死。{/layer}" id say_leaf06_205_4
label leaf06_205_5:
    $ book_id, part06, leaf06 = ('ch21_s04_p002', 5, 'leaf06_205_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Bien sûr, ma rose à moi, un passant ordinaire croirait qu’elle vous ressemble.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}当然，随便哪个过路人看了我的玫瑰，大概都觉得她跟你们一样。{/layer}" id say_leaf06_205_5
label ch21_s04_p003:
label leaf06_206_1:
    $ book_id, part06, leaf06 = ('ch21_s04_p003', 1, 'leaf06_206_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais à elle seule elle est plus importante que vous toutes, puisque c’est elle que j’ai arrosée.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可她一朵就比你们全体都重要，因为我浇过水的是她。{/layer}" id say_ch21_s04_p003
label leaf06_206_2:
    $ book_id, part06, leaf06 = ('ch21_s04_p003', 2, 'leaf06_206_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puisque c’est elle que j’ai mise sous globe. Puisque c’est elle que j’ai abritée par le paravent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为我给罩上玻璃罩的是她。因为我用屏风护着的是她。{/layer}" id say_leaf06_206_2
label leaf06_206_3:
    $ book_id, part06, leaf06 = ('ch21_s04_p003', 3, 'leaf06_206_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puisque c’est elle dont j’ai tué les chenilles (sauf les deux ou trois pour les papillons).{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为我替她捉死了毛毛虫（留下两三条，好让它们变成蝴蝶）。{/layer}" id say_leaf06_206_3
label leaf06_206_4:
    $ book_id, part06, leaf06 = ('ch21_s04_p003', 4, 'leaf06_206_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puisque c’est elle que j’ai écoutée se plaindre, ou se vanter, ou même quelquefois se taire. Puisque c’est ma rose.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}因为我听她抱怨，听她夸耀自己，有时甚至听她沉默。因为她是我的玫瑰。”{/layer}" id say_leaf06_206_4
label ch21_s04_p004:
label leaf06_207_1:
    $ book_id, part06, leaf06 = ('ch21_s04_p004', 1, 'leaf06_207_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il revint vers le renard :\n– Adieu, dit-il…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又回到狐狸身边。\n“再见。”他说……{/layer}" id say_ch21_s04_p004
label ch21_s04_p005:
label leaf06_208_1:
    $ book_id, part06, leaf06 = ('ch21_s04_p005', 1, 'leaf06_208_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Adieu, dit le renard. Voici mon secret. Il est très simple : on ne voit bien qu’avec le cœur. L’essentiel est invisible pour les yeux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“再见，”狐狸说，“这就是我的秘密。很简单，只有用心才能看得清。最要紧的，眼睛看不见。”{/layer}" id say_ch21_s04_p005
label leaf06_208_2:
    $ book_id, part06, leaf06 = ('ch21_s04_p005', 2, 'leaf06_208_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– L’essentiel est invisible pour les yeux, répéta le petit prince, afin de se souvenir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“最要紧的，眼睛看不见。”小王子重复了一遍，好记在心里。{/layer}" id say_leaf06_208_2
label leaf06_208_3:
    $ book_id, part06, leaf06 = ('ch21_s04_p005', 3, 'leaf06_208_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est le temps que tu as perdu pour ta rose qui fait ta rose si importante.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“正是你为你的玫瑰花掉的时间，才使你的玫瑰变得这样重要。”{/layer}" id say_leaf06_208_3
label leaf06_208_4:
    $ book_id, part06, leaf06 = ('ch21_s04_p005', 4, 'leaf06_208_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est le temps que j’ai perdu pour ma rose… fit le petit prince, afin de se souvenir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“正是我为我的玫瑰花掉的时间……”小王子跟着说，好记在心里。{/layer}" id say_leaf06_208_4
label ch21_s04_p006:
label leaf06_209_1:
    $ book_id, part06, leaf06 = ('ch21_s04_p006', 1, 'leaf06_209_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les hommes ont oublié cette vérité, dit le renard. Mais tu ne dois pas l’oublier.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“人们忘了这个道理，”狐狸说，“可是你不能忘。{/layer}" id say_ch21_s04_p006
label leaf06_209_2:
    $ book_id, part06, leaf06 = ('ch21_s04_p006', 2, 'leaf06_209_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tu deviens responsable pour toujours de ce que tu as apprivoisé. Tu es responsable de ta rose…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你驯服了谁，就从此永远对谁负有责任。你对你的玫瑰负有责任……”{/layer}" id say_leaf06_209_2
label ch21_s04_p007:
label leaf06_210_1:
    $ book_id, part06, leaf06 = ('ch21_s04_p007', 1, 'leaf06_210_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je suis responsable de ma rose… répéta le petit prince, afin de se souvenir.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我对我的玫瑰负有责任……”小王子重复了一遍，好记在心里。{/layer}" id say_ch21_s04_p007
label ch22_s01_p001:
label leaf06_211_1:
    $ book_id, part06, leaf06 = ('ch22_s01_p001', 1, 'leaf06_211_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, dit le petit prince.\n– Bonjour, dit l’aiguilleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你好。”小王子说。\n“你好。”扳道工说。{/layer}" id say_ch22_s01_p001
label leaf06_211_2:
    $ book_id, part06, leaf06 = ('ch22_s01_p001', 2, 'leaf06_211_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Que fais-tu ici ? dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你在这儿做什么？”小王子问。{/layer}" id say_leaf06_211_2
label ch22_s01_p002:
label leaf06_212_1:
    $ book_id, part06, leaf06 = ('ch22_s01_p002', 1, 'leaf06_212_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je trie les voyageurs, par paquets de mille, dit l’aiguilleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我给旅客们分拨，一千人一批。”扳道工说。{/layer}" id say_ch22_s01_p002
label leaf06_212_2:
    $ book_id, part06, leaf06 = ('ch22_s01_p002', 2, 'leaf06_212_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’expédie les trains qui les emportent, tantôt vers la droite, tantôt vers la gauche.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我把载着他们的列车发出去，一会儿发往右边，一会儿发往左边。”{/layer}" id say_leaf06_212_2
label leaf06_212_3:
    $ book_id, part06, leaf06 = ('ch22_s01_p002', 3, 'leaf06_212_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et un rapide illuminé, grondant comme le tonnerre, fit trembler la cabine d’aiguillage.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}一列灯火通明的快车雷鸣般地驶过，震得扳道房直颤。{/layer}" id say_leaf06_212_3
label ch22_s01_p003:
label leaf06_213_1:
    $ book_id, part06, leaf06 = ('ch22_s01_p003', 1, 'leaf06_213_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ils sont bien pressés, dit le petit prince. Que cherchent-ils ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们真着急，”小王子说，“他们在找什么？”{/layer}" id say_ch22_s01_p003
label ch22_s01_p004:
label leaf06_214_1:
    $ book_id, part06, leaf06 = ('ch22_s01_p004', 1, 'leaf06_214_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– L’homme de la locomotive l’ignore lui-même, dit l’aiguilleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“连开火车的人自己也不知道。”扳道工说。{/layer}" id say_ch22_s01_p004
label leaf06_214_2:
    $ book_id, part06, leaf06 = ('ch22_s01_p004', 2, 'leaf06_214_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et gronda, en sens inverse, un second rapide illuminé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}又一列灯火通明的快车从相反的方向轰隆隆驶来。{/layer}" id say_leaf06_214_2
label ch22_s02_p001:
label leaf06_215_1:
    $ book_id, part06, leaf06 = ('ch22_s02_p001', 1, 'leaf06_215_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ils reviennent déjà ? demanda le petit prince…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们这么快就回来了？”小王子问……{/layer}" id say_ch22_s02_p001
label leaf06_215_2:
    $ book_id, part06, leaf06 = ('ch22_s02_p001', 2, 'leaf06_215_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce ne sont pas les mêmes, dit l’aiguilleur. C’est un échange.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“不是同一拨人，”扳道工说，“两拨人换个地方。”{/layer}" id say_leaf06_215_2
label leaf06_215_3:
    $ book_id, part06, leaf06 = ('ch22_s02_p001', 3, 'leaf06_215_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ils n’étaient pas contents, là où ils étaient ?\n– On n’est jamais content là où l’on est, dit l’aiguilleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们在原来的地方不满意吗？”\n“人在哪儿，都不会满意自己待的地方。”扳道工说。{/layer}" id say_leaf06_215_3
label ch22_s02_p002:
label leaf06_216_1:
    $ book_id, part06, leaf06 = ('ch22_s02_p002', 1, 'leaf06_216_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et gronda le tonnerre d’un troisième rapide illuminé.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第三列灯火通明的快车又发出雷鸣般的轰响。{/layer}" id say_ch22_s02_p002
label leaf06_216_2:
    $ book_id, part06, leaf06 = ('ch22_s02_p002', 2, 'leaf06_216_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ils poursuivent les premiers voyageurs ? demanda le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们在追头一拨旅客吗？”小王子问。{/layer}" id say_leaf06_216_2
label leaf06_216_3:
    $ book_id, part06, leaf06 = ('ch22_s02_p002', 3, 'leaf06_216_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ils ne poursuivent rien du tout, dit l’aiguilleur. Ils dorment là-dedans, ou bien ils bâillent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们什么也不追，”扳道工说，“他们在里面睡觉，要不就打呵欠。{/layer}" id say_leaf06_216_3
label leaf06_216_4:
    $ book_id, part06, leaf06 = ('ch22_s02_p002', 4, 'leaf06_216_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les enfants seuls écrasent leur nez contre les vitres.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}只有孩子们把鼻子贴在车窗上，压得扁扁的。”{/layer}" id say_leaf06_216_4
label ch22_s02_p003:
label leaf06_217_1:
    $ book_id, part06, leaf06 = ('ch22_s02_p003', 1, 'leaf06_217_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les enfants seuls savent ce qu’ils cherchent, fit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“只有孩子们知道自己在找什么，”小王子说，{/layer}" id say_ch22_s02_p003
label leaf06_217_2:
    $ book_id, part06, leaf06 = ('ch22_s02_p003', 2, 'leaf06_217_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ils perdent du temps pour une poupée de chiffons, et elle devient très importante, et si on la leur enlève, ils pleurent…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们肯为一个布娃娃花掉好多时间，布娃娃就变得很重要。谁要是把它拿走，他们就哭……”{/layer}" id say_leaf06_217_2
label ch22_s02_p004:
label leaf06_218_1:
    $ book_id, part06, leaf06 = ('ch22_s02_p004', 1, 'leaf06_218_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ils ont de la chance, dit l’aiguilleur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他们真幸运。”扳道工说。{/layer}" id say_ch22_s02_p004
label ch23_s01_p001:
label leaf06_219_1:
    $ book_id, part06, leaf06 = ('ch23_s01_p001', 1, 'leaf06_219_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bonjour, dit le petit prince.\n– Bonjour, dit le marchand.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“您好。”小王子说。\n“你好。”商人说。{/layer}" id say_ch23_s01_p001
label leaf06_219_2:
    $ book_id, part06, leaf06 = ('ch23_s01_p001', 2, 'leaf06_219_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’était un marchand de pilules perfectionnées qui apaisent la soif.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这位商人专卖一种改良的解渴药丸。{/layer}" id say_leaf06_219_2
label ch23_s01_p002:
label leaf06_220_1:
    $ book_id, part06, leaf06 = ('ch23_s01_p002', 1, 'leaf06_220_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}On en avale une par semaine et l’on n’éprouve plus le besoin de boire.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}每星期吞一粒，就再也不觉得需要喝水了。{/layer}" id say_ch23_s01_p002
label ch23_s01_p003:
label leaf06_221_1:
    $ book_id, part06, leaf06 = ('ch23_s01_p003', 1, 'leaf06_221_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pourquoi vends-tu ça ? dit le petit prince.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“您为什么卖这个？”小王子问。{/layer}" id say_ch23_s01_p003
label ch23_s01_p004:
label leaf06_222_1:
    $ book_id, part06, leaf06 = ('ch23_s01_p004', 1, 'leaf06_222_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est une grosse économie de temps, dit le marchand. Les experts ont fait des calculs. On épargne cinquante-trois minutes par semaine.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“能省下好多时间，”商人说，“专家们计算过。每星期能省下五十三分钟。”{/layer}" id say_ch23_s01_p004
label ch23_s02_p001:
label leaf06_223_1:
    $ book_id, part06, leaf06 = ('ch23_s02_p001', 1, 'leaf06_223_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et que fait-on de ces cinquante-trois minutes ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这五十三分钟拿来做什么呢？”{/layer}" id say_ch23_s02_p001
label ch23_s02_p002:
label leaf06_224_1:
    $ book_id, part06, leaf06 = ('ch23_s02_p002', 1, 'leaf06_224_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– On en fait ce que l’on veut…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“想做什么就做什么……”{/layer}" id say_ch23_s02_p002
label ch23_s02_p003:
label leaf06_225_1:
    $ book_id, part06, leaf06 = ('ch23_s02_p003', 1, 'leaf06_225_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Moi, se dit le petit prince, si j’avais cinquante-trois minutes à dépenser, je marcherais tout doucement vers une fontaine… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我呀，”小王子心想，“要是我有五十三分钟可以花，我就慢慢地、慢慢地朝一眼泉水走去……”{/layer}" id say_ch23_s02_p003
label ch24_s01_p001:
label leaf06_226_1:
    $ book_id, part06, leaf06 = ('ch24_s01_p001', 1, 'leaf06_226_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Nous en étions au huitième jour de ma panne dans le désert,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那是我在沙漠里出故障的第八天。{/layer}" id say_ch24_s01_p001
label leaf06_226_2:
    $ book_id, part06, leaf06 = ('ch24_s01_p001', 2, 'leaf06_226_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et j’avais écouté l’histoire du marchand en buvant la dernière goutte de ma provision d’eau :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我一边听商人的故事，一边喝下了所剩的最后一滴水。{/layer}" id say_leaf06_226_2
label ch24_s01_p002:
label leaf06_227_1:
    $ book_id, part06, leaf06 = ('ch24_s01_p002', 1, 'leaf06_227_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! dis-je au petit prince, ils sont bien jolis, tes souvenirs, mais je n’ai pas encore réparé mon avion,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“唉！”我对小王子说，“你的回忆真美，可我的飞机还没修好，{/layer}" id say_ch24_s01_p002
label leaf06_227_2:
    $ book_id, part06, leaf06 = ('ch24_s01_p002', 2, 'leaf06_227_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}je n’ai plus rien à boire, et je serais heureux, moi aussi, si je pouvais marcher tout doucement vers une fontaine !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我也没水喝了。要是能朝一眼泉水慢慢走去，我也会很高兴的！”{/layer}" id say_leaf06_227_2
label leaf06_227_3:
    $ book_id, part06, leaf06 = ('ch24_s01_p002', 3, 'leaf06_227_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mon ami le renard, me dit-il…\n– Mon petit bonhomme, il ne s’agit plus du renard !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我的朋友狐狸呀……”他对我说。\n“我的小人儿，现在可顾不上狐狸啦！”{/layer}" id say_leaf06_227_3
label leaf06_227_4:
    $ book_id, part06, leaf06 = ('ch24_s01_p002', 4, 'leaf06_227_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Pourquoi ?\n– Parce qu’on va mourir de soif…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“为什么？”\n“因为我们快要渴死了……”{/layer}" id say_leaf06_227_4
label ch24_s01_p003:
label leaf06_228_1:
    $ book_id, part06, leaf06 = ('ch24_s01_p003', 1, 'leaf06_228_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il ne comprit pas mon raisonnement, il me répondit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他没听懂我的道理，回答我说：{/layer}" id say_ch24_s01_p003
label leaf06_228_2:
    $ book_id, part06, leaf06 = ('ch24_s01_p003', 2, 'leaf06_228_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est bien d’avoir eu un ami, même si l’on va mourir. Moi, je suis bien content d’avoir eu un ami renard…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“哪怕就要死了，有过一个朋友也是件好事。我就很高兴，我有过一个狐狸朋友……”{/layer}" id say_leaf06_228_2
label ch24_s01_p004:
label leaf06_229_1:
    $ book_id, part06, leaf06 = ('ch24_s01_p004', 1, 'leaf06_229_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}« Il ne mesure pas le danger, me dis-je. Il n’a jamais ni faim ni soif. Un peu de soleil lui suffit… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“他不知道有多危险，”我想，“他从来不饿，也不渴。有一点儿阳光就够了……”{/layer}" id say_ch24_s01_p004
label leaf06_229_2:
    $ book_id, part06, leaf06 = ('ch24_s01_p004', 2, 'leaf06_229_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais il me regarda et répondit à ma pensée :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是他望着我，回答了我的心思：{/layer}" id say_leaf06_229_2
label ch24_s01_p005:
label leaf06_230_1:
    $ book_id, part06, leaf06 = ('ch24_s01_p005', 1, 'leaf06_230_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’ai soif aussi… cherchons un puits…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我也渴……咱们找口井吧……”{/layer}" id say_ch24_s01_p005
label ch24_s02_p001:
label leaf06_231_1:
    $ book_id, part06, leaf06 = ('ch24_s02_p001', 1, 'leaf06_231_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’eus un geste de lassitude : il est absurde de chercher un puits, au hasard, dans l’immensité du désert.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我疲惫地做了个手势。在茫茫沙漠里，漫无目的地找一口井，真荒唐。{/layer}" id say_ch24_s02_p001
label leaf06_231_2:
    $ book_id, part06, leaf06 = ('ch24_s02_p001', 2, 'leaf06_231_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cependant nous nous mîmes en marche.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是我们还是上路了。{/layer}" id say_leaf06_231_2
label ch24_s02_p002:
label leaf06_232_1:
    $ book_id, part06, leaf06 = ('ch24_s02_p002', 1, 'leaf06_232_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand nous eûmes marché, des heures, en silence, la nuit tomba, et les étoiles commencèrent de s’éclairer.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我们一声不响地走了好几个钟头，夜幕降临，星星开始亮起来。{/layer}" id say_ch24_s02_p002
label leaf06_232_2:
    $ book_id, part06, leaf06 = ('ch24_s02_p002', 2, 'leaf06_232_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je les apercevais comme en rêve, ayant un peu de fièvre, à cause de ma soif. Les mots du petit prince dansaient dans ma mémoire :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我渴得有点发烧，望见那些星星，恍如在梦中。小王子的话在我脑海里跳动：{/layer}" id say_leaf06_232_2
label leaf06_232_3:
    $ book_id, part06, leaf06 = ('ch24_s02_p002', 3, 'leaf06_232_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu as donc soif, toi aussi ? lui demandai-je.\nMais il ne répondit pas à ma question. Il me dit simplement :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这么说，你也渴了？”我问。\n可是他没回答我的问题。只对我说：{/layer}" id say_leaf06_232_3
label leaf06_232_4:
    $ book_id, part06, leaf06 = ('ch24_s02_p002', 4, 'leaf06_232_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– L’eau peut aussi être bonne pour le cœur…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“水对心也有好处呢……”{/layer}" id say_leaf06_232_4
label leaf06_232_5:
    $ book_id, part06, leaf06 = ('ch24_s02_p002', 5, 'leaf06_232_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je ne compris pas sa réponse mais je me tus… Je savais bien qu’il ne fallait pas l’interroger.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我不懂他的回答，却没有作声……我很明白，不该追问他。{/layer}" id say_leaf06_232_5
label leaf06_232_6:
    $ book_id, part06, leaf06 = ('ch24_s02_p002', 6, 'leaf06_232_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il était fatigué. Il s’assit. Je m’assis auprès de lui. Et, après un silence, il dit encore :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他累了，坐了下来。我在他身边坐下。静了一会儿，他又说：{/layer}" id say_leaf06_232_6
label ch24_s02_p003:
label leaf06_233_1:
    $ book_id, part06, leaf06 = ('ch24_s02_p003', 1, 'leaf06_233_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les étoiles sont belles, à cause d’une fleur que l’on ne voit pas…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“星星这么美，是因为有一朵看不见的花……”{/layer}" id say_ch24_s02_p003
label leaf06_233_2:
    $ book_id, part06, leaf06 = ('ch24_s02_p003', 2, 'leaf06_233_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je répondis « bien sûr » et je regardai, sans parler, les plis du sable sous la lune.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我答了声“当然”，就默默望着月光下沙地上的一道道褶皱。{/layer}" id say_leaf06_233_2
label leaf06_233_3:
    $ book_id, part06, leaf06 = ('ch24_s02_p003', 3, 'leaf06_233_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Le désert est beau, ajouta-t-il…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“沙漠很美。”他又说……{/layer}" id say_leaf06_233_3
label leaf06_233_4:
    $ book_id, part06, leaf06 = ('ch24_s02_p003', 4, 'leaf06_233_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et c’était vrai. J’ai toujours aimé le désert. On s’assoit sur une dune de sable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}的确如此。我向来喜欢沙漠。往沙丘上一坐，{/layer}" id say_leaf06_233_4
label leaf06_233_5:
    $ book_id, part06, leaf06 = ('ch24_s02_p003', 5, 'leaf06_233_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}On ne voit rien. On n’entend rien. Et cependant quelque chose rayonne en silence…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}什么也看不见，什么也听不见。可还是有什么东西在静静地发光……{/layer}" id say_leaf06_233_5
label leaf06_233_6:
    $ book_id, part06, leaf06 = ('ch24_s02_p003', 6, 'leaf06_233_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce qui embellit le désert, dit le petit prince, c’est qu’il cache un puits quelque part…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“沙漠之所以美，”小王子说，“是因为它在什么地方藏了一口井……”{/layer}" id say_leaf06_233_6
label ch24_s02_p004:
label leaf06_234_1:
    $ book_id, part06, leaf06 = ('ch24_s02_p004', 1, 'leaf06_234_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je fus surpris de comprendre soudain ce mystérieux rayonnement du sable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我突然明白了沙地上那神秘的光，自己也吃了一惊。{/layer}" id say_ch24_s02_p004
label leaf06_234_2:
    $ book_id, part06, leaf06 = ('ch24_s02_p004', 2, 'leaf06_234_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Lorsque j’étais petit garçon j’habitais une maison ancienne, et la légende racontait qu’un trésor y était enfoui.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小时候，我住在一座老房子里，传说那里埋着一宗宝藏。{/layer}" id say_leaf06_234_2
label leaf06_234_3:
    $ book_id, part06, leaf06 = ('ch24_s02_p004', 3, 'leaf06_234_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Bien sûr, jamais personne n’a su le découvrir, ni peut-être même ne l’a cherché.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}当然，从来没有人能找到它，也许压根儿不曾有人找过。{/layer}" id say_leaf06_234_3
label leaf06_234_4:
    $ book_id, part06, leaf06 = ('ch24_s02_p004', 4, 'leaf06_234_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais il enchantait toute cette maison. Ma maison cachait un secret au fond de son cœur…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可它给整座房子都施了魔法。我的房子，心底藏着一个秘密……{/layer}" id say_leaf06_234_4
label ch24_s02_p005:
label leaf06_235_1:
    $ book_id, part06, leaf06 = ('ch24_s02_p005', 1, 'leaf06_235_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oui, dis-je au petit prince, qu’il s’agisse de la maison, des étoiles ou du désert, ce qui fait leur beauté est invisible !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“是啊，”我对小王子说，“不管是房子、星星还是沙漠，使它们这么美的东西，都是看不见的！”{/layer}" id say_ch24_s02_p005
label leaf06_235_2:
    $ book_id, part06, leaf06 = ('ch24_s02_p005', 2, 'leaf06_235_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je suis content, dit-il, que tu sois d’accord avec mon renard.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你和我的狐狸想的一样，”他说，“我真高兴。”{/layer}" id say_leaf06_235_2
label ch24_s03_p001:
label leaf06_236_1:
    $ book_id, part06, leaf06 = ('ch24_s03_p001', 1, 'leaf06_236_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Comme le petit prince s’endormait, je le pris dans mes bras, et me remis en route. J’étais ému.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子渐渐睡着了，我把他抱在怀里，重新上路。我心里一阵感动。{/layer}" id say_ch24_s03_p001
label leaf06_236_2:
    $ book_id, part06, leaf06 = ('ch24_s03_p001', 2, 'leaf06_236_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il me semblait porter un trésor fragile. Il me semblait même qu’il n’y eût rien de plus fragile sur la Terre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我仿佛捧着一件易碎的珍宝。甚至觉得，地球上再也没有比这更脆弱的东西。{/layer}" id say_leaf06_236_2
label leaf06_236_3:
    $ book_id, part06, leaf06 = ('ch24_s03_p001', 3, 'leaf06_236_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je regardais, à la lumière de la lune, ce front pâle, ces yeux clos, ces mèches de cheveux qui tremblaient au vent,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}月光下，我看着那苍白的额头，紧闭的眼睛，风里微微颤动的一绺绺头发，{/layer}" id say_leaf06_236_3
label leaf06_236_4:
    $ book_id, part06, leaf06 = ('ch24_s03_p001', 4, 'leaf06_236_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et je me disais : « Ce que je vois là n’est qu’une écorce. Le plus important est invisible… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}心想：“我看见的只是一层外壳。最重要的，是看不见的……”{/layer}" id say_leaf06_236_4
label ch24_s03_p002:
label leaf06_237_1:
    $ book_id, part06, leaf06 = ('ch24_s03_p002', 1, 'leaf06_237_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Comme ses lèvres entr’ouvertes ébauchaient un demi-sourire je me dis encore : « Ce qui m’émeut si fort de ce petit prince endormi,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他微张的双唇浮起一丝浅笑，我又想：“这个熟睡的小王子，叫我如此感动的，{/layer}" id say_ch24_s03_p002
label leaf06_237_2:
    $ book_id, part06, leaf06 = ('ch24_s03_p002', 2, 'leaf06_237_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}c’est sa fidélité pour une fleur, c’est l’image d’une rose qui rayonne en lui comme la flamme d’une lampe, même quand il dort… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}是他对一朵花的忠心。是一朵玫瑰的影子，像一盏灯的火苗，连他睡着的时候也在他心里闪着光……”{/layer}" id say_leaf06_237_2
label leaf06_237_3:
    $ book_id, part06, leaf06 = ('ch24_s03_p002', 3, 'leaf06_237_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je le devinai plus fragile encore. Il faut bien protéger les lampes : un coup de vent peut les éteindre…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我又觉得他比我想的更脆弱了。灯得好好护着，一阵风就能把它吹灭……{/layer}" id say_leaf06_237_3
label ch24_s03_p003:
label leaf06_238_1:
    $ book_id, part06, leaf06 = ('ch24_s03_p003', 1, 'leaf06_238_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et, marchant ainsi, je découvris le puits au lever du jour.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就这样走着，天亮时，我发现了那口井。{/layer}" id say_ch24_s03_p003
label ch25_s01_p001:
label leaf06_239_1:
    $ book_id, part06, leaf06 = ('ch25_s01_p001', 1, 'leaf06_239_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les hommes, dit le petit prince, ils s’enfournent dans les rapides, mais ils ne savent plus ce qu’ils cherchent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“人们呀，”小王子说，“把自己塞进快车里，却已经不知道自己在找什么。{/layer}" id say_ch25_s01_p001
label leaf06_239_2:
    $ book_id, part06, leaf06 = ('ch25_s01_p001', 2, 'leaf06_239_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors ils s’agitent et tournent en rond…\nEt il ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是忙忙乱乱，兜着圈子……”\n他又说：{/layer}" id say_leaf06_239_2
label leaf06_239_3:
    $ book_id, part06, leaf06 = ('ch25_s01_p001', 3, 'leaf06_239_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce n’est pas la peine…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“何苦呢……”{/layer}" id say_leaf06_239_3
label leaf06_239_4:
    $ book_id, part06, leaf06 = ('ch25_s01_p001', 4, 'leaf06_239_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le puits que nous avions atteint ne ressemblait pas aux puits sahariens. Les puits sahariens sont de simples trous creusés dans le sable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我们找到的那口井不像撒哈拉的井。撒哈拉的井不过是在沙地里挖的坑。{/layer}" id say_leaf06_239_4
label leaf06_239_5:
    $ book_id, part06, leaf06 = ('ch25_s01_p001', 5, 'leaf06_239_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Celui-là ressemblait à un puits de village. Mais il n’y avait là aucun village, et je croyais rêver.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这一口倒像村子里的井。可那儿并没有村子，我以为自己在做梦。{/layer}" id say_leaf06_239_5
label leaf06_239_6:
    $ book_id, part06, leaf06 = ('ch25_s01_p001', 6, 'leaf06_239_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est étrange, dis-je au petit prince, tout est prêt : la poulie, le seau et la corde…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“真怪，”我对小王子说，“什么都备好了，滑轮、水桶、绳子……”{/layer}" id say_leaf06_239_6
label ch25_s01_p002:
label leaf06_240_1:
    $ book_id, part06, leaf06 = ('ch25_s01_p002', 1, 'leaf06_240_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il rit, toucha la corde, fit jouer la poulie. Et la poulie gémit comme gémit une vieille girouette quand le vent a longtemps dormi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他笑了，碰了碰绳子，转动滑轮。滑轮吱呀呻吟起来，就像风睡了很久以后，一架旧风向标发出的呻吟。{/layer}" id say_ch25_s01_p002
label ch25_s01_p003:
label leaf06_241_1:
    $ book_id, part06, leaf06 = ('ch25_s01_p003', 1, 'leaf06_241_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu entends, dit le petit prince, nous réveillons ce puits et il chante…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“听见了吗？”小王子说，“我们把井叫醒了，它在唱歌呢……”{/layer}" id say_ch25_s01_p003
label ch25_s01_p004:
label leaf06_242_1:
    $ book_id, part06, leaf06 = ('ch25_s01_p004', 1, 'leaf06_242_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je ne voulais pas qu’il fît un effort :\n– Laisse-moi faire, lui dis-je, c’est trop lourd pour toi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我不想让他费力气。\n“让我来吧，”我说，“这对你太重了。”{/layer}" id say_ch25_s01_p004
label leaf06_242_2:
    $ book_id, part06, leaf06 = ('ch25_s01_p004', 2, 'leaf06_242_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Lentement je hissai le seau jusqu’à la margelle. Je l’y installai bien d’aplomb.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我慢慢把水桶提上井栏，稳稳当当地搁好。{/layer}" id say_leaf06_242_2
label leaf06_242_3:
    $ book_id, part06, leaf06 = ('ch25_s01_p004', 3, 'leaf06_242_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Dans mes oreilles durait le chant de la poulie et, dans l’eau qui tremblait encore, je voyais trembler le soleil.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}耳边还响着滑轮的歌声。水还在颤动，我看见太阳也在水中颤动。{/layer}" id say_leaf06_242_3
label ch25_s01_p005:
label leaf06_243_1:
    $ book_id, part06, leaf06 = ('ch25_s01_p005', 1, 'leaf06_243_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’ai soif de cette eau-là, dit le petit prince, donne-moi à boire…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我渴，想喝的就是这样的水，”小王子说，“给我喝吧……”{/layer}" id say_ch25_s01_p005
label leaf06_243_2:
    $ book_id, part06, leaf06 = ('ch25_s01_p005', 2, 'leaf06_243_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je compris ce qu’il avait cherché !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我明白他一直在找什么了！{/layer}" id say_leaf06_243_2
label leaf06_243_3:
    $ book_id, part06, leaf06 = ('ch25_s01_p005', 3, 'leaf06_243_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je soulevai le seau jusqu’à ses lèvres. Il but, les yeux fermés. C’était doux comme une fête.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我把桶举到他唇边。他闭着眼睛喝了起来。像过节一样甜美。{/layer}" id say_leaf06_243_3
label ch25_s01_p006:
label leaf06_244_1:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 1, 'leaf06_244_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cette eau était bien autre chose qu’un aliment. Elle était née de la marche sous les étoiles, du chant de la poulie,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这水远不只是一种养料。它来自星光下的跋涉，来自滑轮的歌声，{/layer}" id say_ch25_s01_p006
label leaf06_244_2:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 2, 'leaf06_244_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}de l’effort de mes bras. Elle était bonne pour le cœur, comme un cadeau.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}来自我双臂使出的力气。它滋润着心田，像一份礼物。{/layer}" id say_leaf06_244_2
label leaf06_244_3:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 3, 'leaf06_244_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Lorsque j’étais petit garçon, la lumière de l’arbre de Noël, la musique de la messe de minuit,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我还是个小男孩的时候，圣诞树上的灯光，午夜弥撒的音乐，{/layer}" id say_leaf06_244_3
label leaf06_244_4:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 4, 'leaf06_244_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}la douceur des sourires faisaient ainsi tout le rayonnement du cadeau de Noël que je recevais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}人们温柔的笑容，也是这样，给我收到的圣诞礼物添上了全部的光彩。{/layer}" id say_leaf06_244_4
label leaf06_244_5:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 5, 'leaf06_244_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les hommes de chez toi, dit le petit prince, cultivent cinq mille roses dans un même jardin…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你家乡的人，”小王子说，“在一座花园里种了五千朵玫瑰……{/layer}" id say_leaf06_244_5
label leaf06_244_6:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 6, 'leaf06_244_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et ils n’y trouvent pas ce qu’ils cherchent…\n– Ils ne le trouvent pas, répondis-je…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}却在里面找不到自己要找的东西……”\n“他们找不到。”我回答……{/layer}" id say_leaf06_244_6
label leaf06_244_7:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 7, 'leaf06_244_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et cependant ce qu’ils cherchent pourrait être trouvé dans une seule rose ou un peu d’eau…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可是，他们要找的东西，在一朵玫瑰或者一点儿水里，就能找到……”{/layer}" id say_leaf06_244_7
label leaf06_244_8:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 8, 'leaf06_244_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr, répondis-je.\nEt le petit prince ajouta :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然。”我回答。\n小王子又说：{/layer}" id say_leaf06_244_8
label leaf06_244_9:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 9, 'leaf06_244_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais les yeux sont aveugles. Il faut chercher avec le cœur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可是眼睛是盲的。得用心去找。”{/layer}" id say_leaf06_244_9
label leaf06_244_10:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 10, 'leaf06_244_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’avais bu. Je respirais bien. Le sable, au lever du jour, est couleur de miel.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我也喝过水了。呼吸舒畅。黎明时分，沙子是蜜糖的颜色。{/layer}" id say_leaf06_244_10
label leaf06_244_11:
    $ book_id, part06, leaf06 = ('ch25_s01_p006', 11, 'leaf06_244_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’étais heureux aussi de cette couleur de miel. Pourquoi fallait-il que j’eusse de la peine…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这蜜糖的颜色也叫我幸福。为什么我偏偏又要难过呢……{/layer}" id say_leaf06_244_11
label ch25_s02_p001:
label leaf06_245_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p001', 1, 'leaf06_245_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Il faut que tu tiennes ta promesse, me dit doucement le petit prince, qui, de nouveau, s’était assis auprès de moi.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你得守信用呀。”小王子又在我身旁坐下，轻声对我说。{/layer}" id say_ch25_s02_p001
label leaf06_245_2:
    $ book_id, part06, leaf06 = ('ch25_s02_p001', 2, 'leaf06_245_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Quelle promesse ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我答应过什么？”{/layer}" id say_leaf06_245_2
label leaf06_245_3:
    $ book_id, part06, leaf06 = ('ch25_s02_p001', 3, 'leaf06_245_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu sais… une muselière pour mon mouton… je suis responsable de cette fleur !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你知道的……给我的羊一个口套……我得对那朵花负责呀！”{/layer}" id say_leaf06_245_3
label ch25_s02_p002:
label leaf06_246_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p002', 1, 'leaf06_246_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je sortis de ma poche mes ébauches de dessin. Le petit prince les aperçut et dit en riant :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我从口袋里掏出几张草图。小王子一眼瞧见，笑着说：{/layer}" id say_ch25_s02_p002
label leaf06_246_2:
    $ book_id, part06, leaf06 = ('ch25_s02_p002', 2, 'leaf06_246_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tes baobabs, ils ressemblent un peu à des choux…\n– Oh !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你的猴面包树，有点儿像卷心菜……”\n“啊！”{/layer}" id say_leaf06_246_2
label leaf06_246_3:
    $ book_id, part06, leaf06 = ('ch25_s02_p002', 3, 'leaf06_246_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Moi qui étais si fier des baobabs !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}亏我还那么得意我画的猴面包树呢！{/layer}" id say_leaf06_246_3
label leaf06_246_4:
    $ book_id, part06, leaf06 = ('ch25_s02_p002', 4, 'leaf06_246_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ton renard… ses oreilles… elles ressemblent un peu à des cornes… et elles sont trop longues !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你的狐狸……它的耳朵……有点儿像犄角……还太长啦！”{/layer}" id say_leaf06_246_4
label leaf06_246_5:
    $ book_id, part06, leaf06 = ('ch25_s02_p002', 5, 'leaf06_246_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il rit encore.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又笑了。{/layer}" id say_leaf06_246_5
label leaf06_246_6:
    $ book_id, part06, leaf06 = ('ch25_s02_p002', 6, 'leaf06_246_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu es injuste, petit bonhomme, je ne savais rien dessiner que les boas fermés et les boas ouverts.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你这话不公平，小人儿，我过去只会画没剖开的蟒蛇和剖开的蟒蛇呀。”{/layer}" id say_leaf06_246_6
label leaf06_246_7:
    $ book_id, part06, leaf06 = ('ch25_s02_p002', 7, 'leaf06_246_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Oh ! ça ira, dit-il, les enfants savent.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“噢！行的，”他说，“孩子们懂。”{/layer}" id say_leaf06_246_7
label ch25_s02_p003:
label leaf06_247_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p003', 1, 'leaf06_247_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je crayonnai donc une muselière. Et j’eus le cœur serré en la lui donnant :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我用铅笔画了一个口套。递给他的时候，我心里一紧。{/layer}" id say_ch25_s02_p003
label leaf06_247_2:
    $ book_id, part06, leaf06 = ('ch25_s02_p003', 2, 'leaf06_247_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu as des projets que j’ignore…\nMais il ne me répondit pas. Il me dit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你有什么打算瞒着我……”\n他没回答，却对我说：{/layer}" id say_leaf06_247_2
label ch25_s02_p004:
label leaf06_248_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p004', 1, 'leaf06_248_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu sais, ma chute sur la Terre… c’en sera demain l’anniversaire…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你知道，我掉到地球上来……明天就整一年了……”{/layer}" id say_ch25_s02_p004
label leaf06_248_2:
    $ book_id, part06, leaf06 = ('ch25_s02_p004', 2, 'leaf06_248_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puis, après un silence il dit encore :\n– J’étais tombé tout près d’ici…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}停了一会儿，他又说：\n“我就落在离这儿很近的地方……”{/layer}" id say_leaf06_248_2
label leaf06_248_3:
    $ book_id, part06, leaf06 = ('ch25_s02_p004', 3, 'leaf06_248_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il rougit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他脸红了。{/layer}" id say_leaf06_248_3
label ch25_s02_p005:
label leaf06_249_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p005', 1, 'leaf06_249_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et de nouveau, sans comprendre pourquoi, j’éprouvai un chagrin bizarre. Cependant une question me vint :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我又感到一种奇怪的悲伤，不明白为什么。不过有个问题浮上了心头：{/layer}" id say_ch25_s02_p005
label leaf06_249_2:
    $ book_id, part06, leaf06 = ('ch25_s02_p005', 2, 'leaf06_249_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Alors ce n’est pas par hasard que, le matin où je t’ai connu, il y a huit jours, tu te promenais comme ça,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这么说，八天前的那个早晨，我认识你的时候，你那样走来走去，原来并非偶然，{/layer}" id say_leaf06_249_2
label leaf06_249_3:
    $ book_id, part06, leaf06 = ('ch25_s02_p005', 3, 'leaf06_249_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}tout seul, à mille milles de toutes les régions habitées ! Tu retournais vers le point de ta chute ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}独自一个人，离所有人烟有一千英里！你是要回到你落下来的地方去？”{/layer}" id say_leaf06_249_3
label leaf06_249_4:
    $ book_id, part06, leaf06 = ('ch25_s02_p005', 4, 'leaf06_249_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince rougit encore.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子的脸又红了。{/layer}" id say_leaf06_249_4
label ch25_s02_p006:
label leaf06_250_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p006', 1, 'leaf06_250_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et j’ajoutai, en hésitant :\n– À cause, peut-être, de l’anniversaire ?…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我迟疑着，又问：\n“也许，是因为快满一年了？……”{/layer}" id say_ch25_s02_p006
label leaf06_250_2:
    $ book_id, part06, leaf06 = ('ch25_s02_p006', 2, 'leaf06_250_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Le petit prince rougit de nouveau. Il ne répondait jamais aux questions, mais, quand on rougit, ça signifie « oui », n’est-ce pas ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}小王子又红了脸。他从来不回答问题，可脸红就等于说“是”，对不对？{/layer}" id say_leaf06_250_2
label leaf06_250_3:
    $ book_id, part06, leaf06 = ('ch25_s02_p006', 3, 'leaf06_250_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! lui dis-je, j’ai peur…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！”我对他说，“我害怕……”{/layer}" id say_leaf06_250_3
label ch25_s02_p007:
label leaf06_251_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p007', 1, 'leaf06_251_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais il me répondit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是他回答我：{/layer}" id say_ch25_s02_p007
label leaf06_251_2:
    $ book_id, part06, leaf06 = ('ch25_s02_p007', 2, 'leaf06_251_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu dois maintenant travailler. Tu dois repartir vers ta machine. Je t’attends ici. Reviens demain soir…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“现在你得去干活儿了。你得回到你的机器那儿去。我在这儿等你。明天傍晚再来……”{/layer}" id say_leaf06_251_2
label ch25_s02_p008:
label leaf06_252_1:
    $ book_id, part06, leaf06 = ('ch25_s02_p008', 1, 'leaf06_252_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais je n’étais pas rassuré. Je me souvenais du renard. On risque de pleurer un peu si l’on s’est laissé apprivoiser…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我还是放不下心。我想起了狐狸。一个人要是让人驯服了，就得冒掉几滴眼泪的风险……{/layer}" id say_ch25_s02_p008
label ch26_s01_p001:
label leaf06_253_1:
    $ book_id, part06, leaf06 = ('ch26_s01_p001', 1, 'leaf06_253_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il y avait, à côté du puits, une ruine de vieux mur de pierre.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}井旁有一段古老的石墙，已经残破了。{/layer}" id say_ch26_s01_p001
label leaf06_253_2:
    $ book_id, part06, leaf06 = ('ch26_s01_p001', 2, 'leaf06_253_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Lorsque je revins de mon travail, le lendemain soir, j’aperçus de loin mon petit prince assis là-haut, les jambes pendantes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}第二天傍晚，我干完活回来，远远就看见我的小王子坐在墙头，两条腿悬在半空。{/layer}" id say_leaf06_253_2
label leaf06_253_3:
    $ book_id, part06, leaf06 = ('ch26_s01_p001', 3, 'leaf06_253_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je l’entendis qui parlait :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我听见他在说话：{/layer}" id say_leaf06_253_3
label leaf06_253_4:
    $ book_id, part06, leaf06 = ('ch26_s01_p001', 4, 'leaf06_253_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu ne t’en souviens donc pas ? disait-il. Ce n’est pas tout à fait ici !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你不记得了吗？”他说，“不完全是这儿呀！”{/layer}" id say_leaf06_253_4
label ch26_s01_p002:
label leaf06_254_1:
    $ book_id, part06, leaf06 = ('ch26_s01_p002', 1, 'leaf06_254_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Une autre voix lui répondit sans doute, puisqu’il répliqua :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}准是有另一个声音回答了他，因为他接着说：{/layer}" id say_ch26_s01_p002
label leaf06_254_2:
    $ book_id, part06, leaf06 = ('ch26_s01_p002', 2, 'leaf06_254_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Si ! Si ! c’est bien le jour, mais ce n’est pas ici l’endroit…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“对！对！日子没错，可地点不在这儿……”{/layer}" id say_leaf06_254_2
label leaf06_254_3:
    $ book_id, part06, leaf06 = ('ch26_s01_p002', 3, 'leaf06_254_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je poursuivis ma marche vers le mur. Je ne voyais ni n’entendais toujours personne. Pourtant le petit prince répliqua de nouveau :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我继续朝石墙走去。还是看不见人，也听不见人声。可是小王子又答话了：{/layer}" id say_leaf06_254_3
label leaf06_254_4:
    $ book_id, part06, leaf06 = ('ch26_s01_p002', 4, 'leaf06_254_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– … Bien sûr. Tu verras où commence ma trace dans le sable. Tu n’as qu’à m’y attendre. J’y serai cette nuit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“……当然。你会看见我在沙地上的足迹是从哪儿起头的。在那儿等我就行。我今晚会去的。”{/layer}" id say_leaf06_254_4
label ch26_s01_p003:
label leaf06_255_1:
    $ book_id, part06, leaf06 = ('ch26_s01_p003', 1, 'leaf06_255_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’étais à vingt mètres du mur et je ne voyais toujours rien.\nLe petit prince dit encore, après un silence :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我离墙只有二十米了，还是什么也看不见。\n静了一会儿，小王子又说：{/layer}" id say_ch26_s01_p003
label ch26_s01_p004:
label leaf06_256_1:
    $ book_id, part06, leaf06 = ('ch26_s01_p004', 1, 'leaf06_256_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu as du bon venin ? Tu es sûr de ne pas me faire souffrir longtemps ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你的毒液管用吗？你有把握不让我疼太久吗？”{/layer}" id say_ch26_s01_p004
label leaf06_256_2:
    $ book_id, part06, leaf06 = ('ch26_s01_p004', 2, 'leaf06_256_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je fis halte, le cœur serré, mais je ne comprenais toujours pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我停了下来，心里揪得紧紧的，可还是不明白。{/layer}" id say_leaf06_256_2
label leaf06_256_3:
    $ book_id, part06, leaf06 = ('ch26_s01_p004', 3, 'leaf06_256_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Maintenant va-t’en, dit-il… je veux redescendre !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“现在你走吧，”他说，“我要下去了！”{/layer}" id say_leaf06_256_3
label ch26_s01_p005:
label leaf06_257_1:
    $ book_id, part06, leaf06 = ('ch26_s01_p005', 1, 'leaf06_257_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors j’abaissai moi-même les yeux vers le pied du mur, et je fis un bond !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这时我也低头朝墙脚望去，吓得跳了起来！{/layer}" id say_ch26_s01_p005
label leaf06_257_2:
    $ book_id, part06, leaf06 = ('ch26_s01_p005', 2, 'leaf06_257_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il était là, dressé vers le petit prince, un de ces serpents jaunes qui vous exécutent en trente secondes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}就在那儿，一条黄蛇朝着小王子直起身子。那种蛇，三十秒就能要你的命。{/layer}" id say_leaf06_257_2
label leaf06_257_3:
    $ book_id, part06, leaf06 = ('ch26_s01_p005', 3, 'leaf06_257_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tout en fouillant ma poche pour en tirer mon revolver, je pris le pas de course, mais, au bruit que je fis,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我一面在口袋里摸索着掏左轮手枪，一面拔腿就跑。可我一出声响，{/layer}" id say_leaf06_257_3
label leaf06_257_4:
    $ book_id, part06, leaf06 = ('ch26_s01_p005', 4, 'leaf06_257_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}le serpent se laissa doucement couler dans le sable, comme un jet d’eau qui meurt,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}蛇就像一道渐渐止息的喷泉，轻轻滑落到沙地上，{/layer}" id say_leaf06_257_4
label leaf06_257_5:
    $ book_id, part06, leaf06 = ('ch26_s01_p005', 5, 'leaf06_257_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et, sans trop se presser, se faufila entre les pierres avec un léger bruit de métal.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}带着一阵细微的金属声，不慌不忙地钻进石缝里去了。{/layer}" id say_leaf06_257_5
label ch26_s01_p006:
label leaf06_258_1:
    $ book_id, part06, leaf06 = ('ch26_s01_p006', 1, 'leaf06_258_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je parvins au mur juste à temps pour y recevoir dans les bras mon petit bonhomme de prince, pâle comme la neige.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我赶到墙边，刚好把我的小王子接在怀里。他的脸像雪一样白。{/layer}" id say_ch26_s01_p006
label leaf06_258_2:
    $ book_id, part06, leaf06 = ('ch26_s01_p006', 2, 'leaf06_258_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Quelle est cette histoire-là ! Tu parles maintenant avec les serpents !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这是怎么回事！你现在竟跟蛇说起话来了！”{/layer}" id say_leaf06_258_2
label leaf06_258_3:
    $ book_id, part06, leaf06 = ('ch26_s01_p006', 3, 'leaf06_258_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’avais défait son éternel cache-nez d’or. Je lui avais mouillé les tempes et l’avais fait boire.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我已经给他解开那条从不离身的金色围巾，沾湿了他的太阳穴，喂他喝了水。{/layer}" id say_leaf06_258_3
label leaf06_258_4:
    $ book_id, part06, leaf06 = ('ch26_s01_p006', 4, 'leaf06_258_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et maintenant je n’osais plus rien lui demander. Il me regarda gravement et m’entoura le cou de ses bras.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这会儿我什么也不敢再问了。他郑重地看着我，伸出双臂搂住我的脖子。{/layer}" id say_leaf06_258_4
label leaf06_258_5:
    $ book_id, part06, leaf06 = ('ch26_s01_p006', 5, 'leaf06_258_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je sentais battre son cœur comme celui d’un oiseau qui meurt, quand on l’a tiré à la carabine. Il me dit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我感到他的心怦怦地跳，像只被猎枪击中、快要死去的小鸟的心。他对我说：{/layer}" id say_leaf06_258_5
label ch26_s02_p001:
label leaf06_259_1:
    $ book_id, part06, leaf06 = ('ch26_s02_p001', 1, 'leaf06_259_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je suis content que tu aies trouvé ce qui manquait à ta machine. Tu vas pouvoir rentrer chez toi…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你弄清楚你的机器出了什么毛病，我真高兴。你可以回家了……”{/layer}" id say_ch26_s02_p001
label leaf06_259_2:
    $ book_id, part06, leaf06 = ('ch26_s02_p001', 2, 'leaf06_259_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Comment sais-tu !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你怎么知道的！”{/layer}" id say_leaf06_259_2
label ch26_s02_p002:
label leaf06_260_1:
    $ book_id, part06, leaf06 = ('ch26_s02_p002', 1, 'leaf06_260_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je venais justement lui annoncer que, contre toute espérance, j’avais réussi mon travail !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我正是来告诉他，本来已经不抱希望，可我竟把活儿干成了！{/layer}" id say_ch26_s02_p002
label leaf06_260_2:
    $ book_id, part06, leaf06 = ('ch26_s02_p002', 2, 'leaf06_260_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il ne répondit rien à ma question, mais il ajouta :\n– Moi aussi, aujourd’hui, je rentre chez moi…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他没回答我的问题，只是又说：\n“我今天也要回家了……”{/layer}" id say_leaf06_260_2
label leaf06_260_3:
    $ book_id, part06, leaf06 = ('ch26_s02_p002', 3, 'leaf06_260_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Puis, mélancolique :\n– C’est bien plus loin… c’est bien plus difficile…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}随后，惆怅地说：\n“远得多……也难得多……”{/layer}" id say_leaf06_260_3
label leaf06_260_4:
    $ book_id, part06, leaf06 = ('ch26_s02_p002', 4, 'leaf06_260_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je sentais bien qu’il se passait quelque chose d’extraordinaire.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我分明感到，有件非同寻常的事正在发生。{/layer}" id say_leaf06_260_4
label leaf06_260_5:
    $ book_id, part06, leaf06 = ('ch26_s02_p002', 5, 'leaf06_260_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Je le serrais dans les bras comme un petit enfant,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我像搂住一个小孩子那样，把他紧紧搂在怀里，{/layer}" id say_leaf06_260_5
label leaf06_260_6:
    $ book_id, part06, leaf06 = ('ch26_s02_p002', 6, 'leaf06_260_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et cependant il me semblait qu’il coulait verticalement dans un abîme sans que je pusse rien pour le retenir…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可我觉得他正直直地往深渊里滑去，我却一点儿办法也没有，怎么也留不住他……{/layer}" id say_leaf06_260_6
label ch26_s02_p003:
label leaf06_261_1:
    $ book_id, part06, leaf06 = ('ch26_s02_p003', 1, 'leaf06_261_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il avait le regard sérieux, perdu très loin :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他的目光认真而悠远，望着很远很远的地方。{/layer}" id say_ch26_s02_p003
label leaf06_261_2:
    $ book_id, part06, leaf06 = ('ch26_s02_p003', 2, 'leaf06_261_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’ai ton mouton. Et j’ai la caisse pour le mouton. Et j’ai la muselière…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我有你给的羊。还有装羊的箱子。还有口套……”{/layer}" id say_leaf06_261_2
label leaf06_261_3:
    $ book_id, part06, leaf06 = ('ch26_s02_p003', 3, 'leaf06_261_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il sourit avec mélancolie.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他惆怅地笑了笑。{/layer}" id say_leaf06_261_3
label leaf06_261_4:
    $ book_id, part06, leaf06 = ('ch26_s02_p003', 4, 'leaf06_261_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}J’attendis longtemps. Je sentais qu’il se réchauffait peu à peu :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我等了很久。感觉到他身上一点一点暖和起来。{/layer}" id say_leaf06_261_4
label leaf06_261_5:
    $ book_id, part06, leaf06 = ('ch26_s02_p003', 5, 'leaf06_261_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Petit bonhomme, tu as eu peur…\nIl avait eu peur, bien sûr ! Mais il rit doucement :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“小人儿，你吓坏了……”\n他当然吓坏了！可他轻轻笑起来：{/layer}" id say_leaf06_261_5
label leaf06_261_6:
    $ book_id, part06, leaf06 = ('ch26_s02_p003', 6, 'leaf06_261_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’aurai bien plus peur ce soir…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“今天晚上我还会怕得多呢……”{/layer}" id say_leaf06_261_6
label leaf06_261_7:
    $ book_id, part06, leaf06 = ('ch26_s02_p003', 7, 'leaf06_261_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}De nouveau je me sentis glacé par le sentiment de l’irréparable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}想到有些事再也无法挽回，我又感到一阵冰凉。{/layer}" id say_leaf06_261_7
label ch26_s02_p004:
label leaf06_262_1:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 1, 'leaf06_262_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et je compris que je ne supportais pas l’idée de ne plus jamais entendre ce rire. C’était pour moi comme une fontaine dans le désert.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我这才明白，我受不了再也听不见这笑声的念头。对我来说，那笑声就像沙漠里的一眼清泉。{/layer}" id say_ch26_s02_p004
label leaf06_262_2:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 2, 'leaf06_262_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Petit bonhomme, je veux encore t’entendre rire…\nMais il me dit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“小人儿，我还想听你笑……”\n他却对我说：{/layer}" id say_leaf06_262_2
label leaf06_262_3:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 3, 'leaf06_262_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Cette nuit, ça fera un an. Mon étoile se trouvera juste au-dessus de l’endroit où je suis tombé l’année dernière…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“到今天夜里，就整一年了。我的星星会正好走到去年我落下来的地方的正上方……”{/layer}" id say_leaf06_262_3
label leaf06_262_4:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 4, 'leaf06_262_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Petit bonhomme, n’est-ce pas que c’est un mauvais rêve cette histoire de serpent et de rendez-vous et d’étoile…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“小人儿，什么蛇呀，约会呀，星星呀，这一切不过是一场噩梦，是不是……”{/layer}" id say_leaf06_262_4
label leaf06_262_5:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 5, 'leaf06_262_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais il ne répondit pas à ma question. Il me dit :\n– Ce qui est important, ça ne se voit pas…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可他没回答我的问题。他对我说：\n“重要的东西，是看不见的……”{/layer}" id say_leaf06_262_5
label leaf06_262_6:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 6, 'leaf06_262_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Bien sûr…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“当然……”{/layer}" id say_leaf06_262_6
label leaf06_262_7:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 7, 'leaf06_262_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est comme pour la fleur. Si tu aimes une fleur qui se trouve dans une étoile, c’est doux, la nuit, de regarder le ciel.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“就像那朵花。要是你爱着一朵长在某颗星星上的花，夜里望着天空，心里就甜甜的。{/layer}" id say_leaf06_262_7
label leaf06_262_8:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 8, 'leaf06_262_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Toutes les étoiles sont fleuries.\n– Bien sûr…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}所有的星星都开满了花。”\n“当然……”{/layer}" id say_leaf06_262_8
label leaf06_262_9:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 9, 'leaf06_262_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est comme pour l’eau. Celle que tu m’as donnée à boire était comme une musique, à cause de la poulie et de la corde…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“也像那水。你给我喝的水，因为那滑轮和绳子，就像音乐一样……{/layer}" id say_leaf06_262_9
label leaf06_262_10:
    $ book_id, part06, leaf06 = ('ch26_s02_p004', 10, 'leaf06_262_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}tu te rappelles… elle était bonne.\n– Bien sûr…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你还记得吗……那水真好喝。”\n“当然……”{/layer}" id say_leaf06_262_10
label ch26_s02_p005:
label leaf06_263_1:
    $ book_id, part06, leaf06 = ('ch26_s02_p005', 1, 'leaf06_263_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu regarderas, la nuit, les étoiles. C’est trop petit chez moi pour que je te montre où se trouve la mienne.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“夜里，你会仰望星星。我家太小了，我没法指给你看我的星星在哪儿。{/layer}" id say_ch26_s02_p005
label leaf06_263_2:
    $ book_id, part06, leaf06 = ('ch26_s02_p005', 2, 'leaf06_263_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est mieux comme ça. Mon étoile, ça sera pour toi une des étoiles.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这样更好。对你来说，我的星星只是群星中的一颗。{/layer}" id say_leaf06_263_2
label leaf06_263_3:
    $ book_id, part06, leaf06 = ('ch26_s02_p005', 3, 'leaf06_263_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors, toutes les étoiles, tu aimeras les regarder… Elles seront toutes tes amies. Et puis je vais te faire un cadeau…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那么，所有的星星，你都会喜欢看……它们都会是你的朋友。还有，我要送你一件礼物……”{/layer}" id say_leaf06_263_3
label ch26_s02_p006:
label leaf06_264_1:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 1, 'leaf06_264_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il rit encore.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又笑了起来。{/layer}" id say_ch26_s02_p006
label leaf06_264_2:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 2, 'leaf06_264_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! petit bonhomme, petit bonhomme j’aime entendre ce rire !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！小人儿，小人儿，我多爱听这笑声！”{/layer}" id say_leaf06_264_2
label leaf06_264_3:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 3, 'leaf06_264_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Justement ce sera mon cadeau… ce sera comme pour l’eau…\n– Que veux-tu dire ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“这恰好就是我要送你的礼物……就跟那水一样……”\n“你是什么意思？”{/layer}" id say_leaf06_264_3
label leaf06_264_4:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 4, 'leaf06_264_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Les gens ont des étoiles qui ne sont pas les mêmes. Pour les uns, qui voyagent, les étoiles sont des guides.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“人们各有各的星星。对那些赶路的人，星星是向导。{/layer}" id say_leaf06_264_4
label leaf06_264_5:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 5, 'leaf06_264_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Pour d’autres elles ne sont rien que de petites lumières. Pour d’autres, qui sont savants, elles sont des problèmes.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}对另一些人，星星不过是一点一点的亮光。对那些做学问的人，星星是难题。{/layer}" id say_leaf06_264_5
label leaf06_264_6:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 6, 'leaf06_264_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Pour mon businessman elles étaient de l’or. Mais toutes ces étoiles-là se taisent. Toi, tu auras des étoiles comme personne n’en a…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}对我那位商人，星星是金子。可是这些星星全都不说话。你呢，你会有谁都不曾有过的星星……”{/layer}" id say_leaf06_264_6
label leaf06_264_7:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 7, 'leaf06_264_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Que veux-tu dire ?{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你是什么意思？”{/layer}" id say_leaf06_264_7
label leaf06_264_8:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 8, 'leaf06_264_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Quand tu regarderas le ciel, la nuit, puisque j’habiterai dans l’une d’elles, puisque je rirai dans l’une d’elles,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“夜里，你抬头看天的时候，因为我住在其中一颗星星上，因为我在其中一颗星星上笑，{/layer}" id say_leaf06_264_8
label leaf06_264_9:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 9, 'leaf06_264_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}alors ce sera pour toi comme si riaient toutes les étoiles. Tu auras, toi, des étoiles qui savent rire !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你就觉得仿佛所有的星星都在笑。你呀，你的星星会笑！”{/layer}" id say_leaf06_264_9
label leaf06_264_10:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 10, 'leaf06_264_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il rit encore.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又笑了起来。{/layer}" id say_leaf06_264_10
label leaf06_264_11:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 11, 'leaf06_264_11')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Et quand tu seras consolé (on se console toujours) tu seras content de m’avoir connu. Tu seras toujours mon ami.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“等你心里好受些了（人总会得到安慰的），你会为认识过我而高兴。你永远是我的朋友。{/layer}" id say_leaf06_264_11
label leaf06_264_12:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 12, 'leaf06_264_12')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tu auras envie de rire avec moi. Et tu ouvriras parfois ta fenêtre, comme ça, pour le plaisir…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你会想跟我一块儿笑。有时候，你会打开窗子，就这么开着，图个快活……{/layer}" id say_leaf06_264_12
label leaf06_264_13:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 13, 'leaf06_264_13')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et tes amis seront bien étonnés de te voir rire en regardant le ciel.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你的朋友们看见你望着天空笑，会十分惊讶。{/layer}" id say_leaf06_264_13
label leaf06_264_14:
    $ book_id, part06, leaf06 = ('ch26_s02_p006', 14, 'leaf06_264_14')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors tu leur diras : « Oui, les étoiles, ça me fait toujours rire ! » Et ils te croiront fou. Je t’aurai joué un bien vilain tour…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你就告诉他们：‘是呀，星星总逗得我想笑！’他们会以为你疯了。我可把你捉弄得够呛……”{/layer}" id say_leaf06_264_14
label ch26_s02_p007:
label leaf06_265_1:
    $ book_id, part06, leaf06 = ('ch26_s02_p007', 1, 'leaf06_265_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il rit encore.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又笑了起来。{/layer}" id say_ch26_s02_p007
label leaf06_265_2:
    $ book_id, part06, leaf06 = ('ch26_s02_p007', 2, 'leaf06_265_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce sera comme si je t’avais donné, au lieu d’étoiles, des tas de petits grelots qui savent rire…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“就好像我送给你的，哪里是星星，分明是一大堆会笑的小铃铛……”{/layer}" id say_leaf06_265_2
label leaf06_265_3:
    $ book_id, part06, leaf06 = ('ch26_s02_p007', 3, 'leaf06_265_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il rit encore. Puis il redevint sérieux :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又笑了。随后又认真起来。{/layer}" id say_leaf06_265_3
label ch26_s03_p001:
label leaf06_266_1:
    $ book_id, part06, leaf06 = ('ch26_s03_p001', 1, 'leaf06_266_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Cette nuit… tu sais… ne viens pas.\n– Je ne te quitterai pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“今晚……你知道……你别来。”\n“我不会离开你。”{/layer}" id say_ch26_s03_p001
label leaf06_266_2:
    $ book_id, part06, leaf06 = ('ch26_s03_p001', 2, 'leaf06_266_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– J’aurai l’air d’avoir mal… j’aurai un peu l’air de mourir. C’est comme ça. Ne viens pas voir ça, ce n’est pas la peine…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我会显得很痛苦……有点儿像要死了。就是这样。别来看这个，何必呢……”{/layer}" id say_leaf06_266_2
label leaf06_266_3:
    $ book_id, part06, leaf06 = ('ch26_s03_p001', 3, 'leaf06_266_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je ne te quitterai pas.\nMais il était soucieux.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我不会离开你。”\n可他还是忧心忡忡。{/layer}" id say_leaf06_266_3
label leaf06_266_4:
    $ book_id, part06, leaf06 = ('ch26_s03_p001', 4, 'leaf06_266_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Je te dis ça… c’est à cause aussi du serpent. Il ne faut pas qu’il te morde…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“我这么说……也是因为那条蛇。可不能让它咬着你……{/layer}" id say_leaf06_266_4
label leaf06_266_5:
    $ book_id, part06, leaf06 = ('ch26_s03_p001', 5, 'leaf06_266_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les serpents, c’est méchant. Ça peut mordre pour le plaisir…\n– Je ne te quitterai pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}蛇很坏。有时候光是为了好玩也会咬人……”\n“我不会离开你。”{/layer}" id say_leaf06_266_5
label leaf06_266_6:
    $ book_id, part06, leaf06 = ('ch26_s03_p001', 6, 'leaf06_266_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais quelque chose le rassura :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}不过有件事让他放下心来：{/layer}" id say_leaf06_266_6
label leaf06_266_7:
    $ book_id, part06, leaf06 = ('ch26_s03_p001', 7, 'leaf06_266_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– C’est vrai qu’ils n’ont plus de venin pour la seconde morsure…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“也是，咬第二口时，它们就没有毒液了……”{/layer}" id say_leaf06_266_7
label ch26_s03_p002:
label leaf06_267_1:
    $ book_id, part06, leaf06 = ('ch26_s03_p002', 1, 'leaf06_267_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Cette nuit-là je ne le vis pas se mettre en route. Il s’était évadé sans bruit.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那天夜里，他什么时候动身的，我没有看见。他悄没声儿地溜走了。{/layer}" id say_ch26_s03_p002
label leaf06_267_2:
    $ book_id, part06, leaf06 = ('ch26_s03_p002', 2, 'leaf06_267_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Quand je réussis à le rejoindre il marchait décidé, d’un pas rapide. Il me dit seulement :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}等我好容易追上他，他正迈着急促的步子，走得很坚决。他只说了句：{/layer}" id say_leaf06_267_2
label leaf06_267_3:
    $ book_id, part06, leaf06 = ('ch26_s03_p002', 3, 'leaf06_267_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ah ! tu es là…\nEt il me prit par la main. Mais il se tourmenta encore :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“啊！你在这儿……”\n他握住了我的手。可他又不安起来：{/layer}" id say_leaf06_267_3
label ch26_s03_p003:
label leaf06_268_1:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 1, 'leaf06_268_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu as eu tort. Tu auras de la peine. J’aurai l’air d’être mort et ce ne sera pas vrai…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你不该来。你会难过的。我会像是死了，可那不是真的……”{/layer}" id say_ch26_s03_p003
label leaf06_268_2:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 2, 'leaf06_268_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Moi je me taisais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我没有作声。{/layer}" id say_leaf06_268_2
label leaf06_268_3:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 3, 'leaf06_268_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu comprends. C’est trop loin. Je ne peux pas emporter ce corps-là. C’est trop lourd.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你明白，路太远了。我没法把这副身子带走。太重了。”{/layer}" id say_leaf06_268_3
label leaf06_268_4:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 4, 'leaf06_268_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Moi je me taisais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我没有作声。{/layer}" id say_leaf06_268_4
label leaf06_268_5:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 5, 'leaf06_268_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Mais ce sera comme une vieille écorce abandonnée. Ce n’est pas triste les vieilles écorces…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“可这就像扔下了一层旧树皮。旧树皮有什么可伤心的呢……”{/layer}" id say_leaf06_268_5
label leaf06_268_6:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 6, 'leaf06_268_6')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Moi je me taisais.\nIl se découragea un peu. Mais il fit encore un effort :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我没有作声。\n他有点儿泄气了。可还是又努了一把力：{/layer}" id say_leaf06_268_6
label leaf06_268_7:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 7, 'leaf06_268_7')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce sera gentil, tu sais. Moi aussi je regarderai les étoiles.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你知道，那会很好的。我也会看星星。{/layer}" id say_leaf06_268_7
label leaf06_268_8:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 8, 'leaf06_268_8')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Toutes les étoiles seront des puits avec une poulie rouillée. Toutes les étoiles me verseront à boire…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}每颗星星都会是一口井，带着一个生锈的滑轮。每颗星星都会倒水给我喝……”{/layer}" id say_leaf06_268_8
label leaf06_268_9:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 9, 'leaf06_268_9')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Moi je me taisais.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我没有作声。{/layer}" id say_leaf06_268_9
label leaf06_268_10:
    $ book_id, part06, leaf06 = ('ch26_s03_p003', 10, 'leaf06_268_10')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Ce sera tellement amusant ! Tu auras cinq cents millions de grelots, j’aurai cinq cents millions de fontaines…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“那多有趣啊！你会有五亿只铃铛，我会有五亿眼清泉……”{/layer}" id say_leaf06_268_10
label ch26_s03_p004:
label leaf06_269_1:
    $ book_id, part06, leaf06 = ('ch26_s03_p004', 1, 'leaf06_269_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il se tut aussi, parce qu’il pleurait…\n– C’est là. Laisse-moi faire un pas tout seul.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他也不说话了，因为他哭了……\n“就是这儿。让我自己走一步吧。”{/layer}" id say_ch26_s03_p004
label leaf06_269_2:
    $ book_id, part06, leaf06 = ('ch26_s03_p004', 2, 'leaf06_269_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et il s’assit parce qu’il avait peur.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他坐了下来，因为他害怕。{/layer}" id say_leaf06_269_2
label ch26_s03_p005:
label leaf06_270_1:
    $ book_id, part06, leaf06 = ('ch26_s03_p005', 1, 'leaf06_270_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il dit encore :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又说：{/layer}" id say_ch26_s03_p005
label leaf06_270_2:
    $ book_id, part06, leaf06 = ('ch26_s03_p005', 2, 'leaf06_270_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Tu sais… ma fleur… j’en suis responsable ! Et elle est tellement faible !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“你知道……我的花……我得对她负责呀！她那么弱小！{/layer}" id say_leaf06_270_2
label leaf06_270_3:
    $ book_id, part06, leaf06 = ('ch26_s03_p005', 3, 'leaf06_270_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et elle est tellement naïve. Elle a quatre épines de rien du tout pour la protéger contre le monde…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}她又那么天真。她只有四根微不足道的刺，护着她抵御整个世界……”{/layer}" id say_leaf06_270_3
label leaf06_270_4:
    $ book_id, part06, leaf06 = ('ch26_s03_p005', 4, 'leaf06_270_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Moi je m’assis parce que je ne pouvais plus me tenir debout. Il dit :{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我也坐了下来，因为我已经站不住了。他说：{/layer}" id say_leaf06_270_4
label leaf06_270_5:
    $ book_id, part06, leaf06 = ('ch26_s03_p005', 5, 'leaf06_270_5')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}– Voilà… C’est tout…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}“好了……就这些了……”{/layer}" id say_leaf06_270_5
label ch26_s03_p006:
label leaf06_271_1:
    $ book_id, part06, leaf06 = ('ch26_s03_p006', 1, 'leaf06_271_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il hésita encore un peu, puis il se releva. Il fit un pas. Moi je ne pouvais pas bouger.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他又迟疑了片刻，随后站了起来。他迈了一步。我一动也不能动。{/layer}" id say_ch26_s03_p006
label leaf06_271_2:
    $ book_id, part06, leaf06 = ('ch26_s03_p006', 2, 'leaf06_271_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il n’y eut rien qu’un éclair jaune près de sa cheville. Il demeura un instant immobile. Il ne cria pas.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}只有一道黄光在他脚踝旁一闪。他一动不动地站了一会儿。他没有叫喊。{/layer}" id say_leaf06_271_2
label ch26_s03_p007:
label leaf06_272_1:
    $ book_id, part06, leaf06 = ('ch26_s03_p007', 1, 'leaf06_272_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il tomba doucement comme tombe un arbre. Ça ne fit même pas de bruit, à cause du sable.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}他轻轻地倒下了，就像一棵树倒下。因为有沙子，连一点声响也没有。{/layer}" id say_ch26_s03_p007
label ch27_s01_p001:
label leaf06_273_1:
    $ book_id, part06, leaf06 = ('ch27_s01_p001', 1, 'leaf06_273_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et maintenant, bien sûr, ça fait six ans déjà… Je n’ai jamais encore raconté cette histoire.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}如今，算起来自然已经六年了……这个故事，我还从来没有讲过。{/layer}" id say_ch27_s01_p001
label leaf06_273_2:
    $ book_id, part06, leaf06 = ('ch27_s01_p001', 2, 'leaf06_273_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Les camarades qui m’ont revu ont été bien contents de me revoir vivant. J’étais triste mais je leur disais : « C’est la fatigue… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}重逢的伙伴们看见我活着回来，都高兴极了。我很悲伤，却对他们说：“是累了……”{/layer}" id say_leaf06_273_2
label ch27_s01_p002:
label leaf06_274_1:
    $ book_id, part06, leaf06 = ('ch27_s01_p002', 1, 'leaf06_274_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Maintenant je me suis un peu consolé. C’est-à-dire… pas tout à fait.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}如今我多少得到了一点安慰。也就是说……还没有完全得到安慰。{/layer}" id say_ch27_s01_p002
label leaf06_274_2:
    $ book_id, part06, leaf06 = ('ch27_s01_p002', 2, 'leaf06_274_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais je sais bien qu’il est revenu à sa planète, car, au lever du jour, je n’ai pas retrouvé son corps.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可我知道，他的确回到了自己的星球，因为天亮时，我没能找到他的身体。{/layer}" id say_leaf06_274_2
label ch27_s01_p003:
label leaf06_275_1:
    $ book_id, part06, leaf06 = ('ch27_s01_p003', 1, 'leaf06_275_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ce n’était pas un corps tellement lourd… Et j’aime la nuit écouter les étoiles. C’est comme cinq cent millions de grelots…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}那副身子并没有那么重……我喜欢在夜里听星星。就像五亿只小铃铛……{/layer}" id say_ch27_s01_p003
label ch27_s01_p004:
label leaf06_276_1:
    $ book_id, part06, leaf06 = ('ch27_s01_p004', 1, 'leaf06_276_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Mais voilà qu’il se passe quelque chose d’extraordinaire. La muselière que j’ai dessinée pour le petit prince,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是这会儿，却出了件了不得的事。我给小王子画的那个口套，{/layer}" id say_ch27_s01_p004
label leaf06_276_2:
    $ book_id, part06, leaf06 = ('ch27_s01_p004', 2, 'leaf06_276_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}j’ai oublié d’y ajouter la courroie de cuir ! Il n’aura jamais pu l’attacher au mouton.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}我忘了添上皮带！他一定一直没法把口套给羊系上。{/layer}" id say_leaf06_276_2
label leaf06_276_3:
    $ book_id, part06, leaf06 = ('ch27_s01_p004', 3, 'leaf06_276_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors je me demande : « Que s’est-il passé sur sa planète ? Peut-être bien que le mouton a mangé la fleur… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是我问自己：“他的星球上出什么事了呢？说不定羊已经把花吃了……”{/layer}" id say_leaf06_276_3
label ch27_s02_p001:
label leaf06_277_1:
    $ book_id, part06, leaf06 = ('ch27_s02_p001', 1, 'leaf06_277_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tantôt je me dis : « Sûrement non ! Le petit prince enferme sa fleur toutes les nuits sous son globe de verre,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有时候我想：“肯定没有！小王子每晚都把花儿护在玻璃罩底下，{/layer}" id say_ch27_s02_p001
label leaf06_277_2:
    $ book_id, part06, leaf06 = ('ch27_s02_p001', 2, 'leaf06_277_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}et il surveille bien son mouton… » Alors je suis heureux. Et toutes les étoiles rient doucement.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}又把他的羊看得好好的……”这时我就很幸福。所有的星星都轻轻地笑。{/layer}" id say_leaf06_277_2
label ch27_s02_p002:
label leaf06_278_1:
    $ book_id, part06, leaf06 = ('ch27_s02_p002', 1, 'leaf06_278_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Tantôt je me dis : « On est distrait une fois ou l’autre, et ça suffit !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有时候我又想：“谁都会有一两回走神的时候，一回就够了！{/layer}" id say_ch27_s02_p002
label leaf06_278_2:
    $ book_id, part06, leaf06 = ('ch27_s02_p002', 2, 'leaf06_278_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Il a oublié, un soir, le globe de verre, ou bien le mouton est sorti sans bruit pendant la nuit… »{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}有天晚上他忘了玻璃罩，或者羊在夜里一声不响地溜了出来……”{/layer}" id say_leaf06_278_2
label leaf06_278_3:
    $ book_id, part06, leaf06 = ('ch27_s02_p002', 3, 'leaf06_278_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Alors les grelots se changent tous en larmes !…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}于是，所有的铃铛都变成了眼泪！……{/layer}" id say_leaf06_278_3
label ch27_s02_p003:
label leaf06_279_1:
    $ book_id, part06, leaf06 = ('ch27_s02_p003', 1, 'leaf06_279_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}C’est là un bien grand mystère. Pour vous qui aimez aussi le petit prince, comme pour moi,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这真是个天大的谜。你们也爱小王子，对你们来说，就像对我一样，{/layer}" id say_ch27_s02_p003
label leaf06_279_2:
    $ book_id, part06, leaf06 = ('ch27_s02_p003', 2, 'leaf06_279_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}rien de l’univers n’est semblable si quelque part, on ne sait où, un mouton que nous ne connaissons pas a, oui ou non, mangé une rose…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}在不知什么地方，一只我们不认识的羊，到底吃没吃一朵玫瑰，会让整个宇宙都变得不一样……{/layer}" id say_leaf06_279_2
label leaf06_279_3:
    $ book_id, part06, leaf06 = ('ch27_s02_p003', 3, 'leaf06_279_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Regardez le ciel. Demandez-vous : le mouton oui ou non a-t-il mangé la fleur ? Et vous verrez comme tout change…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}看看天空吧。问问自己，羊到底吃没吃那朵花？你们就会看见，一切都变得多么不同……{/layer}" id say_leaf06_279_3
label leaf06_279_4:
    $ book_id, part06, leaf06 = ('ch27_s02_p003', 4, 'leaf06_279_4')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et aucune grande personne ne comprendra jamais que ça a tellement d’importance !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}永远不会有一个大人明白，这件事竟有这么重要！{/layer}" id say_leaf06_279_4
label ch27_s02_p004:
label leaf06_280_1:
    $ book_id, part06, leaf06 = ('ch27_s02_p004', 1, 'leaf06_280_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Ça c’est, pour moi, le plus beau et le plus triste paysage du monde. C’est le même paysage que celui de la page précédente,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}对我来说，这是世界上最美、也最悲伤的风景。跟前一页画的是同一处，{/layer}" id say_ch27_s02_p004
label leaf06_280_2:
    $ book_id, part06, leaf06 = ('ch27_s02_p004', 2, 'leaf06_280_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}mais je l’ai dessiné une fois encore pour bien vous le montrer. C’est ici que le petit prince a apparu sur terre, puis disparu.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}可是为了让你们好好看清楚，我又画了一遍。小王子就在这里出现在地球上，随后又消失了。{/layer}" id say_leaf06_280_2
label ch27_s02_p005:
label leaf06_281_1:
    $ book_id, part06, leaf06 = ('ch27_s02_p005', 1, 'leaf06_281_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Regardez attentivement ce paysage afin d’être sûrs de le reconnaître, si vous voyagez un jour en Afrique, dans le désert.{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}请仔细看看这片风景，好让你们有一天到非洲沙漠旅行时，一定能认出它来。{/layer}" id say_ch27_s02_p005
label leaf06_281_2:
    $ book_id, part06, leaf06 = ('ch27_s02_p005', 2, 'leaf06_281_2')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Et, s’il vous arrive de passer par là, je vous en supplie, ne vous pressez pas, attendez un peu juste sous l’étoile !{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}要是你们碰巧经过那里，我求求你们，别急着走，就在星星底下等一等！{/layer}" id say_leaf06_281_2
label leaf06_281_3:
    $ book_id, part06, leaf06 = ('ch27_s02_p005', 3, 'leaf06_281_3')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}Si alors un enfant vient à vous, s’il rit, s’il a des cheveux d’or, s’il ne répond pas quand on l’interroge,{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}这时，倘若有个孩子朝你们走来，倘若他笑，倘若他有一头金发，倘若别人问他话他不回答，{/layer}" id say_leaf06_281_3
label ch27_s02_p006:
label leaf06_282_1:
    $ book_id, part06, leaf06 = ('ch27_s02_p006', 1, 'leaf06_282_1')
    "{layer=fr}{font=DejaVuSans.ttf}{size=26}vous devinerez bien qui il est. Alors soyez gentils ! Ne me laissez pas tellement triste : écrivez-moi vite qu’il est revenu…{/size}{/font}{/layer}{layer=both}\n{size=10} {/size}\n{/layer}{layer=zh}你们一定猜得出他是谁。那么就请你们行行好！别让我这么伤心，快写信告诉我，他回来了……{/layer}" id say_ch27_s02_p006
    jump book_end
