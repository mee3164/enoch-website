import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
U='/root/.claude/uploads/52fc1c4f-3cd8-5e6d-9aa6-4d377c4b8f66/'
S=sys.argv[1]
def solve(A,b):
    n=len(b); M=[r[:]+[b[i]] for i,r in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
        for r in range(n):
            if r!=c:
                f=M[r][c]/M[c][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [M[i][n]/M[i][i] for i in range(n)]
def coeffs(dst,src):
    # PIL PERSPECTIVE: maps output(dst) pixel -> input(src)
    A=[];b=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); b.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]); b.append(v)
    return solve(A,b)
# 1) rectify the DAW screen from photo 2
daw=Image.open(U+'46fe4054-image.jpg').convert('RGB')
W,H=1600,1000
src=[(40,59),(734,131),(637,572),(26,435)]
rect=daw.transform((W,H),Image.PERSPECTIVE,coeffs([(0,0),(W,0),(W,H),(0,H)],src),Image.BICUBIC)
rect=ImageEnhance.Contrast(rect).enhance(1.08)
rect.save(S+'/daw_rect.png')
memo=Image.open(S+'/memo.png').convert('RGB')
base=Image.open(U+'bbcb5e1f-image.jpg').convert('RGB')
def place(img,quad,mask_extra=None,bright=1.0):
    w,h=img.size
    warped=img.transform(base.size,Image.PERSPECTIVE,coeffs(quad,[(0,0),(w,0),(w,h),(0,h)]),Image.BICUBIC)
    warped=ImageEnhance.Brightness(warped).enhance(bright).filter(ImageFilter.GaussianBlur(0.6))
    m=Image.new('L',base.size,0); d=ImageDraw.Draw(m); d.polygon(quad,fill=255)
    if mask_extra:
        for poly in mask_extra: d.polygon(poly,fill=0)
    m=m.filter(ImageFilter.GaussianBlur(0.8))
    base.paste(warped,(0,0),m)
mon=[(199,808),(1145,801),(1145,1329),(199,1333)]
occ=[[(0,1104),(673,1104),(673,1700),(0,1700)],          # laptop in front
     [(1058,1268),(1160,1258),(1160,1345),(1046,1345)]]  # tablet in front
place(rect,mon,occ,bright=0.97)
lap=[(48,1138),(646,1140),(644,1501),(42,1503)]
place(memo,lap,bright=0.93)
base.save(S+'/out.jpg',quality=95)
base.crop((0,700,1449,1700)).resize((1087,750)).save(S+'/out_crop.png')
