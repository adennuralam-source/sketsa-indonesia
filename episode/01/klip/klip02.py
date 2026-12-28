"""Episode 1 klip 2, "Garis merah" (33 detik), 2D krayon dan spidol. Foto: python3 klip2.py foto 1 4 | Video: python3 klip2.py video k m"""
import sys,os,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0,str(_K/'kode')); os.makedirs(_K/'hasil',exist_ok=True); os.chdir(_K/'hasil')   # semua hasil masuk folder hasil/
import sys,math,os,subprocess,numpy as np,cv2,time
from konteks import *
import semeru as sm
DUR=33.0; FPS=30; f32=np.float32; YY,XX=np.mgrid[0:H,0:W].astype(f32)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def lewat(x,k=1.6): x=np.clip(x,0,1)-1; return 1+(k+1)*x**3+k*x**2                 # masuk dengan lewat sedikit lalu balik
def rgb(I): return np.asarray(I.convert('RGB')).astype(f32)/255
def tempelT(I,a,x,y,s=1.,al=1.,rot=0,j=None,gepeng=1.):
    h,w=a.shape[:2]; ax,ay=j or (w/2,h/2); c,q=math.cos(rot),math.sin(rot); M=f32([[c*s,-q*s*gepeng,0],[q*s,c*s*gepeng,0]]); p=f32([[-ax,-ay],[w-ax,-ay],[-ax,h-ay],[w-ax,h-ay]])@M[:,:2].T; x0,y0=np.floor(p.min(0)+[x,y]).astype(int)-1; x1,y1=np.ceil(p.max(0)+[x,y]).astype(int)+1; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0 or al<=0 or s<=.01: return I
    M[:,2]=f32([x-x0,y-y0])-M[:,:2]@f32([ax,ay]); z=cv2.warpAffine(a,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR)*al; I[y0:y1,x0:x1]=I[y0:y1,x0:x1]*(1-z[...,3:])+z[...,:3]; return I
def bay(a,kabur=14,gelap=.36,pad=50):
    """bayangan lembut dari satu gambar"""
    z=cv2.copyMakeBorder(a[...,3],pad,pad,pad,pad,cv2.BORDER_CONSTANT); z=cv2.GaussianBlur(z,(0,0),kabur)*gelap; o=np.zeros(z.shape+(4,),f32); o[...,:3]=z[...,None]*f32([.13,.08,.05]); o[...,3]=z; return o
class Benda:
    """gambar jadi + bayangannya"""
    def __init__(s,im,kabur=12,gelap=.34): s.a=sm.pra(im) if not isinstance(im,np.ndarray) else im; s.b=bay(s.a,kabur,gelap); s.h,s.w=s.a.shape[:2]
    def ke(s,I,x,y,k=1.,al=1.,rot=0,j=None,geser=(12,17)):
        j=j or (s.w/2,s.h/2); I=tempelT(I,s.b,x+geser[0]*k,y+geser[1]*k,k,al,rot,(j[0]+50,j[1]+50)); return tempelT(I,s.a,x,y,k,al,rot,j)
class Gores:
    """gambar garis yang muncul seperti sedang digambar. baris: [titik, tebal, warna, t0, t1]"""
    def __init__(s,baris,w=W,h=H,benih=6,getar=.7):
        L=Lembar(w,h,benih); s.T=np.full((h,w),99.,f32); s.P=[]
        for p,tb,wr,a,b in baris:
            q=L.r.bit_generator.state; L.garis(p,tb,wr); L.r.bit_generator.state=q; z=np.array(p,float)+L.r.normal(0,1.2,(len(p),2)); g=lambda i:z[min(max(i,0),len(z)-1)]; o=[]
            for i in range(len(z)-1):
                A,B_,D,E=g(i-1),g(i),g(i+1),g(i+2); c1,c2=B_+(D-A)/6,D-(E-B_)/6
                for u in np.linspace(0,1,9)[:-1]: o.append((1-u)**3*B_+3*(1-u)**2*u*c1+3*(1-u)*u*u*c2+u**3*D)
            o=np.array(o+[z[-1]]); pj=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; tt=a+(b-a)*pj/max(1e-6,pj[-1]); s.P.append((tt,o))
            for i in range(len(o)-1): m=np.zeros((h,w),np.uint8) if 0 else None; s._cap(o[i],o[i+1],tb+9,tt[i])
        s.a=sm.pra(L.getar(getar,12).pil())
    def _cap(s,p,q,tb,t):
        x0,y0=np.floor(np.minimum(p,q)-tb).astype(int); x1,y1=np.ceil(np.maximum(p,q)+tb).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(s.T.shape[1],x1),min(s.T.shape[0],y1)
        if x1<=x0 or y1<=y0: return
        m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.line(m,(int(p[0]-x0),int(p[1]-y0)),(int(q[0]-x0),int(q[1]-y0)),1,int(tb)); R=s.T[y0:y1,x0:x1]; R[(m>0)&(R>t)]=t
    def pada(s,t): return s.a*np.clip((t-s.T)/.03,0,1)[...,None]
    def ujung(s,t):
        for tt,o in s.P:
            if t<=tt[-1]: return np.array([np.interp(t,tt,o[:,0]),np.interp(t,tt,o[:,1])])
        return s.P[-1][1][-1]
