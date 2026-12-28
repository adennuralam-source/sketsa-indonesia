"""Membuat aset/CONTOH-GAYA.jpg. Pakai: python3 kode/contoh_gaya.py"""
from panggung2d import *
S='semeru-baru'
def warung():
    k=Kertas('#F9B07A'); c=k.c
    c.set_source_rgb(*hx('#FFD58E')); c.arc(1500,560,190,0,7); c.fill()
    k.bukit(640,190,'#D9805F',.6,1300,8); k.bukit(760,90,'#A9704A',2.2,900,8)
    k.bentuk([(-60,800),(W+60,790),(W+60,H+60),(-60,H+60)],'#8F6A45',9)
    for x,y in((180,930),(700,1010),(1240,960),(1700,1030),(960,900)): k.bentuk([(x-60,y),(x,y-5),(x+50,y+1)],None,7,False,hx('#6B4A2E'))
    L=serat(k.pil()); t=gbr('truk',560); L.alpha_composite(t.crop((110,0,t.width,t.height)),(0,300))
    taruh(L,gbr('bt_teriak',420),985,965)
    q=Kertas(None,560,560); q.bentuk([(70,540),(150,60)],None,16,False,hx('#6B4327')); q.bentuk([(490,540),(410,60)],None,16,False,hx('#6B4327'))
    q.bentuk([(50,60),(510,60),(510,390),(50,390)],'#FFF8E6',10); q.bentuk([(110,340),(110,190),(330,190),(330,340)],None,6,True,hx('#8A7F70')); q.bentuk([(330,340),(330,235),(410,235),(440,290),(440,340)],None,6,True,hx('#8A7F70')); q.bentuk([(100,190),(340,190)],None,8,False,hx('#8A7F70'))
    for a in(26,18): 
        q.c.set_source_rgba(.85,.16,.12,.16); q.c.arc(215,262,a+38,0,7); q.c.fill()
    q.bentuk([(198,315),(198,255),(208,240),(208,212),(222,212),(222,240),(232,255),(232,315)],'#D8281F',5,True,hx('#8E130D'),.6)
    L.alpha_composite(q.pil(),(1090,420)); taruh(L,gbr(S,520),1715,1025)
    huruf(L,'BU TUM',985,1004,54); huruf(L,'sopir warung',985,1048,34,'#FFD35D',7,400)
    return L
def konteks():
    k=Kertas('#EBDDBB')
    A=np.linspace(0,2*np.pi,72,endpoint=False); R=1+.09*np.sin(3*A+.6)+.06*np.sin(5*A+2)+.03*np.sin(9*A); k.bentuk(list(zip(520+400*R*np.cos(A),480+335*R*np.sin(A))),'#C9C08A',10,goyang=1.2)
    for x,y in((330,330),(640,290),(720,560),(330,700)): k.bentuk([(x-46,y+30),(x,y-46),(x+46,y+30)],'#8FA36A',7)
    k.c.set_source_rgb(*hx('#EBDDBB')); k.c.set_line_width(64); k.jalur([(440,420),(590,470),(450,500),(600,540),(470,570)],False); k.c.stroke()
    k.c.set_dash([16,18]); k.bentuk([(420,400),(620,400),(620,590),(420,590)],None,6,True,hx('#7A6A4E')); k.c.set_dash([])
    L=serat(k.pil(),6); z=gbr(S); z=z.crop((0,0,z.width,round(z.height*.79))); z=z.resize((620,round(z.height*620/z.width)),Image.LANCZOS)
    L.alpha_composite(z,(1010,H-z.height-168))
    b=Kertas(None,W,190); b.bentuk([(-40,14),(W+40,8),(W+40,240),(-40,240)],'#1F2A2A',8); L.alpha_composite(b.pil(),(0,H-176))
    huruf(L,'LIMA NAMA. SATU KETEMU.',70,H-84,86,'#FFF6DC',0,900,'lm')
    d=ImageDraw.Draw(L)
    for i in range(5):
        x=1360+i*108; d.ellipse((x-40,H-124,x+40,H-44),fill='#FFD35D' if i==0 else '#3B4747',outline='#FFF6DC',width=6)
        if i==0: d.line([(x-18,H-84),(x-4,H-68),(x+20,H-102)],fill='#1F2A2A',width=10)
    huruf(L,'dihapus dari peta',520,644,48,'#7A4A2A',6,900,warnatepi='#EBDDBB')
    return L
T=str(ASET/'tempat-3d')+'/'
def cocok(im,kali,tamb=(0,0,0)):
    a=np.array(im).astype(np.float32); a[...,:3]=(a[...,:3]*np.array(kali)+np.array(tamb)).clip(0,255); return Image.fromarray(a.astype(np.uint8))
def pandang():
    L=Image.open(T+'hutan_tumbuh_kosong.png').convert('RGBA')
    s=cocok(gbr(S,190),(1,.93,.86),(8,2,0)); L.alpha_composite(s,(1010,262))
    f=np.array(L); g=np.array(Image.open(T+'hutan_tumbuh_kosong.png').convert('RGBA')); f[424:,...]=g[424:,...]; return Image.fromarray(f)
def tarung():
    L=Image.open(T+'lereng_belah_kosong.png').convert('RGBA'); L=L.resize((2112,1188),Image.LANCZOS).crop((150,60,2070,1140))
    v=gbr('kecepatan').resize((W,H)); a=np.array(v); a[...,:3]=255; a[...,3]=(a[...,3]*.42).astype(np.uint8); L.alpha_composite(Image.fromarray(a))
    L.alpha_composite(cocok(gbr('md_tusuk',520),(.86,.86,.95)),(1290,120)); L.alpha_composite(cocok(gbr(S,640,24),(.9,.9,.98)),(330,330)); L.alpha_composite(gbr('brak',330),(1010,560)); return L
if __name__=='__main__':
    F={'2D-warung':warung(),'2D-konteks':konteks(),'3D-pemandangan':pandang(),'3D-tarung':tarung()}
    w,h=1160,652; m=40; J=96; S0=Image.new('RGBA',(2*w+3*m,2*(h+J)+m+30),'#1F2A2A')
    lab=['2D: semua adegan cerita (default)','2D: konteks 13 detik, dipakai tiap episode','3D: pemandangan','3D: pertarungan']
    for i,(n,f) in enumerate(F.items()):
        x=m+i%2*(w+m); y=i//2*(h+J+10)+J; S0.alpha_composite(f.resize((w,h),Image.LANCZOS),(x,y)); huruf(S0,lab[i],x,y-40,50,'#FFD35D' if i<2 else '#8FD3E8',0,900,'lm')
    S0.convert('RGB').save(ASET/'CONTOH-GAYA.jpg',quality=90); print(S0.size)
