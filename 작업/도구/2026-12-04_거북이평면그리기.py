# 평면적이고 단순한 거북이 그림자 (2장 걷기)
import sys
from PIL import Image, ImageDraw
def frame(phase,H,col=(10,10,12)):
    W0,H0=60,30; k=16
    im=Image.new('L',(W0*k,H0*k),0); d=ImageDraw.Draw(im)
    P=lambda pts:[(x*k,y*k) for x,y in pts]
    s=2 if phase==0 else -2
    d.pieslice(P([(4,2),(44,42)]),180,360,fill=255)          # 반원 등껍질
    d.rectangle(P([(4,21),(44,24)]),fill=255)                 # 배
    d.ellipse(P([(42,10),(56,22)]),fill=255)                  # 둥근 머리
    d.rectangle(P([(40,16),(46,22)]),fill=255)                # 목
    d.polygon(P([(4,20),(0,24),(5,24)]),fill=255)             # 꼬리
    for bx in (12+s,32-s):                                    # 발 2개
        d.rectangle(P([(bx-3,23),(bx+3,29)]),fill=255)
    a=im.resize((W0*H//H0,H),Image.LANCZOS)
    o=Image.new('RGBA',a.size,col+(255,)); o.putalpha(a); return o
if __name__=='__main__':
    out,pre,H=sys.argv[1],sys.argv[2],int(sys.argv[3])
    for i in range(2): frame(i,H).save(f'{out}/{pre}{i+1}.png')
