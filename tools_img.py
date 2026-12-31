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
