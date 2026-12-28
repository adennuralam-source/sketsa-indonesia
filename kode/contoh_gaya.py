"""Membuat aset/CONTOH-GAYA.jpg dan aset/LEMBAR-CORET.jpg. Pakai: python3 kode/contoh_gaya.py (jalankan coret.py dan konteks.py dulu)"""
from konteks import *
P=lambda n,t:muat(Image.open(A+n+'.png').convert('RGBA'),t)
def warung():
    I=polos(W,H,'#FBC48E',4,5,.12); L=Lembar(W,H,21); L.elips(1330,520,205,205,'#FFE29A',0); b=lambda y,t,f,l:[(-60,H+40)]+[(x,y-t*(.5+.5*np.sin(x/l*6.28+f))-t*.22*np.sin(x/l*13+f)) for x in range(-60,W+90,75)]+[(W+60,H+40)]
    for y,t,f,l,w in((650,170,.6,1300,'#E58A6B'),(770,95,2.2,900,'#B9744E'),(830,16,1,1500,'#8E6640')): p=b(y,t,f,l); warnai(L,p,w,sudut=-14,jarak=26,tebal=31,luber=0,dasar=.82); L.bentuk(p,None,11,goyang=0)
    for x,y in((520,980),(1230,1010),(760,930),(1780,960)): L.garis([(x-62,y),(x,y-7),(x+54,y+2)],8,(.42,.29,.18),goyang=0)
    I.alpha_composite(L.getar(.7,14).pil()); t=P('benda/truk',600); bayang(I,t,-100,290,(10,16),14,.3); bayang(I,P('pose/bt_teriak',440),770,560,(10,14),12,.3)
    K=Lembar(620,660,22)
    for q in([(110,640),(180,70)],[(510,640),(440,70)]): K.garis(q,24,goyang=0); K.garis(q,10,'#8A5A34',goyang=0)
    K.bentuk([(50,50),(570,44),(574,430),(46,434)],'#FFF9E8',14,lurus=True); K.garis([(110,330),(110,190),(330,190),(330,330),(110,330)],7,(.45,.41,.36),lurus=True); K.garis([(330,238),(400,238),(436,286),(436,330),(330,330)],7,(.45,.41,.36),lurus=True); K.garis([(96,190),(346,190)],9,(.45,.41,.36)); [K.garis(lingkar(x,344,20,20,10,-90,20),7,(.45,.41,.36)) for x in(160,390)]
    z=K.getar(.7,12).pil(); M=Lembar(620,660,23); btl=[(196,306),(196,242),(208,224),(208,190),(224,190),(224,224),(236,242),(236,306)]; warnai(M,btl,'#D8281F',luber=0,lurus=True,dasar=.9); M.bentuk(btl,None,6,'#8E130D',lurus=True); m=M.pil(); g=Image.new('RGBA',m.size,(0,0,0,0)); g.paste((255,90,50,215),(0,0),m.getchannel('A').filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(17))); z.alpha_composite(g); z.alpha_composite(m); bayang(I,z,1040,350,(10,14),12,.28)
    bayang(I,SM(640),1440,400,(14,18),14,.34); pita_judul(I,'BU TUM, SOPIR WARUNG',330,985,58,-2); return I
def lembar_coret():
    S=polos(2400,1500,'#F7EDD3',7,4,.08); tulis(S,'CORET',90,110,150,'#1A1817',jangkar='lm'); tulis(S,'coretan hidup dari buku gambar Semeru',470,128,56,'#7A5A3C',jangkar='lm',b=400)
    bayang(S,muat(coret(),800),70,250)
    R0=[('senang','SENANG','#FF8A1F'),('kaget','KAGET','#F25FA0'),('sedih','SEDIH','#3E8EDE'),('takut','TAKUT','#8A5BD6')]
    for i,(n,t,w) in enumerate(R0): x=1030+i*345; im=P('pose/cr_'+n,340); bayang(S,im,x-im.width/2,230,(8,12),9,.3); ImageDraw.Draw(S).rounded_rectangle((x-118,592,x+118,662),20,fill=w); tulis(S,t,x,627,50,'#FFF7E2')
    tulis(S,'Ekornya berubah warna, jambulnya layu, mengikuti perasaannya',1545,715,46,'#4A3A2A',b=400)
    for i,(n,t) in enumerate((('panah','menunjuk petunjuk'),('payung','berlindung'),('tanya','bingung'))): x=1090+i*330; im=P('pose/cr_'+n,330); bayang(S,im,x-im.width/2,790,(8,12),9,.3); tulis(S,t,x,1160,44,'#4A3A2A',b=400)
    s=SM(560); bayang(S,s,1890,790,(10,14),10,.3); im=P('pose/cr_jahil',250); bayang(S,im,1990-190,1105,(8,12),9,.3)
    x=1090
    for w in(KUNING,TOSKA,BIRU,JINGGA,MERAH_MUDA,ARANG): ImageDraw.Draw(S).rounded_rectangle((x-60,1240,x+48,1348),18,fill=w,outline='#1A1817',width=7); tulis(S,w,x-6,1376,30,'#4A3A2A',b=400); x+=122
    im=P('pose/cr_sketsa',300); bayang(S,im,150,1150,(8,12),9,.3); [tulis(S,t,450,1240+i*52,44,'#4A3A2A',jangkar='lm',b=400) for i,t in enumerate(('Di halaman buku dia','belum berwarna. Warnanya','menyala waktu dia','melompat keluar.'))]; return S
def tarung():
    I=Image.open(A+'tempat-3d/lereng_belah_kosong.png').convert('RGBA').resize((2112,1188),Image.LANCZOS).crop((150,60,2070,1140)); a=np.array(Image.open(A+'benda/kecepatan.png').convert('RGBA').resize((W,H))); a[...,:3]=255; a[...,3]=(a[...,3]*.42).astype(np.uint8); I.alpha_composite(Image.fromarray(a))
    tempel(I,P('pose/md_tusuk',520),1290,120); z=SM(600).rotate(24,Image.BICUBIC,expand=True); tempel(I,z,320,300); tempel(I,P('benda/brak',330),1010,560); return I
def pandang():
    I=Image.open(A+'tempat-3d/hutan_tumbuh_kosong.png').convert('RGBA'); z=I.crop((0,424,W,H)); tempel(I,SM(190),1010,262); I.paste(z,(0,424)); return I
if __name__=='__main__':
    lembar_coret().convert('RGB').save(A+'LEMBAR-CORET.jpg',quality=92)
    F=[('2D: cerita',warung()),('2D: konteks 13 detik',Image.open(A+'konteks/konteks-3.jpg').convert('RGBA')),('3D: pemandangan',pandang()),('3D: pertarungan',tarung())]; w,h,m,J=1160,652,40,96; S=Image.new('RGBA',(2*w+3*m,2*(h+J)+m+30),'#1F2A2A')
    for i,(t,f) in enumerate(F): x,y=m+i%2*(w+m),i//2*(h+J+10)+J; S.alpha_composite(f.resize((w,h),Image.LANCZOS),(x,y)); tulis(S,t,x,y-40,50,'#FFD35D' if i<2 else '#8FD3E8',jangkar='lm')
    S.convert('RGB').save(A+'CONTOH-GAYA.jpg',quality=90)
