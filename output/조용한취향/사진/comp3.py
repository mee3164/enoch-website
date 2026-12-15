import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops, ImageStat
U='/root/.claude/uploads/52fc1c4f-3cd8-5e6d-9aa6-4d377c4b8f66/'
S=sys.argv[1]
exec(open(S+'/comp.py').read().split('# 1) rectify')[0].split("S=sys.argv[1]")[1])
rect=Image.open(S+'/daw_rect.png').convert('RGB')
memo=Image.open(S+'/memo.png').convert('RGB')
orig=Image.open(U+'bbcb5e1f-image.jpg').convert('RGB')
base=orig.copy()
def tone(img, black, white, gamma=1.0):
    return Image.merge('RGB',[ch.point(lambda v,b=black[i],w=white[i]: int(b+(w-b)*((v/255)**gamma))) for i,ch in enumerate(img.split())])
def place(img,quad,black,white,occ=None,blur=1.0,illum=0.0,bloom=0.18,top_glare=0.0):
    w,h=img.size
    img=tone(img,black,white,1.08)
    # 원래 화면의 밝기 얼룩(위치별 밝기)을 아주 넓게 흐려서 곱함
    if illum:
        src=orig.transform((w,h),Image.PERSPECTIVE,coeffs([(0,0),(w,0),(w,h),(0,h)],quad),Image.BILINEAR).convert('L').filter(ImageFilter.GaussianBlur(w/12))
        mean=ImageStat.Stat(src).mean[0]
        g=src.point(lambda v: int(max(0,min(255, 255*(1-illum+illum*v/mean)/1.15))))
        img=ImageChops.multiply(img,Image.merge('RGB',[g]*3))
        img=ImageEnhance.Brightness(img).enhance(1.12)
    if top_glare:
        gl=Image.linear_gradient('L').resize((w,h)).point(lambda v:int((255-v)*top_glare))
        img=ImageChops.screen(img,Image.merge('RGB',[gl]*3))
    warped=img.transform(base.size,Image.PERSPECTIVE,coeffs(quad,[(0,0),(w,0),(w,h),(0,h)]),Image.BICUBIC)
    warped=warped.filter(ImageFilter.GaussianBlur(blur))
    n=Image.effect_noise(base.size,40); warped=Image.blend(warped,Image.merge('RGB',[n]*3),0.03)
    m=Image.new('L',base.size,0); d=ImageDraw.Draw(m); d.polygon(quad,fill=255)
    cut=Image.new('L',base.size,0); dc=ImageDraw.Draw(cut)
    for poly in (occ or []): dc.polygon(poly,fill=255)
    m=ImageChops.subtract(m,cut).filter(ImageFilter.GaussianBlur(1.4))
    base.paste(warped,(0,0),m)
    # 화면 빛이 베젤 쪽으로 번지는 효과 (bloom)
    glow=Image.new('RGB',base.size,(0,0,0)); glow.paste(warped,(0,0),m)
    glow=glow.filter(ImageFilter.GaussianBlur(9))
    gm=ImageChops.subtract(Image.new('L',base.size,255),cut).filter(ImageFilter.GaussianBlur(2))
    sc=ImageChops.screen(base,ImageEnhance.Brightness(glow).enhance(bloom*2))
    base.paste(Image.composite(sc,base,gm),(0,0))
mon=[(200,809),(1144,802),(1144,1328),(200,1332)]
occ=[[(0,1104),(673,1104),(673,1700),(0,1700)],[(1058,1268),(1160,1258),(1160,1345),(1046,1345)]]
place(rect,mon,black=(16,19,28),white=(158,198,240),occ=occ,blur=1.15,illum=0.3,bloom=0.16,top_glare=0.08)
lap=[(49,1139),(645,1141),(643,1500),(43,1502)]
place(memo,lap,black=(14,16,22),white=(108,138,180),blur=1.0,illum=0.0,bloom=0.12,top_glare=0.06)
base.save(S+'/out3.jpg',quality=93)
base.crop((0,700,1449,1700)).resize((1087,750)).save(S+'/out3_crop.png')
base.crop((120,760,760,1260)).save(S+'/out3_zoom.png')
