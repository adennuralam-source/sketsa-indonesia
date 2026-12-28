"""Templat konteks 13 detik: tiga gambar, satu per kalimat. Yang diganti tiap episode cuma daftar KETEMU.
Pakai: python3 kode/konteks.py   (hasilnya ke aset/konteks/)"""
from coret import *
from PIL import ImageDraw,ImageFont,ImageFilter
import pathlib
W,H=1920,1080; A=str(pathlib.Path(__file__).resolve().parents[1]/'aset')+'/'
def fon(u,b=900): return ImageFont.truetype(A+f'font/londrina{b}.ttf',u)
def tulis(I,t,x,y,u,warna='#FFF7E2',tepi=0,wt='#1A1817',jangkar='mm',b=900): ImageDraw.Draw(I).text((x,y),t,font=fon(u,b),fill=warna,stroke_width=tepi,stroke_fill=wt,anchor=jangkar)
def polos(w,h,warna,benih=3,kuat=5,pinggir=.22):
    """kertas berserat dengan pinggir lebih gelap"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32); v=1-pinggir*np.clip((((x/w-.5)*2)**2+((y/h-.5)*2)**2)-.55,0,2)
    a=np.ones((h,w,3),np.float32)*np.array(hx(warna))*255*v[...,None]+(derau(h,w,2,benih)*kuat*.6+derau(h,w,120,benih+1)*kuat*.28)[...,None]; return Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA')
def bayang(I,im,x,y,geser=(14,20),kabur=14,gelap=.38):
    z=Image.new('RGBA',(im.width+120,im.height+120),(0,0,0,0)); z.paste((30,18,10,int(255*gelap)),(60,60),im.getchannel('A')); z=z.resize((z.width//4,z.height//4)).filter(ImageFilter.GaussianBlur(kabur/4)).resize(z.size); tempel(I,z,x-60+geser[0],y-60+geser[1]); tempel(I,im,x,y)
def tempel(I,im,x,y):
    x,y=round(x),round(y); k=(max(0,-x),max(0,-y),min(im.width,I.width-x),min(im.height,I.height-y)); I.alpha_composite(im.crop(k),(max(0,x),max(0,y)))
def muat(im,t): im=im.crop(im.getbbox()); return im.resize((round(im.width*t/im.height),round(t)),Image.LANCZOS)
SM=lambda t:muat(Image.open(A+'tokoh/semeru-baru.png').convert('RGBA'),t)
def gunung(w,h,warna,benih,asap=False):
    L=Lembar(w+60,h+110,benih); X=lambda a:30+a*w; Y=lambda b:90+b*h; r=L.r.uniform(-.03,.03,8)
    if asap:
        for i,(a,b,c) in enumerate(((.52,-.05,.05),(.57,-.15,.07),(.66,-.24,.085))): L.elips(X(a),Y(b),w*c,w*c*.72,'#F4EBD8',6)
    p=[(X(0),Y(1)),(X(.2+r[0]),Y(.62)),(X(.38+r[1]),Y(.2)),(X(.46),Y(.03)),(X(.52),Y(.07)),(X(.58),Y(.02)),(X(.66+r[2]),Y(.24)),(X(.82+r[3]),Y(.64)),(X(1),Y(1))]
    c=L._ctx(); c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); c.set_source_rgba(1,1,1,1); c.fill(); m=L._ambil()[...,3]; warnai(L,None,warna,m=m,sudut=62,jarak=13,tebal=17,luber=0,dasar=.8)
    s=[(X(.53),Y(.07)),(X(.58),Y(.02)),(X(.66+r[2]),Y(.24)),(X(.82+r[3]),Y(.64)),(X(1),Y(1)),(X(.62),Y(1)),(X(.6),Y(.66)),(X(.53),Y(.4))]; g=topeng(L,s,True)*m*.26; L.tindih(np.dstack([g*.12,g*.1,g*.2,g]).astype(np.float32))
    L.bentuk(p,None,9,lurus=True,tutup=False)
    for a in(.3,.45): L.garis([(X(.46-a*.14),Y(.2+a*.25)),(X(.44-a*.3),Y(.36+a*.5)),(X(.42-a*.34),Y(.5+a*.62))],5)
    return L.getar(.6,9).pil()
def pohon(t,warna,benih):
    L=Lembar(120,150,benih); L.garis([(60,146),(58,96)],15,goyang=0); L.garis([(60,146),(58,96)],6,'#8A5A34',goyang=0); r=L.r.uniform(-4,4,8)
    p=[(14,86),(8,66+r[0]),(24,50),(30,46),(32,24+r[1]),(56,10+r[2]),(80,20+r[3]),(86,42),(104,46+r[4]),(114,68),(102,90),(82,92),(70,102),(50,102),(38,92),(24,96)]; warnai(L,p,warna,luber=0,jarak=9,tebal=12); L.bentuk(p,None,8,goyang=0); return muat(L.pil(),t)
def rumah(t,atap,benih):
    L=Lembar(150,130,benih); b=[(30,64),(120,64),(120,120),(30,120)]; warnai(L,b,'#F3DDA8',luber=0,lurus=True); L.bentuk(b,None,8,lurus=True); a=[(14,66),(44,22),(106,22),(136,66)]; warnai(L,a,atap,luber=0,lurus=True,jarak=9,tebal=12); L.bentuk(a,None,8,lurus=True); L.bentuk([(64,120),(64,86),(86,86),(86,120)],'#6B4327',6,lurus=True); return muat(L.pil(),t)
def perahu(t):
    L=Lembar(200,180,3); L.garis([(98,130),(98,20)],8,goyang=0)
    for q,w in(([(92,30),(92,112),(30,112)],'#FFF7E2'),([(106,24),(106,112),(168,112)],'#F5B84B')): warnai(L,q,w,luber=0,lurus=True); L.bentuk(q,None,7,lurus=True)
    b=[(18,128),(182,128),(156,160),(46,160)]; warnai(L,b,'#A8623A',luber=0,lurus=True); L.bentuk(b,None,8,lurus=True); return muat(L.pil(),t)
def pensil(pj=1500,tb=128):
    """pensil baru Semeru, rebah: penghapus dan gagang di kiri, ujung arang di kanan"""
    L=Lembar(pj+60,tb+90,9); x=30; y0,y1=45,45+tb; ym=(y0+y1)/2; q=.155*pj
    t=[(x+44,y0+8),(x+14,y0+26),(x+4,ym),(x+14,y1-26),(x+44,y1-8),(x+70,y1-8),(x+70,y0+8)]; L.bentuk(t,'#EE7F8F',13,lurus=True)
    g0,g1=x+70,x+q; L.bentuk([(g0,y0+10),(g1,y0+10),(g1,y1-10),(g0,y1-10)],'#FBF6EA',13,lurus=True)
    for a in np.arange(g0+16,g1-20,46): L.garis([(a,y1-12),(a+22,ym),(a+30,y0+12)],9,goyang=0); L.garis([(a+4,y0+14),(a+18,ym-6)],7,goyang=0)
    L.bentuk([(g1,y0-26),(g1+38,y0-26),(g1+38,y1+26),(g1,y1+26)],'#DFA93C',13,lurus=True); k0,k1=g1+38,x+pj*.86
    warnai(L,[(k0,y0+6),(k1,y0+6),(k1,y1-6),(k0,y1-6)],'#CD8B50',sudut=2,jarak=13,tebal=17,luber=0,lurus=True,dasar=.85)
    for a,b,w in((.0,.3,'#E0A468'),(.7,1,'#A9693A')): c=L._ctx(); c.rectangle(k0,y0+6+(tb-12)*a,k1-k0,(tb-12)*(b-a)); c.set_source_rgba(*hx(w),.75); c.fill(); L.tindih(L._ambil())
    L.bentuk([(k0,y0+6),(k1,y0+6),(k1,y1-6),(k0,y1-6)],None,13,lurus=True); L.bentuk([(k1,y0+6),(k1-26,y0+30),(k1+4,ym-16),(k1-26,ym+8),(k1+2,y1-30),(k1,y1-6),(x+pj*.965,ym+17),(x+pj*.965,ym-17)],'#F6CF93',11,lurus=True); L.bentuk([(x+pj*.95,ym-22),(x+pj,ym),(x+pj*.95,ym+22)],'#2A2523',9,lurus=True)
    return L.getar(.6,12).pil()
def cap(t,warna,u=120,tepi=12):
    """cap karet yang tintanya nggak rata"""
    f=fon(u); b=f.getbbox(t); w,h=b[2]-b[0]+90,b[3]-b[1]+64; m=Image.new('L',(w,h)); d=ImageDraw.Draw(m); d.rounded_rectangle((6,6,w-7,h-7),20,outline=255,width=tepi); d.text((w/2,h/2),t,font=f,fill=255,anchor='mm')
    a=np.array(m).astype(np.float32)*np.clip(derau(h,w,3,5)*.5+derau(h,w,26,6)*.35+1.35,.25,1); r=np.zeros((h,w,4),np.uint8); r[...,:3]=[int(v*255) for v in hx(warna)]; r[...,3]=a; return Image.fromarray(r)
def pita_judul(I,t,x,y,u,sudut=-2,warna='#FFF7E2',teks='#1A1817'):
    f=fon(u); b=f.getbbox(t); w,h=b[2]-b[0]+110,u+44; L=Lembar(w+40,h+40,int(u)); L.bentuk([(20,24),(w+14,18),(w+4,h*.55),(w+18,h+18),(24,h+22),(32,h*.5)],warna,11,lurus=True); z=L.getar(.8,10).pil(); tulis(z,t,z.width/2,z.height/2,u,teks); z=z.rotate(sudut,Image.BICUBIC,expand=True); bayang(I,z,x-z.width/2,y-z.height/2,(6,10),8,.3)
# ---------------------------------------------------------------- 1. desa yang dihapus
def satu():
    I=polos(W,H,'#A6D6CE',2,5,.13); r=np.random.default_rng(12); PX,PY,RX,RY=735,560,650,430
    t=np.linspace(0,2*np.pi,64,endpoint=False); q=1+.10*np.sin(2*t+.9)+.075*np.sin(3*t+2.2)+.045*np.sin(5*t)+.03*np.sin(8*t+1); P=np.stack([PX+RX*q*np.cos(t),PY+RY*q*np.sin(t)],1)
    L=Lembar(W,H,4); m=topeng(L,P); d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5)+derau(H,W,40,9)*3
    for j,al,tb in((20,.75,3.4),(40,.5,3),(64,.3,2.6),(92,.16,2.4)): k=np.clip(tb-np.abs(d-j),0,1)*al; L.tindih(np.dstack([k*v for v in hx('#2F7F7C')]+[k]).astype(np.float32))
    c=L._ctx(); c.set_line_width(5); c.set_source_rgba(*hx('#4E9A95'),.8)
    for _ in range(140):
        x,y=r.uniform(40,W-40),r.uniform(40,H-30)
        if d[int(y),int(x)]>120: c.move_to(x-22,y); c.curve_to(x-14,y-13,x-6,y-13,x,y); c.curve_to(x+6,y+9,x+14,y+9,x+22,y-2); c.stroke()
    L.tindih(L._ambil()); warnai(L,None,'#CFCB83',m=m,sudut=-20,jarak=30,tebal=36,kuat=.7,luber=0,dasar=.8)
    h=np.clip(derau(H,W,150,21)*.9-.1,0,1)*m*.75; L.tindih(np.dstack([h*v for v in hx('#8DB463')]+[h]).astype(np.float32))
    s=(np.clip(1-cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/34,0,1)*m)*.85; L.tindih(np.dstack([s*v for v in hx('#F3DFA6')]+[s]).astype(np.float32)); L.bentuk(P,None,13,goyang=1.5)
    for p in([(905,290),(935,380),(1010,430),(1060,520),(1180,560),(1330,590),(1452,640)],[(330,320),(440,410),(400,455),(330,480),(250,560),(150,585),(52,570)]): L.garis(p,19,goyang=0); L.garis(p,10,'#5FB4C9',goyang=0)
    I.alpha_composite(L.getar(.7,14).pil())
    B=[('g',300,330,230,190,'#9C7B58',0),('g',900,300,290,250,'#8F6F96',1),('g',1130,395,200,165,'#9C7B58',0),('g',610,235,190,150,'#7E9A62',0),('g',1050,790,220,180,'#9C7B58',0),('g',290,760,180,150,'#7E9A62',0)]
    for i in range(46):
        a=r.uniform(0,6.28); x,y=PX+RX*.8*np.sqrt(r.uniform(.25,1))*np.cos(a),PY+RY*.8*np.sqrt(r.uniform(.25,1))*np.sin(a)
        if ((x-690)/285)**2+((y-590)/205)**2>1 and all(abs(x-b[1])>b[3]*.5 or not -b[4]*.9<y-b[2]<46 for b in B if b[0]=='g'): B.append(('p',x,y,r.uniform(54,74),0,['#5E9A4B','#7BAE4E','#3F8560'][i%3],i))
    for x,y,w in((1190,680,'#D9693B'),(1255,710,'#C98A3C'),(395,560,'#D9693B'),(330,610,'#C98A3C'),(560,850,'#D9693B'),(640,880,'#C98A3C')): B.append(('r',x,y,74,0,w,x))
    for b in sorted(B,key=lambda b:b[2]):
        im=gunung(b[3],b[4],b[5],int(b[1]),b[6]) if b[0]=='g' else muat(pohon(b[3],b[5],b[6]+3),b[3]) if b[0]=='p' else rumah(b[3],b[5],int(b[6])); tempel(I,im,b[1]-im.width/2,b[2]-im.height+(28 if b[0]=='g' else 6))
    # --- bagian yang digosok: hantu desa di bawah, kertas polos di atasnya
    K=Lembar(W,H,33); m=topeng(K,lingkar(690,592,262,178,14)); z=Lembar(W,H,34); z.arsir((330,330,1050,850),sudut=-17,jarak=33,warna='#FFFFFF',tebal=31,kuat=1.5); m=np.clip(np.maximum(cv2.erode(m,np.ones((95,95))),z.a[...,3]*topeng(K,lingkar(690,592,300,186,14))),0,1); k=polos(W,H,'#F8F0DC',8,5,0); k.putalpha(Image.fromarray((m*255).astype(np.uint8))); I.alpha_composite(k)
    G=Image.new('RGBA',(W,H),(0,0,0,0)); 
    for x,y in((560,600),(640,560),(800,560),(855,640),(600,690)): im=rumah(86,'#B9A98C',int(x)); tempel(G,im,x-im.width/2,y-im.height/2)
    g=np.array(G); l=cv2.cvtColor(g[...,:3],cv2.COLOR_RGB2GRAY); g[...,:3]=[168,152,124]; g[...,3]=((l<90)&(g[...,3]>100))*np.clip(95+derau(H,W,20,4)*70,0,150); I.alpha_composite(Image.fromarray(g.astype(np.uint8)))
    im=pohon(150,'#4F9A45',77); tempel(I,im,722-im.width/2,716-im.height)                                                   # satu pohon yang tersisa
    K=Lembar(W,H,35); [K.elips(690+r.normal(0,235),610+r.normal(0,130)+40,r.uniform(3,8),r.uniform(2,5),['#EE9AA5','#B9AC96','#8F8574'][i%3],0,putar=r.uniform(0,180)) for i in range(46)]; I.alpha_composite(K.pil())
    im=perahu(84); tempel(I,im,1240,60); c=cap('DIHAPUS','#4A5560',118).rotate(9,Image.BICUBIC,expand=True); tempel(I,c,690-c.width/2,478-c.height/2)
    s=SM(985); bayang(I,s,1190,195,(22,26),22,.42); k=muat(coret('sedih','tunjuk'),400); bayang(I,k,40,650); pita_judul(I,'SATU YANG SELAMAT',960,980,84); return I
# ---------------------------------------------------------------- 2. pensil yang nggak bisa bohong
def dua():
    I=polos(W,H,'#F7EDD3',5,4,.1); L=Lembar(W,H,6); r=L.r
    for x,y,w,h in((560,700,960,452),(1130,700,560,300)): 
        p=[(x-w/2,y),(x-w*.28,y-h*.42),(x-w*.1,y-h*.86),(x-w*.03,y-h),(x+w*.02,y-h*.95),(x+w*.07,y-h),(x+w*.16,y-h*.8),(x+w*.32,y-h*.4),(x+w/2,y)]; c=L._ctx(); c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); c.set_source_rgba(*hx('#F7EDD3'),1); c.fill(); L.tindih(L._ambil()); L.garis(p,12,lurus=False)
        for i in range(13): t=i/13; a=x+w*(.09+t*.36); b=y-h*(.88-t*.86); L.garis([(a,b+8),(a-w*.05,b+h*.1),(a-w*.075,b+h*(.2-.09*t))],5)
    L.garis([(60,706),(500,700),(1000,708),(1480,700),(1880,706)],10)
    for x,y,s in((250,772,1),(395,800,1.1),(985,788,1.05),(1120,765,.9)): L.bentuk([(x-46*s,y),(x-46*s,y-44*s),(x+46*s,y-44*s),(x+46*s,y)],'#F7EDD3',9,lurus=True); L.bentuk([(x-62*s,y-42*s),(x-34*s,y-88*s),(x+34*s,y-88*s),(x+62*s,y-42*s)],'#F7EDD3',9,lurus=True); L.garis([(x-9,y),(x-9,y-26*s),(x+11,y-26*s),(x+11,y)],6,lurus=True)
    for i in range(12): x,y=r.uniform(80,1480),r.uniform(850,1010); L.garis([(x-60,y),(x-20,y-8),(x+20,y+4),(x+70,y-4)],6)
    I.alpha_composite(L.getar(.8,12).pil())
    # yang disembunyikan: lubang di dalam gunung, garis merah dari danau
    M=Lembar(W,H,8); R='#D8281F'; k=lambda p,t=14:M.krayon([p],R,t,1.05)
    k([(720,946),(690,880),(640,820),(655,760),(612,700),(584,652)],18); k([(348,652),(392,560),(436,500),(520,452),(610,448),(690,488),(738,560),(782,652),(690,662),(560,656),(440,662),(348,652)],18)   # garis dan lubangnya
    for p in([(470,622),(690,622)],[(500,622),(486,556),(622,556),(608,622)],[(622,578),(664,578),(690,604),(690,622)],[(516,556),(540,530),(566,546),(590,526),(612,556)]): M.krayon([p],R,11,1.05)          # truk penuh batu
    for x in(528,586,664): M.krayon([lingkar(x,632,13,13,8,-90,30)],R,10,1.05)
    for x,q in((420,1),(730,-1)): M.krayon([[(x,650),(x,540)],[(x-17,530),(x+17,530)]],R,10,1.05); [M.krayon([[(x+q*22,540+d*10),(x+q*(46),552+d*22)]],R,6,1.) for d in(0,1)]                         # lampu sorot
    m=M.pil(); a=np.array(m)[...,3]; g=cv2.resize(cv2.GaussianBlur(cv2.resize(cv2.dilate(a,np.ones((9,9))),(W//4,H//4)),(0,0),11),(W,H)); z=np.zeros((H,W,4),np.uint8); z[...,:3]=(255,96,60); z[...,3]=np.clip(g*1.05,0,175); I.alpha_composite(Image.fromarray(z)); I.alpha_composite(m)
    pn=pensil(1560,150); s=36; q=np.radians(s); z=pn.rotate(s+180,Image.BICUBIC,expand=True); ux=np.array([pn.width/2-34,0]); tip=np.array([z.width/2-ux[0]*np.cos(q),z.height/2+ux[0]*np.sin(q)]); bayang(I,z,728-tip[0],952-tip[1],(26,34),20,.34)
    k=muat(coret('kaget','sorak'),430); bayang(I,k,1390,630); pita_judul(I,'NGGAK BISA BOHONG',470,130,92,-3); return I
# ---------------------------------------------------------------- 3. lima pelaku
KETEMU=['MANDOR']
def kartu(i,w=286,h=392):
    ada=i<len(KETEMU); L=Lembar(w+40,h+40,40+i); p=[(20,20),(w+20,20),(w+20,h+20),(20,h+20)]; warnai(L,p,'#FFE9B0' if ada else '#76838C',luber=0,lurus=True,dasar=.9,jarak=22,tebal=27); I=L.pil(); J=Lembar(w+40,h+40,60+i); f=[(42,42),(w-2,42),(w-2,h-66),(42,h-66)]; warnai(J,f,'#F59A3C' if ada else '#4E5A63',luber=0,lurus=True,dasar=.9,sudut=30); 
    if ada: I.alpha_composite(J.pil()); im=Image.open(A+'pose/md_tawa.png').convert('RGBA'); im=im.crop(im.getbbox()); im=im.crop((0,0,im.width,round(im.height*.6))); im=im.resize((round(im.width*1.02*(h-120)/im.height),round(1.02*(h-120))),Image.LANCZOS); z=Image.new('RGBA',I.size,(0,0,0,0)); tempel(z,im,(w+40)/2-im.width*.44,h-62-im.height); c=Image.new('L',I.size,0); ImageDraw.Draw(c).rectangle((42,42,w-2,h-66),fill=255); I.paste(z,(0,0),Image.fromarray((np.array(z.getchannel('A')).astype(int)*np.array(c)//255).astype(np.uint8)))
    else:
        s=.94+.02*i; x=(w+40)/2; b=h-66; S=[(x-92*s,b),(x-84*s,b-70*s),(x-46*s,b-104*s),(x-40*s,b-118*s),(x-64*s,b-160*s),(x-50*s,b-216*s),(x,b-236*s),(x+50*s,b-216*s),(x+64*s,b-160*s),(x+40*s,b-118*s),(x+46*s,b-104*s),(x+84*s,b-70*s),(x+92*s,b)]; J.bentuk(S,'#2B343B',0,goyang=0); I.alpha_composite(J.pil())
    K=Lembar(w+40,h+40,80+i); K.bentuk(f,None,9,lurus=True); K.bentuk(p,None,13,lurus=True); I.alpha_composite(K.getar(.6,10).pil()); tulis(I,KETEMU[i] if ada else 'BELUM',(w+40)/2,h-20,60 if ada else 48,'#1A1817' if ada else '#C9D2D6')
    if not ada: tulis(I,'?',(w+40)/2,h*.47,150,'#8FA0A8')
    return I
def tiga():
    I=polos(W,H,'#9A6238',9,7,.55); L=Lembar(W,H,10)
    for i in range(8):
        y=i*150-30; L.garis([(-20,y),(W+20,y+4)],9,(.27,.15,.08),lurus=True)
        for _ in range(5): x=L.r.uniform(0,W); L.garis([(x,y+L.r.uniform(30,120)),(x+90,y+L.r.uniform(30,120)*.2+60),(x+210,y+L.r.uniform(50,100))],4,(.45,.26,.14),alfa=.55)
    I.alpha_composite(L.pil()); y,x=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-(((x-960)/900)**2+((y-250)/480)**2)); a=np.array(I).astype(np.float32); a[...,:3]+=g[...,None]*np.array([74,52,20]); I=Image.fromarray(a.clip(0,255).astype(np.uint8))
    tali=lambda x:70+74*(1-((x-960)/960)**2); L=Lembar(W,H,11); L.garis([(x,tali(x)) for x in range(-40,W+80,80)],15,goyang=0); L.garis([(x,tali(x)) for x in range(-40,W+80,80)],7,'#E9D6A4',goyang=0); I.alpha_composite(L.pil())
    for i in range(5):
        x=250+i*355; k=kartu(i).rotate((3,-2,2.5,-3,2)[i],Image.BICUBIC,expand=True); y=tali(x)+4; bayang(I,k,x-k.width/2,y,(16,22),16,.45)
        if i<len(KETEMU): pita_judul(I,'KETEMU',x+8,y+296,40,-7,'#FFC928')
        J=Lembar(60,110,90+i); q=[(18,8),(42,8),(44,100),(16,100)]; warnai(J,q,'#E8B86A',luber=0,lurus=True); J.bentuk(q,None,8,lurus=True); J.garis([(16,46),(44,46)],7,goyang=0); tempel(I,J.pil(),x-30,y-40)
    s=SM(930); bayang(I,s,40,560,(20,22),22,.5); k=muat(coret('kedip','sorak'),450); bayang(I,k,1420,600)
    pita_judul(I,f'{len(KETEMU)} DARI 5',1050,760,184,-3,'#FFC928'); pita_judul(I,'PELAKUNYA KETEMU',1050,944,74,1); return I
if __name__=='__main__':
    pathlib.Path(A+'konteks').mkdir(exist_ok=True)
    for i,f in enumerate((satu,dua,tiga),1): f().convert('RGB').save(A+f'konteks/konteks-{i}.jpg',quality=93)