def menyala(a,denyut=1.,lebar=11):
    """garis merah + cahayanya"""
    h,w=a.shape[:2]; g=cv2.resize(cv2.GaussianBlur(cv2.resize(cv2.dilate(a[...,3],np.ones((9,9))),(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),lebar),(w,h))*denyut; return g
def cahaya_merah(I,g,k=1.): g=np.clip(g*k,0,.85)[...,None]; return I*(1-g*.55)+f32([1.,.30,.20])*g*.62
# mendidih: garis hidup, berganti 8 kali sedetik
_bx=[(XX+derau(H,W,15,60+i)*1.05).astype(f32) for i in range(3)]; _by=[(YY+derau(H,W,15,70+i)*1.05).astype(f32) for i in range(3)]
def didih(I,t): i=int(t*8)%3; return cv2.remap(I,_bx[i],_by[i],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def kam(I,z,fx,fy,dx=0,dy=0): return cv2.warpAffine(I,f32([[z,0,W/2-z*fx+dx],[0,z,H/2-z*fy+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def sprT(a): im=a; return a[tuple(slice(*b) for b in ((np.where(a[...,3].max(1)>.02)[0][[0,-1]]+[0,1]),(np.where(a[...,3].max(0)>.02)[0][[0,-1]]+[0,1])))]
def label(t,u,warna='#FFF7E2',teks='#1A1817'):
    I=Image.new('RGBA',(1500,360),(0,0,0,0)); f=fon(u); b=f.getbbox(t); w,h=b[2]-b[0]+110,u+44; L=Lembar(w+40,h+40,int(u)); L.bentuk([(20,24),(w+14,18),(w+4,h*.55),(w+18,h+18),(24,h+22),(32,h*.5)],warna,11,lurus=True); z=L.getar(.8,10).pil(); tulis(z,t,z.width/2,z.height/2,u,teks); return Benda(z,8,.3)
from functools import lru_cache
# =============================================================== pensil dan tangan
@lru_cache(None)
def PEN(): im=sm.pensil_baru(1900,150); return Benda(im,18,.34),(26*2+1900,35*2+75)          # gambar, titik ujung arang
def pegang(I,x,y,rot,k=.62,tangan=1,al=1.):
    """pensil dengan ujung arang di (x,y). rot = arah batang dari ujung, dalam radian"""
    b,(ux,uy)=PEN(); I=b.ke(I,x,y,k,al,rot+math.pi,(ux,uy),(16,24))
    if tangan:
        d=np.array([math.cos(rot),math.sin(rot)]); p=np.array([x,y])+d*k*640; T=TANGAN(); I=T.ke(I,p[0],p[1],k*1.18,al,0,(210,190),(14,20))
    return I
@lru_cache(None)
def TANGAN():
    """kepalan dan lengan telanjang, keluar dari balik jubah"""
    L=Lembar(1000,1100,14); tabung(L,[(230,215),(420,470),(700,820),(960,1180)],'#F3C585',150,17); k=[(110,150),(150,95),(230,80),(300,110),(330,180),(310,265),(235,300),(150,280),(108,225)]; warnai(L,k,'#F3C585',luber=0,dasar=.9); L.bentuk(k,None,17,goyang=0)
    for a in([(150,112),(196,142),(212,186)],[(212,92),(252,128),(262,172)],[(120,168),(160,188),(178,226)]): L.garis(a,12,goyang=0)
    return Benda(L.getar(.7,13).pil(),14,.32)
# =============================================================== 1. Semeru
@lru_cache(None)
def LTR1():
    I=polos(W,H,'#FFC861',4,5,.18); L=Lembar(W,H,9)
    for i in range(22): a=i*2*np.pi/22+.05; L.bentuk([(960,560),(960+1500*math.cos(a),560+1500*math.sin(a)),(960+1500*math.cos(a+.14),560+1500*math.sin(a+.14))],'#FFDB8C',0,lurus=True)
    m=L.a[...,3]; n=np.clip(1+derau(H,W,2,5)*.12+derau(H,W,9,6)*.10,.6,1.1); L.a*=n[...,None]; I.alpha_composite(L.pil()); return rgb(I)
@lru_cache(None)
def LBL(t,u,w='#FFF7E2'): return label(t,u,w)
def s1(t):
    I=LTR1(); r=cv2.getRotationMatrix2D((960,560),t*5,1.06+.03*t); I=cv2.warpAffine(I,r,(W,H),borderMode=cv2.BORDER_REFLECT); m=lewat(t/.42); a=sm.depan(t,'kedip' if .95<t<1.08 else 'biasa',angin=.8); h,w=a.shape[:2]; k=1.18+.05*t
    I=tempelT(I,bay(a,16,.32),960+20,1330+900*(1-m)+26,k,1,0,(sm.DX+50,sm.DY+50)); I=tempelT(I,a,960,1330+900*(1-m),k,1,0,(sm.DX,sm.DY))
    q=lewat((t-.42)/.34); I=LBL('SEMERU',150,'#FFF7E2').ke(I,-420+800*q,840,1,1,-.05); q=lewat((t-.62)/.34); return LBL('pelukis, 19 tahun',64,'#1F2A2A' if 0 else '#F7E3B0').ke(I,-420+820*q,968,1,1,-.03)
# =============================================================== 2. pensilnya
@lru_cache(None)
def LTR2(): return rgb(polos(W,H,'#F7EDD3',5,4,.1))
@lru_cache(None)
def PB(): im=sm.pensil_baru(1574*1.0,76*1.0); return Benda(im,12,.3),(im.width,im.height)
def s2(t):   # t mutlak
    I=LTR2().copy(); g=ss(3.42,4.0,t); b,(w,h)=PB(); n=lewat((t-1.72)/.4)
    # garis ukur tinggi
    q=ss(2.0,2.5,t)*(1-g)
    if q>0:
        for y in(162,968): cv2.line(I,(420,y),(int(420+1010*q),y),(.62,.50,.36),5,cv2.LINE_AA)
        for x in range(440,int(420+1010*q),46): cv2.line(I,(x+26,162),(x+36,162),tuple(map(float,I[130,x])),7); cv2.line(I,(x+26,968),(x+36,968),tuple(map(float,I[130,x])),7)
    a=sm.depan(t,'kedip' if 2.75<t<2.88 else 'biasa',pensil=False,angin=.6); I=tempelT(I,bay(a,14,.3),700-1300*g+16,968+20,.905,1,0,(sm.DX+50,sm.DY+50)); I=tempelT(I,a,700-1300*g,968,.905,1,0,(sm.DX,sm.DY))
    z=ss(3.45,4.05,t); rot=math.radians(90)*(1-z)+math.radians(-3)*z; k=(.545*n)*(1-z)+1.06*z; x,y=1130*(1-z)+965*z,565*(1-z)+520*z+8*math.sin(t*2)*z; rot+=.25*(1-n)
    I=b.ke(I,x,y,k,1,rot+(math.pi if 0 else 0),(w/2,h/2))
    c,s=math.cos(rot),math.sin(rot); tt=lambda u:(x+c*k*(u-w/2),y+s*k*(u-w/2))
    for i,(u,lx,ly,A,B,t0,w1) in enumerate(((1555,1560,800,'UJUNG','menggambar',4.10,'#FFE9B0'),(900,960,250,'BATANG','menangkis',4.62,'#F7D9B4'),(60,330,800,'PENGHAPUS','? ? ?',5.18,'#F9C3CC'))):
        m=lewat((t-t0)/.32)
        if t>t0:
            px,py=tt(u); py+=(12 if i==0 else 46) if ly>500 else -46; e=(int(px+(lx-px)*min(1,m)),int(py+(ly-(70 if ly>500 else -70)-py)*min(1,m))); cv2.line(I,(int(px),int(py)),e,(.10,.09,.09),9,cv2.LINE_AA); cv2.circle(I,(int(px),int(py)),13,(.10,.09,.09),-1,cv2.LINE_AA)
            I=LBL(A,84,w1).ke(I,lx,ly,max(.01,m),1,-.03+.02*i); I=LBL(B,56).ke(I,lx+18,ly+98,max(.01,lewat((t-t0-.14)/.3)),1,.015)
    return I
# =============================================================== 3. yang disembunyikan muncul merah
@lru_cache(None)
def KRT():
    """kucing dan karpet: contoh paling gampang"""
    A=[]; g=lambda p,tb,a,b,w=HITAM:A.append([p,tb,w,a,b]); o=6.22
    g([(150,850),(700,846),(1300,853),(1800,848)],10,o,o+.22)
    K=[(560,846),(640,806),(740,770),(840,676),(960,610),(1080,622),(1180,700),(1270,786),(1350,810),(1420,846)]; g(K,14,o+.2,o+.52); g([(560,846),(600,900),(980,918),(1380,900),(1420,846)],14,o+.5,o+.74)
    for i,x in enumerate(range(620,1390,64)): g([(x,902),(x-6,934)],8,o+.72+i*.012,o+.76+i*.012)
    g([(690,848),(760,826),(820,790)],8,o+.8,o+.88); g([(1190,790),(1250,830),(1300,848)],8,o+.88,o+.95)
    c=1560; g([(c-70,846),(c-104,760),(c-84,650),(c-60,600)],13,o+.9,o+1.02); g([(c+70,846),(c+104,760),(c+84,650),(c+60,600)],13,o+1.0,o+1.12); g([(c-70,846),(c,852),(c+70,846)],13,o+1.1,o+1.16)
    g([(c-88,600),(c-112,520),(c-96,430),(c-44,470),(c,462),(c+44,470),(c+96,430),(c+112,520),(c+88,600),(c,640),(c-88,600)],13,o+1.14,o+1.46); g([(c+96,800),(c+190,780),(c+210,690),(c+168,640)],13,o+1.44,o+1.56)
    for s in(-1,1): g([(c+s*52,542),(c+s*36,530),(c+s*20,542)],9,o+1.54,o+1.60); g([(c+s*60,588),(c+s*140,576)],6,o+1.62,o+1.68); g([(c+s*60,602),(c+s*138,612)],6,o+1.66,o+1.72)
    g([(c-16,576),(c,588),(c+16,576)],9,o+1.6,o+1.66); g([(c-26,604),(c-6,612),(c,592),(c+6,612),(c+26,604)],8,o+1.7,o+1.78)
    return Gores(A)
@lru_cache(None)
def VAS():
    R='#D8281F'; A=[]; g=lambda p,a,b,tb=13:A.append([p,tb,R,a,b]); o=9.42
    g([(872,846),(836,790),(838,730),(872,692),(908,722),(930,690),(962,726),(994,692),(1010,736),(1008,796),(970,846),(872,846)],o,o+.24)          # badan vas, tepinya pecah
    g([(1046,826),(1032,776),(1064,748),(1052,712),(1036,690),(1108,676),(1116,706),(1098,730),(1118,762),(1140,800),(1112,836),(1046,826)],o+.22,o+.44)          # leher vas
    g([(858,776),(900,790),(944,776),(990,788)],o+.42,o+.50,9); g([(884,812),(926,822),(968,812)],o+.48,o+.54,9); g([(1042,694),(1076,704),(1110,692)],o+.52,o+.58,9)
    return Gores(A,benih=8)
@lru_cache(None)
def VASN(): return menyala(VAS().a)
def s3(t):
    I=LTR2().copy(); K=KRT(); a=K.pada(t); I=I*(1-a[...,3:])+a[...,:3]
    if t<8.05: x,y=K.ujung(t); I=pegang(I,x,y,math.radians(-52)+.05*math.sin(t*14),.62)
    elif t<9.3: q=ss(8.05,8.5,t); x,y=K.ujung(9); I=pegang(I,x+260*q,y-120*q-0*q,math.radians(-52),.62); 
    if t>9.2:
        V=VAS(); q=ss(9.42,10.0,t); I=cahaya_merah(I,VASN(),q*(1.0+.22*math.sin(t*9))); a=V.pada(t); I=I*(1-a[...,3:])+a[...,:3]
        if t<10.02: x,y=V.ujung(max(9.42,t)); qq=1-ss(9.2,9.42,t); I=pegang(I,x+300*qq,y-160*qq,math.radians(-52)+.05*math.sin(t*14),.62)
        if t>10.05:                                                        # kucingnya keringat dingin
            for i,(dx,t0) in enumerate(((-150,10.05),(150,10.18))): u=np.clip((t-t0)/.25,0,1); y=470+60*((t-t0)%.9)*(t>t0); cv2.ellipse(I,(1560+dx,int(y)),(int(13*u)+1,int(20*u)+1),0,0,360,(.10,.09,.09),-1,cv2.LINE_AA); cv2.ellipse(I,(1560+dx,int(y)),(int(8*u)+1,int(14*u)+1),0,0,360,(.45,.76,.92),-1,cv2.LINE_AA)
            I=LBL('MERAH = DISEMBUNYIKAN',92).ke(I,960,250,max(.01,lewat((t-10.05)/.32)),1,-.025)
    z=1.0+.035*ss(6.2,9.3,t)+.10*ss(9.3,10.9,t); return kam(I,z,960+60*ss(9.3,10.9,t),540+70*ss(9.3,10.9,t))
# =============================================================== 4. danaunya tiap tahun
def lukisan(w,h,langit,air,tanah,benih,hujan=0,malam=0,kosong=1):
    """lukisan danau. Gunungnya sengaja nggak digambar: kertasnya dibiarkan kosong"""
    L=Lembar(w,h,benih); s=w/900; g=lambda p:[(x*s,y*s) for x,y in p]; L.bentuk(g([(0,0),(900,0),(900,560),(0,560)]),'#FFF9E8',0,lurus=True)
    lg=g([(0,0),(900,0),(900,330),(0,330)]); warnai(L,lg,langit,sudut=-10,jarak=17*s,tebal=22*s,luber=0,lurus=True,dasar=.72); (L.elips(180*s,96*s,46*s,46*s,'#FFF3C4' if malam else '#FFE27A',9*s))
    G=g(GN); m=topeng(L,G,True); 
    if kosong: L.tindih(np.dstack([m*k for k in hx('#FFF9E8')]+[m]).astype(f32))
    warnai(L,g([(0,326),(900,326),(900,560),(0,560)]),air,sudut=4,jarak=16*s,tebal=21*s,luber=0,lurus=True,dasar=.72); warnai(L,g([(0,300),(150,286),(330,304),(520,292),(700,306),(900,290),(900,342),(0,342)]),tanah,sudut=20,jarak=13*s,tebal=17*s,luber=0,dasar=.8); L.garis(g([(0,300),(150,286),(330,304),(520,292),(700,306),(900,290)]),8*s,goyang=0); L.garis(g([(0,342),(450,346),(900,341)]),8*s,goyang=0)
    for x,y,q in((120,420,70),(330,470,90),(620,410,80),(760,500,70),(480,520,60),(180,520,50)): L.garis(g([(x-q,y),(x-q/3,y-8),(x+q/3,y+5),(x+q,y-3)]),7*s,(1,1,1),alfa=.75)
    if hujan: [L.garis(g([(x,y),(x-14,y+44)]),5*s,'#4F7FB0',goyang=0) for x,y in zip(L.r.uniform(20,880,60),L.r.uniform(0,500,60))]
    return L
GN=[(330,304),(440,190),(520,96),(560,60),(600,72),(636,58),(690,120),(770,214),(870,300),(700,306),(520,292)]
def bingkai_kanvas(L,w,h,tahun=None):
    F=Lembar(w+70,h+(150 if tahun else 70),4); q=[(20,20),(w+50,20),(w+50,h+(130 if tahun else 50)),(20,h+(130 if tahun else 50))]; warnai(F,q,'#C98F55' if not tahun else '#FFF7E2',sudut=3,luber=0,lurus=True,dasar=.95); z=F.pil(); z.alpha_composite(L.pil(),(35,35)); K=Lembar(z.width,z.height,5); K.bentuk([(35,35),(w+35,35),(w+35,h+35),(35,h+35)],None,10,lurus=True); K.bentuk(q,None,14,lurus=True); z.alpha_composite(K.getar(.7,12).pil())
    if tahun: tulis(z,tahun,z.width/2,h+82,72,'#1A1817')
    return z
WARNA=[('#8FC7E8','#4E9AC4','#8DB463',0,0),('#F7A66B','#D9774F','#A9774A',0,0),('#9FB2BF','#6E8CA0','#7E9A62',1,0),('#F9D27A','#5FB4C9','#B9A04A',0,0),('#41508F','#2F4478','#4B6B52',0,1),('#F3A3B4','#B9789C','#8A7F58',0,0),('#A6D6CE','#4C9C94','#7BAE4E',0,0),('#F59A5C','#A85A48','#8E6640',0,0)]
@lru_cache(None)
def TUMPUK(i): w=WARNA[i%8]; return Benda(bingkai_kanvas(lukisan(840,522,*w[:3],20+i,w[3],w[4]),840,522,f'TAHUN KE-{(1,3,4,6,7,9,10,11)[i]}'),16,.4)
@lru_cache(None)
def MEJA():
    I=polos(W,H,'#A96F42',9,6,.35); L=Lembar(W,H,10)
    for i in range(6): y=i*200+30; L.garis([(-20,y),(W+20,y+4)],9,(.27,.15,.08),lurus=True); [L.garis([(x,y+40+30*k),(x+130,y+66+20*k),(x+260,y+50+26*k)],5,(.45,.26,.14),alfa=.6) for k,x in enumerate(L.r.uniform(0,W-200,4))]
    I.alpha_composite(L.pil()); return rgb(I)
JT=(11.12,11.62,12.08,12.50,12.88,13.24,13.58,13.92); POS=[(700,520,-.10),(1240,580,.08),(880,600,.05),(1130,470,-.06),(760,560,.09),(1200,620,-.04),(900,480,-.07),(970,545,.0)]
def s4(t):
    I=MEJA().copy(); 
    for i,(t0,(x,y,r)) in enumerate(zip(JT,POS)):
        if t>t0-.16: q=np.clip((t-t0+.16)/.16,0,1); k=1.0+.75*(1-q)**2; e=1+.02*math.exp(-(t-t0)*14)*math.sin((t-t0)*40) if t>t0 else 1; I=TUMPUK(i).ke(I,x,y,k*e,min(1,q*6),r+.25*(1-q),geser=(12+60*(1-q),17+90*(1-q)))
    q=ss(14.25,15.0,t); g=6*math.exp(-min((abs(t-u) if t>=u else 9) for u in JT)*18); z=1.0+.02*(t-11.0)+.85*q; o=kam(I,z,960+(1010-960)*q,540+(400-540)*q,g*math.sin(t*90),g*math.cos(t*77))
    if t>14.55:                                                                            # tempat gunung yang kosong
        b=.55+.45*math.sin((t-14.55)*7.5); s=z*840/900; cx,cy=970-840/2-35+35,545-(522+150)/2+35; P=[(W/2+z*(cx+x*840/900-(960+50*q)),H/2+z*(cy+y*840/900-(540-140*q))) for x,y in GN[:9]]; n=0; A=ss(14.55,14.9,t)
        L_=np.array(P); d=np.r_[0,np.cumsum(np.hypot(*np.diff(L_,axis=0).T))]
        for a in np.arange(0,d[-1]*A,52): p=[(int(np.interp(u,d,L_[:,0])),int(np.interp(u,d,L_[:,1]))) for u in(a,min(a+28,d[-1]))]; cv2.line(o,p[0],p[1],(.35,.30,.28),int(9),cv2.LINE_AA)
        px,py=np.mean(L_[[3,5]],0); o=LBL('?',150).ke(o,px,py+190,max(.01,lewat((t-14.85)/.3))*(1+.04*math.sin(t*6)),1,.06)
    return o
# =============================================================== 5-7. gunungnya merah
KW,KH=1640,1020; KS=KW/900; OX,OY=(W-KW)//2,30
@lru_cache(None)
def KNV():
    L=lukisan(KW,KH,'#F7B07E','#5F9FB5','#9C8A55',44); z=bingkai_kanvas(L,KW,KH); I=polos(W,H,'#7E6A5A',9,6,.4); b=Benda(z,22,.5); J=rgb(I); return b.ke(J,OX+KW/2,OY+KH/2)
P_=lambda p:[(OX+x*KS,OY+y*KS) for x,y in p]
GNG=P_([(322,302),(400,232),(470,150),(520,96),(560,62),(598,74),(636,58),(690,120),(730,168),(790,232),(876,300)])
@lru_cache(None)
def GH(): return Gores([[GNG,17,HITAM,18.55,20.05],[P_([(596,90),(590,140),(604,190),(592,250)]),9,HITAM,20.05,20.22],[P_([(640,96),(664,150),(700,200),(724,262)]),9,HITAM,20.2,20.36]],benih=15)
@lru_cache(None)
def GM(): R='#D8281F'; return Gores([[GNG,19,R,20.98,21.45],[P_([(596,90),(590,140),(604,190),(592,250)]),11,R,21.3,21.5],[P_([(640,96),(664,150),(700,200),(724,262)]),11,R,21.35,21.55]],benih=15)
MK=P_([(520,214)])[0]
@lru_cache(None)
def NAIK(): R='#D8281F'; return Gores([[P_([(300,470),(340,440),(318,400),(372,372),(352,334),(398,306),(420,268),(462,252),(452,226),(500,212),(520,214)]),19,R,22.72,24.95]],benih=16)
@lru_cache(None)
def GMN(): return menyala(GM().a)
@lru_cache(None)
def NKN(): return menyala(NAIK().a)
@lru_cache(None)
def NIS(): im=Image.open(A+'benda/nisan.png').convert('RGBA'); im=im.crop(im.getbbox()); im=im.resize((330,round(330*im.height/im.width)),Image.LANCZOS); return Benda(im,9,.35)
@lru_cache(None)
def LBG():
    """coretan merah besar di bawah makam: ada yang disembunyikan"""
    x,y=MK[0]+20,MK[1]+128; p=[]
    for i in range(34): a=-1.5+i*.62; R=30+i*7.4; p.append((x+R*1.18*math.cos(a),y+min(R*.46,118)*math.sin(a)+R*.02))
    return Gores([[p,16,'#D8281F',27.75,29.25]],benih=18)
@lru_cache(None)
def LBN(): return menyala(LBG().a,1,14)
@lru_cache(None)
def GELAP(): return np.clip(np.hypot((XX-MK[0])/760,(YY-MK[1])/560),0,1)[...,None]**1.3
def kanvas(t):
    I=KNV().copy(); a=GH().pada(t)
    if t<21.6: I=I*(1-a[...,3:])+a[...,:3]
    if t>20.9:
        q=ss(20.98,21.5,t); I=cahaya_merah(I,GMN(),q*(.9+.2*math.sin(t*8))*(1-.55*ss(22.7,23.6,t))); b=GM().pada(t); I=I*(1-b[...,3:])+b[...,:3]
    if t>22.7: q=ss(22.72,24.9,t); w=np.clip((t-NAIK().T)/.25,0,1); I=cahaya_merah(I,NKN()*cv2.GaussianBlur(cv2.resize(w,(W//8,H//8)),(0,0),5).repeat(8,0).repeat(8,1),1.0+.2*math.sin(t*8)); b=NAIK().pada(t); I=I*(1-b[...,3:])+b[...,:3]
    if t>24.75:
        m=lewat((t-24.8)/.35); I=NIS().ke(I,MK[0]+30,MK[1]-44,max(.01,m)*1.0)
    if t>27.4:                                                                               # sesuatu yang besar di bawahnya
        q=ss(27.6,29.3,t); I=I*(1-q*(.16+.42*GELAP())); r=np.hypot((XX-MK[0]-20)/(360*q+40),(YY-MK[1]-110*q)/(230*q+30)); g=np.exp(-r**2*1.3)*ss(MK[1]-70,MK[1]+50,YY)*(.55+.2*math.sin(t*6.5))*q; I=cahaya_merah(I,g.astype(f32),1.15); u=np.clip((t-LBG().T)/.2,0,1); I=cahaya_merah(I,LBN()*cv2.resize(u,(W,H)),1.0+.2*math.sin(t*7)); b=LBG().pada(t); I=I*(1-b[...,3:])+b[...,:3]; I=NIS().ke(I,MK[0]+30+q*3*math.sin(t*47),MK[1]-44+q*2*math.sin(t*41)); 
    return I
def s5(t):
    I=kanvas(t); G=GH(); p0=np.array(GNG[0])
    if t<21.0:
        if t<18.55:                                                                          # ragu: mendekat, berhenti, gemetar
            q=ss(16.25,17.0,t); r=ss(17.2,17.5,t)*(1-ss(18.35,18.55,t)); u=ss(17.35,17.75,t)-ss(18.2,18.5,t); x,y=p0+np.array([520*(1-q)+34*u,-420*(1-q)-52*u]); x+=r*5*math.sin(t*39); y+=r*4*math.sin(t*46)
        else: x,y=G.ujung(t)
        I=pegang(I,x,y,math.radians(-46)+.05*math.sin(t*12)*(t>18.55),.74)
    else: q=ss(21.0,21.25,t); x,y=G.ujung(20.36); I=pegang(I,x+760*q,y-620*q,math.radians(-46)+.3*q,.74)
    z=1.0+.16*ss(16.1,18.4,t)-.10*ss(18.5,20.2,t)+.09*ss(20.9,21.3,t); fx=960-250*ss(16.1,18.2,t)+250*ss(18.5,20.0,t); g=9*math.exp(-(t-20.98)*5)*(t>20.98); return kam(I,z,fx,540-0*z,g*math.sin(t*80),g*math.cos(t*71))
@lru_cache(None)
def LTR6():
    I=polos(W,H,'#5A2A30',4,6,.4); return rgb(I)
def s6(t):   # wajahnya kena cahaya merah
    u=t-21.72; I=LTR6().copy(); g=np.exp(-(((XX-200)/900)**2+((YY-1000)/700)**2))[...,None]; I+=g*f32([.62,.10,.06])*(1+.12*math.sin(t*9)); a=sm.depan(t,'lebar',angin=.9,pensil=False,miring=-2.); k=2.05+.10*u; al=a[...,3:]; h,w=al.shape[:2]; sh=cv2.GaussianBlur(cv2.warpAffine(a[...,3],f32([[1,0,15],[0,1,-9]]),(w,h)),(0,0),7); rim=np.clip(a[...,3]*(1-sh),0,1)[...,None]
    c=np.dstack([np.clip(a[...,:3]*f32([.98,.76,.74])+rim*f32([1.,.18,.10])*.8,0,al),al]).astype(f32); m=lewat(u/.22,2.2); return tempelT(I,c,960+6*math.sin(t*50)*math.exp(-u*7),1880-60*m,k,1,0,(sm.DX,sm.DY))
def s7(t):
    I=kanvas(t); q=ss(22.7,24.9,t); o=NAIK().ujung(min(max(t,22.72),24.95)); z=1.18+.50*q+.30*ss(24.9,27.2,t)+.10*ss(27.6,29.6,t); fx=lerp(620,o[0],.75*ss(22.7,23.2,t)); fy=lerp(700,o[1],.72*ss(22.7,23.2,t)); g=5*ss(28.0,29.2,t); 
    if t>24.95: k=ss(24.95,25.8,t); fx,fy=lerp(fx,MK[0]+60,k),lerp(fy,MK[1]+10+60*ss(27.6,29.4,t),k)
    m=.5/z; fx=min(max(fx,W*m),W*(1-m)); fy=min(max(fy,H*m),H*(1-m)); return kam(I,z,fx,fy,g*math.sin(t*60),g*math.cos(t*53))
lerp=lambda a,b,q:a+(b-a)*q
# =============================================================== 8. malam ini
@lru_cache(None)
def MLM():
    I=polos(W,H,'#27345F',12,5,.2); L=Lembar(W,H,50); r=L.r
    for y0,y1,w,al in((0,300,'#1D2850',.8),(560,760,'#4A4A80',.75),(700,860,'#77608C',.65)): n=Lembar(W,H,int(y0)+3); n.arsir((-260,y0,W+260,y1),sudut=-6,jarak=22,warna=w,tebal=27,kuat=.6,alfa=al); L.tindih(n.a)
    for i in range(70): x,y,q=r.uniform(0,W),r.uniform(0,620),r.uniform(2,5.5); L.elips(x,y,q,q,'#FFF3C4',0,alfa=.9)
    L.elips(330,210,84,84,'#FFF1C2',11); L.elips(300,190,17,13,'#EAD9A0',0); L.elips(356,238,22,16,'#EAD9A0',0)
    g=[(520,900),(760,700),(960,470),(1090,330),(1150,276),(1200,296),(1258,268),(1340,372),(1480,570),(1660,740),(1960,900)]; warnai(L,g,'#3E3A66',sudut=58,jarak=22,tebal=27,luber=0,lurus=True,dasar=.85); L.bentuk(g,None,13,lurus=True,tutup=False)
    for a in([(1208,330),(1196,430),(1226,540),(1204,650)],[(1290,370),(1330,470),(1400,590)],[(1120,360),(1070,480),(990,610)]): L.garis(a,9)
    I.alpha_composite(L.getar(.7,13).pil()); return rgb(I)
@lru_cache(None)
def TNH():
    L=Lembar(W+200,H,52); p=[(-20,860),(300,836),(700,858),(1100,832),(1500,850),(2140,828),(2140,1100),(-20,1100)]; warnai(L,p,'#3F5A46',sudut=12,jarak=20,tebal=25,luber=0,dasar=.85); L.bentuk(p,None,13)
    j=[(830,848),(950,846),(1290,1100),(430,1100)]; warnai(L,j,'#8A7256',sudut=80,jarak=18,tebal=22,luber=0,dasar=.8); L.garis([(830,848),(430,1100)],11); L.garis([(950,846),(1290,1100)],11)
    for x,y in zip(L.r.uniform(0,W+200,90),L.r.uniform(880,1070,90)):
        if not 880-(y-846)*1.8<x<900+(y-846)*1.7: L.garis([(x-12,y),(x-18,y-34)],7); L.garis([(x,y),(x+2,y-44)],7); L.garis([(x+12,y),(x+22,y-32)],7)
    return sm.pra(L.getar(.7,12).pil())
JM=[(1010,850),(1080,800),(1040,740),(1130,690),(1100,630),(1190,590),(1170,530),(1215,480)]
@lru_cache(None)
def MRM(): return Gores([[JM,15,'#D8281F',0,1]],benih=17)
@lru_cache(None)
def MRN(): return menyala(MRM().a,1,14)
def s8(t):
    u=t-29.92; I=MLM().copy(); d=1.0+.2*math.sin(t*5); I=cahaya_merah(I,MRN(),1.25*d); a=MRM().a; I=I*(1-a[...,3:])+a[...,:3]; r=np.hypot((XX-1215)/90,(YY-474)/60); I=cahaya_merah(I,np.exp(-r**2).astype(f32),.9*d); I=kam(I,1.03+.035*u,1000,560); z=1.03+.035*u
    I=tempelT(I,TNH(),W/2,H/2+10,z*1.03); q=np.clip(u/2.9,0,1); y=lerp(1290,1010,q**.8); k=lerp(1.42,.70,q**.8); x=lerp(700,730,q); b=sm.belakang(t,(u*1.55)%1,.9); al=b[...,3:]
    c=np.dstack([np.clip(b[...,:3]*f32([.74,.74,1.02])+0,0,al),al]).astype(f32); I=tempelT(I,bay(b,18,.4),x+20,y+14,k,1,0,(sm.KX+50,sm.KY+50)); I=tempelT(I,c,x,y,k,1,0,(sm.KX,sm.KY)); return I
# =============================================================== susunan
BAB=[(0,s1),(1.72,s2),(6.22,s3),(10.98,s4),(16.0,s5),(21.72,s6),(22.66,s7),(29.92,s8)]
def robek(A_,B_,q,benih):
    """pindah gambar: kertas disibak dari kanan ke kiri"""
    n=derau(H,W,40,benih)*16+derau(H,W,7,benih+1)*4; e=W*(1.12-1.26*q)+YY*.12-60+n; a=np.clip(XX-e,0,1)[...,None]; tp=np.clip(1-np.abs(XX-e-11)/13,0,1)[...,None]; sh=np.clip(1-(e-XX)/60,0,1)*(XX<e)*.35; return (A_*(1-sh[...,None]))*(1-a)*(1-tp)+B_*a*(1-tp)+tp*f32([.99,.96,.88])
def bingkai(n):
    t=n/FPS; i=max(k for k,(a,_) in enumerate(BAB) if t>=a); I=BAB[i][1](t)
    if i in(2,3,4) and t-BAB[i][0]<.26: I=robek(BAB[i-1][1](BAB[i][0]-.001) if i!=4 else s4(15.98),I,(t-BAB[i][0])/.26,90+i)
    I=didih(np.ascontiguousarray(I.astype(f32)),t)
    if i in(5,6,1) and t-BAB[i][0]<.10: I=I+(1-I)*.55*(1-(t-BAB[i][0])/.10)*(0 if i==1 else 1)
    if i==7 and t-29.92<.35: I=I*ss(0,.35,t-29.92+.05)
    if t<.12: I=I+(1-I)*(1-t/.12)*.8
    if t>32.75: I=I*(1-.0*ss(32.75,33,t))
    return (np.clip(I,0,1)*255+.5).astype(np.uint8)
def foto(L):
    for t in L: cv2.imwrite(f'g_{t}.jpg',bingkai(int(round(float(t)*FPS)))[...,::-1],[1,90])
def bagian(a,b,o):
    if os.path.exists(o): return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-f','mp4',o+'.tmp'],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(bingkai(n).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp',o)
if __name__=='__main__':
    if sys.argv[1]=='foto': foto(sys.argv[2:])
    else:
        N=int(DUR*FPS); os.makedirs('ptg2',exist_ok=True); k,m=int(sys.argv[2]),int(sys.argv[3])
        for i,a in enumerate(range(0,N,60)):
            if i%m==k: bagian(a,min(N,a+60),f'ptg2/{i:02d}.mp4'); print(i,flush=True)
