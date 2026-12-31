# 기존 로고 원본(logo-original.png)에서 홈페이지용 로고와 아이콘 만들기
from PIL import Image; import numpy as np, pathlib
H=pathlib.Path(__file__).parent; o=Image.open(H/'logo-original.png').convert('RGBA'); o=o.crop(o.getbbox())
def save(im,n,w): im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(H/'img'/n,optimize=True)
save(o,'logo.png',760)
a=np.array(o); rgb=a[...,:3].astype(int); a[...,:3][(rgb.max(2)-rgb.min(2))<40]=255
save(Image.fromarray(a),'logo-white.png',560)
a=np.array(o); rgb=a[...,:3].astype(int); a[...,3][(rgb.max(2)-rgb.min(2))<40]=0
# 색이 있는 '변화'만 남긴 뒤 첫 글자 '변'
c=Image.fromarray(a); c=c.crop(c.getbbox()); al=np.array(c)[...,3]
cols=(al>20).sum(0); gap=[x for x in range(120,240) if cols[x]==0]; print('gap',gap[:3],gap[-3:],c.size)
b=c.crop((0,0,gap[0] if gap else 176,c.height)); b=b.crop(b.getbbox())
for n,s,p in(('favicon.png',96,.06),('icon-180.png',180,.17)):
    k=s*(1-2*p)/max(b.size); r=b.resize((round(b.width*k),round(b.height*k)),Image.LANCZOS)
    m=Image.new('RGBA',(s,s),(255,255,255,255)); m.alpha_composite(r,((s-r.width)//2,(s-r.height)//2)); m.convert('RGB').save(H/'img'/n)
