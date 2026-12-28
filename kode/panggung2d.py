"""Panggung 2D hemat: latar datar bergaris spidol di atas kertas. Tanpa Blender.
Siapkan: pip install cairocffi numpy opencv-python-headless pillow"""
import cairocffi as C,numpy as np,cv2,pathlib
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080; AKAR=pathlib.Path(__file__).resolve().parents[1]; ASET=AKAR/'aset'; GARIS=(.10,.094,.09)
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
class Kertas:
    def __init__(s,warna,w=W,h=H): s.s=C.ImageSurface(C.FORMAT_ARGB32,w,h); s.c=C.Context(s.s); s.w,s.h=w,h; s.r=np.random.default_rng(7); s.c.set_line_join(C.LINE_JOIN_ROUND); s.c.set_line_cap(C.LINE_CAP_ROUND); s.isi=warna and (s.c.set_source_rgb(*hx(warna)),s.c.paint())
    def jalur(s,p,tutup=True,goyang=2.2):
        """garis spidol: titik dihaluskan, digoyang tipis"""
        p=np.array(p,float); n=len(p); q=[]
        for i in range(n if tutup else n-1):
            a,b=p[i],p[(i+1)%n]; k=max(2,int(np.hypot(*(b-a))/46))
            for t in range(k): q.append(a+(b-a)*t/k+s.r.normal(0,goyang,2)*(t>0))
        if not tutup: q.append(p[-1])
        s.c.new_path(); s.c.move_to(*q[0])
        for a in q[1:]: s.c.line_to(*a)
        if tutup: s.c.close_path()
    def bentuk(s,p,warna,tebal=9,tutup=True,garis=GARIS,goyang=2.2):
        s.jalur(p,tutup,goyang)
        if warna: s.c.set_source_rgb(*hx(warna)); s.c.fill_preserve()
        if tebal: s.c.set_source_rgb(*garis); s.c.set_line_width(tebal); s.c.stroke()
        s.c.new_path()
    def bukit(s,y,tinggi,warna,fase=0,lebar=520,tebal=9):
        x=np.arange(-60,s.w+90,60); yy=y-tinggi*(.5+.5*np.sin(x/lebar*6.28+fase))-tinggi*.25*np.sin(x/lebar*13+fase*2)
        s.bentuk([(-80,s.h+40)]+list(zip(x,yy))+[(s.w+80,s.h+40)],warna,tebal)
    def pil(s): a=np.ndarray((s.h,s.w,4),np.uint8,s.s.get_data()).copy(); return Image.fromarray(a[...,[2,1,0,3]],'RGBA')
def gbr(n,tinggi=None,sudut=0,terang=1.):
    """n = nama gambar di aset/pose, aset/benda, atau aset/tokoh"""
    im=Image.open(next(ASET/d/f'{n}.png' for d in('pose','benda','tokoh') if (ASET/d/f'{n}.png').exists())).convert('RGBA')
    im=im.crop(im.getbbox())
    if sudut: im=im.rotate(sudut,Image.BICUBIC,expand=True); im=im.crop(im.getbbox())
    if tinggi: im=im.resize((round(im.width*tinggi/im.height),round(tinggi)),Image.LANCZOS)
    return im
def taruh(L,im,x,kaki,bayang=.28):
    """x = tengah, kaki = garis tanah"""
    if bayang:
        z=Image.new('RGBA',L.size,(0,0,0,0)); ImageDraw.Draw(z).ellipse((x-im.width*.34,kaki-20,x+im.width*.34,kaki+16),fill=(30,20,16,int(255*bayang))); L.alpha_composite(z)
    L.alpha_composite(im,(round(x-im.width/2),round(kaki-im.height)))
def huruf(L,t,x,y,uk,warna='#FFF6DC',tepi=10,berat=900,jangkar='mm',warnatepi='#1A1817'):
    ImageDraw.Draw(L).text((x,y),t,font=ImageFont.truetype(str(ASET/'font'/f'londrina{berat}.ttf'),uk),fill=warna,stroke_width=tepi,stroke_fill=warnatepi,anchor=jangkar)
def serat(L,kuat=7):
    g=np.random.default_rng(3).normal(0,1,(L.height//2,L.width//2)).astype(np.float32); g=cv2.resize(cv2.GaussianBlur(g,(0,0),.8),L.size)
    a=np.array(L.convert('RGB')).astype(np.float32)+g[...,None]*kuat; return Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA')
