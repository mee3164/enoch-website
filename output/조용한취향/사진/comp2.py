import sys, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
U='/root/.claude/uploads/52fc1c4f-3cd8-5e6d-9aa6-4d377c4b8f66/'
S=sys.argv[1]
exec(open(S+'/comp.py').read().split('# 1) rectify')[0].split("S=sys.argv[1]")[1])  # solve, coeffs
rect=Image.open(S+'/daw_rect.png').convert('RGB')
memo=Image.open(S+'/memo.png').convert('RGB')
base=Image.open(U+'bbcb5e1f-image.jpg').convert('RGB')
def tone(img, black, white):
    # 화면을 사진 속 화면의 색 · 밝기 범위로 맞춤 (흰색 = 원래 화면의 흰색, 검정 = 화면이 꺼진 검정)
    chans=[]
    for i,ch in enumerate(img.split()):
        b,w=black[i],white[i]
        chans.append(ch.point(lambda v,b=b,w=w: int(b+(w-b)*((v/255)**1.05))))
    return Image.merge('RGB',chans)
def vignette(size, strength=0.12):
    w,h=size; m=Image.new('L',(w,h),255); d=ImageDraw.Draw(m)
    m=Image.radial_gradient('L').resize((w,h)); m=m.point(lambda v:int(255-v*strength))
    return m
def place(img,quad,black,white,occ=None,blur=1.1,grain=5):
    w,h=img.size
    img=tone(img,black,white)
    v=vignette(img.size,0.10).convert('RGB'); img=ImageChops.multiply(img,v)
    # 화면 안쪽 가장자리에 아주 옅은 그림자 (베젤)
    e=Image.new('L',img.size,255); d=ImageDraw.Draw(e); d.rectangle([0,0,w-1,h-1],outline=150,width=max(3,w//250)); e=e.filter(ImageFilter.GaussianBlur(w/300))
    img=ImageChops.multiply(img,e.convert('RGB'))
    warped=img.transform(base.size,Image.PERSPECTIVE,coeffs(quad,[(0,0),(w,0),(w,h),(0,h)]),Image.BICUBIC)
    warped=warped.filter(ImageFilter.GaussianBlur(blur))
    # 카메라 노이즈
    rnd=random.Random(7); n=Image.effect_noise(base.size,grain*6).point(lambda v:v)
    warped=ImageChops.add(warped,Image.merge('RGB',[n,n,n]),scale=1.0,offset=-128) if False else Image.blend(warped,Image.merge('RGB',[n]*3),0.025)
    m=Image.new('L',base.size,0); dd=ImageDraw.Draw(m); dd.polygon(quad,fill=255)
    for poly in (occ or []): dd.polygon(poly,fill=0)
    m=m.filter(ImageFilter.GaussianBlur(1.0))
    base.paste(warped,(0,0),m)
mon=[(199,808),(1145,801),(1145,1329),(199,1333)]
occ=[[(0,1104),(673,1104),(673,1700),(0,1700)],[(1058,1268),(1160,1258),(1160,1345),(1046,1345)]]
place(rect,mon,black=(14,16,24),white=(150,192,236),occ=occ,blur=1.2)
lap=[(48,1138),(646,1140),(644,1501),(42,1503)]
place(memo,lap,black=(12,14,20),white=(104,134,176),blur=1.0)
base.save(S+'/out2.jpg',quality=93)
base.crop((0,700,1449,1700)).resize((1087,750)).save(S+'/out2_crop.png')
g=base.convert('L').convert('RGB'); g=ImageEnhance.Contrast(g).enhance(1.05); g.save(S+'/out2_bw.jpg',quality=93)
g.crop((0,700,1449,1700)).resize((1087,750)).save(S+'/out2_bw_crop.png')
