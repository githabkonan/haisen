"""商品画面の写真を作り直す時だけ使う(手元専用)。元はアプリの実画面。python3 tools_img.py"""
import os
from PIL import Image
H=os.path.expanduser('~'); O=os.path.dirname(os.path.abspath(__file__))+'/img/'
C=H+'/ccna-app/store-assets/raw_130/'; D=H+'/denkolife-app/shots/'; S=H+'/denkolife-app/store-assets/screenshots/'
def put(src,out,box=None,w=1000):
    im=Image.open(src).convert('RGB')
    if box: im=im.crop(box)
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); im.save(O+out,quality=86,method=6); print(out,im.size,os.path.getsize(O+out)//1024,'KB')
put(C+'01_home.png','c_home.webp',w=780); put(C+'05_quiz.png','c_quiz.webp',w=780)
put(C+'02_v20ch.png','c1.webp',(0,385,1320,1850)); put(C+'05_quiz.png','c2.webp',(0,1035,1320,2290))
put(C+'06_drill.png','c3.webp',(0,385,1320,1915)); put(C+'04_read.png','c4.webp',(0,858,1320,1990)); put(C+'07_search.png','c5.webp',(0,380,1320,1790))
put(D+'02_home.png','d_home.webp',w=780); put(D+'05_wiring.png','d_wiring.webp',w=780)
# 電工の元画像は幅1206
put(D+'05_wiring.png','d1.webp',(0,355,1206,1826)); put(S+'03.png','d2.webp',(150,820,1170,2345)); put(D+'04_study.png','d3.webp',(0,355,1206,1150)); put(D+'07_step.png','d4.webp',(0,365,1206,2365))
