"""商品画面の写真を作り直す時だけ使う(手元専用)。元はアプリの実画面。python3 tools_img.py"""
import os
from PIL import Image
H=os.path.expanduser('~'); O=os.path.dirname(os.path.abspath(__file__))+'/img/'
SETS={'c':(H+'/ccna-app/store-assets/raw_130/',['01_home','05_quiz','06_drill','02_v20ch','04_read']),'d':(H+'/denkolife-app/shots/',['06_defect','05_wiring','07_step','04_study'])}
for k,(d,fs) in SETS.items():
    ims=[]
    for i,f in enumerate(fs,1):
        im=Image.open(d+f+'.png').convert('RGB'); im=im.resize((780,round(im.height*780/im.width)),Image.LANCZOS).crop((0,0,780,1690)); im.save(f'{O}{k}{i}.webp',quality=86,method=6); ims.append(im)
    og=Image.new('RGB',(1200,630),'#e4e4e2')
    for i,im in enumerate(ims[:3]): t=im.resize((340,737),Image.LANCZOS); og.paste(t.crop((0,0,340,590)),(60+i*370,40))
    og.save(O+{'c':'og.jpg','d':'og_denko.jpg'}[k],quality=88)

# 電工ページの先頭の図: アプリの欠陥さがし D01 を切り抜き、出ている心線の長さを赤で示す(判断基準 6-2ロ)
from PIL import Image as _I, ImageDraw as _D, ImageFont as _F
import os as _o
_g = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "img")
_m = _I.open(f"{_g}/d1.webp").convert("RGB").crop((34, 450, 746, 956)).resize((1068, 759), _I.LANCZOS)
_m.save(f"{_g}/d1_q.webp", quality=90)  # 印の無い問題の図
_m = _m.crop((0, 0, 1068, 420)); _d = _D.Draw(_m); _r = (190, 24, 18)
_d.rectangle((740, 60, 990, 140), fill=_m.getpixel((60, 60)))
_y0, _y1, _x = 63, 212, 430
for _y in (_y0, _y1): _d.line((_x - 28, _y, 505, _y), fill=_r, width=4)
_d.line((_x, _y0, _x, _y1), fill=_r, width=5)
_d.text((_x - 40, (_y0 + _y1) // 2), "5mm以上", font=_F.truetype("/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc", 52), fill=_r, anchor="rm")
_m.save(f"{_g}/d1_5mm.webp", quality=90)
