"""Adegan 3: Topi yang kebesaran (32 detik).
Foto: KODE=... python3 adegan3.py foto 2 8 ... | Klip: python3 adegan3.py 0 240 v0.mp4 (jalankan siapkan3.py dulu)"""
import os,sys,math,json,functools,subprocess; SINI=os.path.dirname(os.path.abspath(__file__)); KODE=os.path.abspath(os.environ.get('KODE',os.path.join(SINI,'../../kode'))); PWD0=os.getcwd()
sys.path.insert(0,KODE+'/adegan'); os.chdir(KODE+'/adegan'); import numpy as np,cv2,film as f; os.chdir(PWD0); import panggung as g
from panggung import W,H,FPS,XX,YY,ss,A,f32,Tm,Sm,Rm,putar,ke,Z0,Tempat,tumpuk,bayang
g.GR.update(json.load(open(g.PS+'goresan3.json'))); SERI=json.load(open(g.PS+'seri3.json'))
DUR=32.; C1,C2,C3,C4,C5,C6,C7=3.75,7.3,11.65,14.55,17.55,20.8,25.85   # potongan: anyam, kebesaran, jahit, pintu, danau, adik, buku, pura-pura marah
SK=(-150,40,1500,1500); TK=(-1080,-820,2100,1020); JINGGA=(1.,.60,.22); T={}
def tempat(n):
    if n not in T: T[n]=Tempat(SINI+f'/lapisan/{n}.npz')
    return T[n]
def hangat(I,k=.20): l=I.mean(2,keepdims=True); return I*(1-k)*A(1.05,.99,.90)+l*A(1.26,.88,.50)*k
def kedip(t,*w): return any(abs(t-q)<.07 for q in w)
def halus(x): x=float(np.clip(x,0,1)); return x*x*(3-2*x)
def S01(a,b,t): return float(ss(a,b,t))
def pegas(t,t0,a=1.,w=20,r=6): return a*math.exp(-(t-t0)*r)*math.sin((t-t0)*w) if t>t0 else 0.
# ---------------- potongan gambar yang dipangkas ke isinya, supaya hemat memori
@functools.lru_cache(maxsize=160)
def pangkas(n,sk,c):
    a,k=g.lembar.__wrapped__(n,sk,*c); y,x=np.where(a[...,3]>.004); y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1; b=a[max(y0-1,0):y1+1,max(x0-1,0):x1+1].copy(); return cv2.copyMakeBorder(b,2,2,2,2,cv2.BORDER_CONSTANT),k,max(x0-1,0)-2,max(y0-1,0)-2
class Boneka(g.Boneka):
    def pasang(s,I,n,M,kuat=None,topeng=None,kt=None,al=1.,ppm=None):
        c=s.c if kuat is None else s.c[:3]+(kuat,); p_=s.ppm if ppm is None else ppm; sk=math.ceil(p_*1.05*10)/10 if p_>.12 else p_*1.05; a,k,ox,oy=pangkas(n,max(sk,.05),c); kt=kt or s.kt; m=M@Tm(kt[0],kt[1])@Sm(1/k)@Tm(ox,oy); h,w=a.shape[:2]
        if topeng is not None: t=topeng(k); q=np.zeros((h,w),f32); X0,Y0=max(ox,0),max(oy,0); X1,Y1=min(ox+w,t.shape[1]),min(oy+h,t.shape[0]); q[Y0-oy:Y1-oy,X0-ox:X1-ox]=t[Y0:Y1,X0:X1]; a=a*q[...,None]
        p=np.array([ke(m,x,y) for x,y in((0,0),(w,0),(0,h),(w,h))]); x0,y0=np.floor(p.min(0)).astype(int)-1; x1,y1=np.ceil(p.max(0)).astype(int)+2; x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
        if x1<=x0 or y1<=y0: return I
        L=cv2.warpAffine(a,(Tm(-x0,-y0)@m)[:2].astype(f32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*al; q=np.s_[y0:y1,x0:x1]; I[q]=I[q]*(1-L[...,3:])+L[...,:3]; return I
def lengan(B,I,nama,M,u,sudut=0.):   # lengan bertahap: u 0..1. Hasil juga letak tangan di layar
    n=len(SERI[nama]); i=int(round(np.clip(u,0,1)*(n-1))); b=(480,820) if nama[-1]=='l' else (725,820); N=M@putar(sudut,*b); return B.pasang(I,f'{nama}{i}',N,kuat=0),ke(N,*SERI[nama][i])
def topi(B,I,n,M,x=600,y=640,s=.80,r=-2.,lebar=1.,tinggi=1.): return B.pasang(I,n,M@Tm(x,y)@Rm(math.radians(r))@Sm(s/1.15*lebar,s/1.15*tinggi),kt=TK,ppm=B.ppm*s/1.15)
def bidik(S,w,sx,sy,zm,geser=(0,0,0)):   # arahkan kamera supaya titik dunia w jatuh di (sx,sy)
    S.kamera(0,0,1.,geser); x,y,_=S.titik(*w); S.kamera(x-W/2-(sx-W/2)/zm,y-H/2-(sy-H/2)/zm,zm,geser); return S
def garis(I,p,warna,tebal,al=1.):   # garis tangan di atas gambar
    p=np.asarray(p,f32); x0,y0=np.floor(p.min(0)-tebal-3).astype(int); x1,y1=np.ceil(p.max(0)+tebal+3).astype(int); x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    if x1<=x0 or y1<=y0: return I
    m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.polylines(m,[np.round((p-[x0,y0])*16).astype(np.int32)],False,255,max(1,int(round(tebal))),cv2.LINE_AA,4); a=(m.astype(f32)/255*al)[...,None]; q=np.s_[y0:y1,x0:x1]; I[q]=I[q]*(1-a)+A(*warna)*a; return I
def tanda_kesal(I,x,y,r,t):
    for d in range(4): c,s_=math.cos(d*math.pi/2+.4),math.sin(d*math.pi/2+.4); garis(I,[(x+(c*a_-s_*b_)*r,y+(s_*a_+c*b_)*r) for a_,b_ in((.95,.25),(.35,.35),(.25,.95))],(.11,.09,.09),max(2,.30*r))
    return I
def daun_bayang(I,S,t,ku=.05): X,Y=XX[::8,::8],YY[::8,::8]; w=np.sin((X/S.zm+S.cx)*.010+math.sin(t*.9)*.9+(Y/S.zm)*.006)*np.sin((X/S.zm+S.cx)*.0043-(Y/S.zm)*.011+t*.35); I*=(1+ku*cv2.resize(w.astype(f32),(W,H)))[...,None]; return I
IB=Boneka(SK,1.60/1126,(600,1374),-1,JINGGA); IBD=Boneka(SK,1.60/1126,(600,1426),-1,JINGGA); SM=Boneka(SK,1.218/1090,(600,1326),-1,JINGGA); SMD=Boneka(SK,1.218/1090,(600,1272),-1,JINGGA); LT=Boneka(SK,1.176/1180,(600,1302),-1,JINGGA); LTD=Boneka(SK,1.176/1180,(600,1306),-1,JINGGA); BP=Boneka(SK,1.70/1126,(600,1398),1,JINGGA); SMK=Boneka(SK,1.218/1090,(600,1326),1,JINGGA); SMS=Boneka(SK,1.218/1090,(600,1272),1,JINGGA)
# Ukuran per satuan gambar ikut skala lembar tokoh: Bapak 1, Ibu .94, Semeru Kecil .74, adiknya .66
LZ=.575   # tinggi lantai teras
# ---------------- 1. Ibu menganyam topi, Semeru Kecil menggambarnya
def jerami(I,B,p0,p1):   # seutas jerami dari p0 ke p1 (layar)
    d=np.subtract(p1,p0); L=float(np.hypot(*d)); q=L/472.; return B.pasang(I,'ib3_jerami',Tm(*p0)@Rm(math.atan2(d[1],d[0])+.369)@Sm(max(q,.05)),kuat=0,kt=(-60,-260,560,420),ppm=q)
def ibu_anyam(I,M,t):
    P=1.18; u=(t/P)%1; tarik=S01(.05,.42,u)*(1-S01(.58,.92,u)); n=1+int(t>.75)+int(t>1.75)+int(t>2.7); gt=1.3*math.sin(2*math.pi*t/P)+pegas(t,.75,2.)+pegas(t,1.75,2.)+pegas(t,2.7,2.); N=M@Tm(0,-6*tarik)
    I=IB.pasang(I,'ib3_duduk',M); HT=N@putar(gt,600,1180); I=IB.pasang(I,f'ib3_any{n}',HT); I=IB.pasang(I,'ib3_lengan_l',N@putar(4*math.sin(2*math.pi*t/P+1.2),462,815),kuat=0)
    a=lengan(IB,I,'ib3_ar',N,tarik,3*math.sin(t*5)); h=a[1]; I=jerami(a[0],IB,ke(HT,700,1120),(h[0]+34*IB.ppm,h[1]-30*IB.ppm)); I,_=lengan(IB,I,'ib3_ar',N,tarik,3*math.sin(t*5))
    k='ib3_k_kanan_kedip' if kedip(t,3.2) else 'ib3_k_kanan' if t>2.75 else 'ib3_k_anyam_kedip' if kedip(t,.95,2.2) else 'ib3_k_anyam'; return IB.pasang(I,k,N@putar(1.6*math.sin(t*2.6),600,740))
def anyam(t):
    S=tempat('teras'); e=halus(t/3.9); bidik(S,(-1.0+.50*e,8.0,LZ+.66+.09*e),820+140*e,560,1.52-.32*e,(.22-.30*e,.25-.25*e,0)); I=None
    for i in range(S.n-1): I=tumpuk(I,S.lapis(i,t))
    x,y,p=S.titik(-1.0,8.0,LZ); bayang(I,x,y,.62*p,.5,-1); I=ibu_anyam(I,IB.di(x,y,p,1,1+.006*math.sin(t*2.4)),t)
    x,y,p=S.titik(.22,8.1,LZ); bayang(I,x,y,.5*p,.5,-1); M=SMD.di(x,y,p,1,1+.008*math.sin(t*2.9)); I=SMD.pasang(I,'sk3_duduk',M); I=SMD.pasang(I,'sk3_pangku',M,kuat=0); I=SMD.pasang(I,'sk3_duduk_l',M,kuat=0); gb=math.sin(t*13); I=SMD.pasang(I,'sk3_duduk_r',M@Tm(7*gb,3*math.sin(t*8))@putar(2.5*gb,720,820),kuat=0)
    lh=.7<t<1.5 or t>2.55; I=SMD.pasang(I,'sk2_k_kiri_kedip' if kedip(t,1.1,2.95) and lh else 'sk2_k_kiri' if lh else 'sk2_k_kedip' if kedip(t,2.0) else 'sk2_k_biasa',M@putar(2*math.sin(t*2.3)+(-3 if lh else 3),600,740))
    I=tumpuk(I,S.lapis(S.n-1,t)); daun_bayang(I,S,t); f.debu(I,t,.7); return hangat(I,.10)
# ---------------- 2. Kebesaran
JT,AK,TP=4.02,4.98,6.32   # topi jatuh, topi diangkat, topi ditepuk ibu
def tinggi_topi(t):   # letak tepi topi (satuan gambar): 640 menutup kepala, 505 kelihatan matanya
    if t<JT: return 250+14*math.sin(t*9)
    if t<JT+.17: return 250+(652-250)*((t-JT)/.17)**2
    if t<AK: return 640+pegas(t,JT+.17,34,24,8)
    if t<TP: return 640-138*S01(AK,AK+.24,t)+pegas(t,AK+.24,-12,22,7)
    if t<TP+.10: return 502+(646-502)*((t-TP)/.10)
    return 640+pegas(t,TP+.10,26,26,8)
def kebesaran(t):
    S=tempat('teras'); u=t-C1; e=halus(u/3.6); bidik(S,(-.26,8.0,LZ+.83),960,560,1.17+.07*e,(-.05+.10*e,.12*e,0)); I=None
    for i in range(S.n-1): I=tumpuk(I,S.lapis(i,t))
    y0=tinggi_topi(t); tp=t>JT+.12; a_=S01(AK-.16,AK+.10,t)*(1-S01(TP+.35,TP+.6,t)); tk=pegas(t,JT+.17,1,22,8)+.7*pegas(t,TP+.10,1,24,9)
    # Ibu di kiri, masih duduk
    x,y,p=S.titik(-1.04,8.05,LZ); bayang(I,x,y,.62*p,.5,-1); gl=(t>AK+.25)*abs(math.sin(t*10))*(1-.6*(t>TP+.4)); M=IB.di(x,y-.010*gl*p,p,1,1+.006*math.sin(t*2.4)+.012*gl); I=IB.pasang(I,'ib3_duduk',M); I=IB.pasang(I,'ib3_lengan_l',M,kuat=0)
    # Semeru Kecil
    x2,y2,p2=S.titik(.30,8.0,LZ); bayang(I,x2,y2,.40*p2,.5,-1); N=SM.di(x2,y2,p2,1+.05*tk,1-.07*tk,1.1*math.sin(t*2.2)*(t>AK)); I=SM.pasang(I,'sk3_badan',N)
    ay=(6*math.sin(t*26)*math.exp(-(t-JT-.17)*3) if t>JT+.17 else 0)
    if a_<.02: I,_=lengan(SM,I,'sk3_al',N,0 if tp else .25,ay+3*math.sin(t*4)); I,_=lengan(SM,I,'sk3_ar',N,0 if tp else .25,-ay-3*math.sin(t*4))
    buka=y0<560 and tp; k=('sk2_k_depan' if t<JT-.05 else 'sk2_k_kaget') if not tp else 'sk3_t_kedip' if buka and kedip(t,AK+.42,AK+.62) else 'sk3_t_intip' if buka else 'sk3_t_tawa' if t>TP+.42 else 'sk3_t_o' if t<JT+.55 or t>TP else 'sk3_t_tutup' if t<AK-.05 else 'sk3_t_senyum'
    I=SM.pasang(I,k,N@putar(1.5*math.sin(t*2.4),600,740)); r=-2+(3*math.sin(t*9) if t<JT else 0)+pegas(t,JT+.17,7,17,5)+pegas(t,AK+.2,4,15,5)+pegas(t,TP+.1,5,19,6)
    I=topi(SM,I,'tp3_polos',N,600,y0,.80,r,1+.05*tk,1-.08*tk)
    if a_>=.02:
        for q in('l','r'): nn='sk3_a'+q; I,_=lengan(SM,I,nn,N@Tm(0,(y0-640)*.80*a_),a_)
    # tangan Ibu: memegang topi, lalu menepuknya
    pt=S01(TP-.42,TP-.20,t); tpk=math.sin(math.pi*np.clip((t-TP+.13)/.30,0,1)); u_=1. if t<JT else (1-S01(JT+.10,JT+.40,t))+pt*(1-S01(TP+.40,TP+.75,t)); sd=(-16+3*math.sin(t*9) if t<JT else -4)+(-14*pt*(1-S01(TP+.4,TP+.7,t))+30*tpk if t>TP-.5 else 0); I,_=lengan(IB,I,'ib3_np',M,u_,sd)
    k='ib3_k_kanan' if t<JT+.45 else 'ib3_k_kanan_kedip' if kedip(t,4.75) else 'ib3_k_geli' if t<AK+.25 else 'ib3_k_tawa'; I=IB.pasang(I,k,M@putar(1.6*math.sin(t*2.6)+2.6*gl*math.sin(t*10)+(3 if t>TP-.3 else 0),600,740))
    for t0,n in((JT+.17,9),(TP+.10,6)):   # serpihan jerami
        q=t-t0
        if 0<q<.8:
            for i in range(n): d=(i/(n-1)-.5)*2; vx,vy=d*(.85+.3*math.sin(i*7)),-1.15-.5*math.cos(i*5); cx,cy=ke(N,600+d*330,620); X=cx+vx*q*p2; Y=cy+(vy*q+1.9*q*q)*p2; an=i*2+q*9; l=.05*p2; garis(I,[(X-math.cos(an)*l,Y-math.sin(an)*l),(X+math.cos(an)*l,Y+math.sin(an)*l)],(.10,.09,.09),.030*p2,1-S01(.55,.8,q)); garis(I,[(X-math.cos(an)*l,Y-math.sin(an)*l),(X+math.cos(an)*l,Y+math.sin(an)*l)],(1.,.80,.33),.013*p2,1-S01(.55,.8,q))
    I=tumpuk(I,S.lapis(S.n-1,t)); daun_bayang(I,S,t); f.debu(I,t,.7); return hangat(I,.10)
# ---------------- 3. Bapak menjahit kain merah putih
J0,JP,JN,JS=7.62,.545,6,10.90   # mulai jahit, lama satu tusukan, jumlah tusukan, selesai
TK_=[(806,250),(794,175),(800,108),(890,92),(975,80),(990,150),(1008,228)]   # titik tusuk di tepi tambalan (piksel topi.png)
def di_topi(x,y): return 610+(x-897)*.5,1246+(y-675)*.5
def jahit(t):
    S=tempat('balai'); u=t-C2; e=halus((u-.35)/2.0); m=S01(JS-.15,JS+.6,t); z=2.45-1.20*e+.04*m; bidik(S,(4.16+.42*e,9.12,.625+.58+.26*e),960-20*(1-e),520+45*e,z,(-.05+.14*u/4.35,0,0)); I=None
    for i in range(S.n): I=tumpuk(I,S.lapis(i,t))
    x,y,p=S.titik(4.12,9.12,.625); xs,ys,ps=S.titik(5.20,9.40,.61); sel=t>JS
    # Semeru Kecil menunggu di belakang balai
    lo=abs(math.sin((t-JS)*8))*.10*sel*(1-.5*S01(JS+.5,JS+.9,t)); M=SM.di(xs,ys-lo*ps,ps,1,1+.010*math.sin(t*2.8)+(.02*math.sin(t*9) if not sel else 0)); bayang(I,xs,ys,.38*ps,.4,1); I=SM.pasang(I,'sk3_badan',M); ag=S01(JS,JS+.16,t)
    I,_=lengan(SM,I,'sk3_al',M,ag,(8*math.sin(t*16) if sel else 2*math.sin(t*3))); I,_=lengan(SM,I,'sk3_ar',M,ag,(-8*math.sin(t*16) if sel else -2*math.sin(t*3)))
    I=SM.pasang(I,'sk2_k_kiri_tawa' if sel else 'sk2_k_kiri_kedip' if kedip(t,9.3,10.35) else 'sk2_k_kiri',M@putar((-4+2*math.sin(t*2)) if not sel else 3*math.sin(t*8),600,740))
    # Bapak
    bayang(I,x,y,.62*p,.4,1); an=S01(JS+.02,JS+.24,t); N=BP.di(x,y,p,1,1+.006*math.sin(t*2.)+pegas(t,JS+.2,.02)); I=BP.pasang(I,'bw3_badan',N)
    k=(t-J0)/JP; i=int(np.clip(math.floor(k),0,JN-1)); fr=float(np.clip(k-i,0,1)); maju=float(np.clip(k/JN,0,1)); HT=N@Tm(0,-34*an-14*pegas(t,JS+.24,1,18,6))@putar(.7*math.sin(t*2.1)+(2.2*math.exp(-fr*9)*math.sin(fr*30) if t<JS else 0),610,1246)
    if t>JS+.02: ps_=1+.05*pegas(t,JS+.05,1,16,5); I=topi(BP,I,'tp3_jadi',HT,610,1246,.50,0,ps_,ps_)
    else:
        I=topi(BP,I,'tp3_polos',HT,610,1246,.50,0); c0=di_topi(802,262); lp=(1-maju)*(7+3.0*math.sin(t*11)); I=topi(BP,I,'tp3_tambal',HT@putar(-lp*.0+lp,*c0)@Tm(0,-6*(1-maju)),610,1246,.50,0)
    if t<J0: ul=.35+.65*S01(C2,J0-.05,t)
    else: ul=(1-S01(0,.22,fr))+S01(.38,.86,fr)   # jauh, menusuk, menarik lagi
    if sel: ul=1.
    I=BP.pasang(I,'bw3_lengan_l',N@Tm(0,-20*an),kuat=0); a=lengan(BP,I,'bw3_ar',N,ul,(2*math.sin(t*4) if not sel else 5*math.sin(t*8)*an)); h=a[1]
    tk=TK_[min(i+(1 if fr>.3 else 0),JN)] if t>J0 else TK_[0]; q0=np.array(ke(HT,*di_topi(*tk))); q1=np.array([h[0]+4*BP.ppm,h[1]-8*BP.ppm]); d=float(np.hypot(*(q1-q0))); kd=max(0,300*BP.ppm-d)*.45; s_=np.linspace(0,1,18)[:,None]
    if t<JS+.12: garis(I,q0*(1-s_)+q1*s_+np.array([.15,1.])*(4*s_*(1-s_))*kd,(.36,.33,.32),max(2,7*BP.ppm))
    I,_=lengan(BP,I,'bw3_ar',N,ul,(2*math.sin(t*4) if not sel else 5*math.sin(t*8)*an)); kp='bw3_k_tawa' if t>JS+.1 else 'bw3_k_kedip' if kedip(t,8.6,10.1) else 'bw3_k_jahit'; I=BP.pasang(I,kp,N@putar(1.4*math.sin(t*2.2)+(2.5*math.sin(t*8)*an),600,740))
    if sel:   # kilau kecil di tambalan
        cx,cy=ke(HT,*di_topi(905,150)); w_=t-JS
        for j in range(8): an_=j*math.pi/4+.3; r0,r1=(.30+.55*S01(0,.35,w_))*p*.42,(.42+.75*S01(0,.30,w_))*p*.42; garis(I,[(cx+math.cos(an_)*r0,cy+math.sin(an_)*r0*.9),(cx+math.cos(an_)*r1,cy+math.sin(an_)*r1*.9)],(1.,.93,.66),.022*p,(1-S01(.30,.62,w_)))
    f.debu(I,t,.7); return hangat(I,.10)
# ---------------- 4. Ibu memanggil makan dari pintu (dipakai lagi di adegan 16 tanpa suara)
PG=((12.05,.95),(13.25,1.15))   # dua panggilan: mulai, lama
def mulut(t):
    for a,l in PG:
        q=(t-a)/l
        if 0<=q<.10: return 'm'
        if q<.42 and q>=0: return 'a'
        if .42<=q<.50: return 'm'
        if .50<=q<.88: return 'a'
        if .88<=q<1.05: return 'e'
    return None
def riak_suara(I,cx,cy,t,t0,ku=1.,arah=0.,sk=1.,n=3,jauh=560,jr=78,wr=(1.,.95,.80)):   # lengkung suara yang menjauh
    for j in range(n):
        q=(t-t0-j*.15)/1.05
        if 0<q<1: r=(70+jauh*q**.8)*sk; lb=.52-.16*q; an=np.linspace(arah-lb,arah+lb,26); garis(I,np.c_[cx+np.cos(an)*r,cy+np.sin(an)*r*.94+2*np.sin(an*30)],wr,(10-4*q)*sk,ku*math.sin(math.pi*min(1,q*1.15+.08))**.8*(1-q)**.5)
    return I
def pintu(t):
    S=tempat('pintu'); u=t-C3; e=halus(u/3.0); bidik(S,(-2.50+.02*e,8.85,LZ+.86),820,540,1.13+.10*e,(.06-.10*e,.10*e,0)); I=None
    for i in range(S.n): I=tumpuk(I,S.lapis(i,t,0))
    x,y,p=S.titik(-2.62,10.7,1.62)   # uap dari periuk
    for j in range(3): w_=((t*.42+j/3)%1); yy=np.linspace(0,1,14); garis(I,np.c_[x+(np.sin(yy*5+t*2+j*2)*.03+(j-1)*.05)*p,y-(w_*.42+yy*.16)*p],(1.,.93,.80),.030*p,.30*math.sin(math.pi*w_))
    n=1+.035*math.sin(t*11)+.03*math.sin(t*17.3); x,y,p=S.titik(-2.88,9.9,1.7); d=np.exp(-(((XX[::4,::4]-x)/(.95*p))**2+((YY[::4,::4]-y)/(1.35*p))**2)); I+=cv2.resize(d.astype(f32),(W,H))[...,None]*A(1.,.62,.24)*.16*n   # cahaya dapur
    x,y,p=S.titik(-2.80,8.72,LZ); bayang(I,x,y,.46*p,.5,-1); ml=mulut(t); ap=0.
    for a,l in PG: q=t-a; ap=max(ap,S01(-.05,.10,q)*(1-S01(l*.85,l+.25,q)))
    nf=.022*sum(math.exp(-((t-a+.10)/.10)**2) for a,_ in PG); M=IBD.di(x,y,p,1-.4*nf,1+nf+.006*math.sin(t*2.4)-.012*ap,1.0*ap); I=IBD.pasang(I,'ib3_berdiri',M); na=S01(C3+.05,C3+.38,t); k='ib3_k_pg_'+ml if ml else ('ib3_k_pg_buka' if not kedip(t,14.45) else 'ib3_k_pg_m')
    I=IBD.pasang(I,k,M@Tm(8*ap,-4*ap)@putar(4*ap+1.2*math.sin(t*2.2),600,740)); a=lengan(IBD,I,'ib3_pg',M,na,-5*ap+2.5*math.sin(t*9)*ap); I=a[0]; h=a[1]
    for a_,l in PG: I=riak_suara(I,h[0]-40*IBD.ppm,h[1]-60*IBD.ppm,t,a_+.12,.85,-.10,p/560,3); I=riak_suara(I,h[0]-40*IBD.ppm,h[1]-60*IBD.ppm,t,a_+.12+l*.45,.85,-.10,p/560,3)
    f.debu(I,t,.8); return hangat(I,.12)
# ---------------- 5. Suaranya sampai ke seberang danau
DG,LR=15.72,16.62   # Semeru mendengar, mulai lari
def danau(t):
    u=t-C4; e=halus(u/3.0); z=1.10+.07*e; F=(1010,560); pan=(16-34*e,-10*e); I=f.latar(t+3,1+(z-1)*.5,F,(pan[0]*.4,pan[1]),0,f.burung(t-13.2,7,300,455,60) if t>15.0 else None)
    # riak suara di atas air dan di udara, dari rumah di seberang
    sx,sy=430,640; X,Y=XX[::2,::2],YY[::2,::2]; O=np.zeros(X.shape,f32); R=np.hypot((X-sx),(Y-sy)*3.6)
    for j in range(5):
        q=(t-14.62-j*.24)/1.75
        if 0<q<1: r=80+1500*q; O+=np.exp(-((R-r)/(9+26*q))**2)*math.sin(math.pi*min(1,q+.12))*(1-q)**.6
    I+=cv2.resize(O*(Y>f.WL+4)*np.clip((Y-f.WL)/40,0,1),(W,H))[...,None]*A(1.,.80,.50)*.42
    for j in range(2): I=riak_suara(I,sx-20,sy-60,t,14.62+j*.52,.75,-.02,1.25,3,820)
    tr=lambda x,y,k=1.:(z*(x-F[0])+F[0]+pan[0]*k,z*(y-F[1])+F[1]+pan[1])
    I=f.ov(I,f.rumput(f.BK*A(.95,1.12,.92,1),t,z,F,pan,5)); x,y=tr(1335,985,1.1); p=505*z
    if t<LR:
        kg=t>DG; lo=.05*math.sin(math.pi*np.clip((t-DG)/.22,0,1)); bayang(I,x,y,.55*p,.5,1); M=SMS.di(x,y-lo*p,p,1,1+.010*math.sin(t*2.6)-.05*S01(LR-.16,LR,t)); I=SMS.pasang(I,'sk3_duduk',M); gb=math.sin(t*13)*(not kg)
        I=SMS.pasang(I,'sk3_pangku',M,kuat=0); I=SMS.pasang(I,'sk3_duduk_l',M,kuat=0); I=SMS.pasang(I,'sk3_duduk_r',M@Tm(7*gb,3*math.sin(t*8)*(not kg))@putar(2.5*gb,720,820),kuat=0)
        k='sk3_t_gambar' if not kg else 'sk3_t_dengar' if t<DG+.34 else 'sk3_t_kiri_tawa'; I=SMS.pasang(I,k,M@putar((2 if not kg else -4)+1.2*math.sin(t*2.4),600,740)); y0=512-46*math.sin(math.pi*np.clip((t-DG)/.30,0,1)); I=topi(SMS,I,'tp3_jadi',M@putar(2 if not kg else -4,600,740),600,y0,.80,-3+1.4*math.sin(t*2.7)+pegas(t,DG+.05,8,17,5))
    else:
        q=t-LR; xl=x-(.35*q+3.6*q*q)*p; l=q*13; lo=abs(math.sin(l))*.09; bayang(I,xl,y,.45*p,.45,1); M=SMK.di(xl,y-lo*p,p,1,1+.02*math.sin(l*2),-6); C=M@Tm(1200,0)@Sm(-1,1); I=SMK.pasang(I,'sk3_lari_a' if math.sin(l)>0 else 'sk3_lari_b',C); I=SMK.pasang(I,'sk3_t_kiri_tawa',M@putar(2*math.sin(l),600,740)); I=topi(SMK,I,'tp3_jadi',M,600,500-26*abs(math.sin(l+.6)),.80,4+3*math.sin(l))
    I=f.ov(I,f.rumput(f.RK*A(.95,1.10,.92,1),t+.4,z*1.02,F,(pan[0]*1.15,pan[1]+34),6)); I=f.ov(I,f.rumput(f.RD,t,1+(z-1)*2.4,(900,900),(pan[0]*2,46-10*e),8)); f.debu(I,t,1.); return hangat(I,.22)
# ---------------- 6. Adiknya mencoret-coret buku gambar
KT=20.02   # Semeru melihat bukunya
def adik(t):
    S=tempat('teras'); u=t-C5; e=halus(u/3.2); m=S01(18.95,19.75,t); bidik(S,(-.62+.40*m,7.95,LZ+.50+.22*m),960,560,1.72-.40*m+.04*e,(-.10+.16*e,.10*(1-m),0)); I=None
    for i in range(S.n-1): I=tumpuk(I,S.lapis(i,t))
    # Semeru datang dari kanan
    kg=t>KT; wx=2.3-2.02*S01(18.75,19.62,t); jl=abs(math.sin(t*11))*(t<19.6); x,y,p=S.titik(wx,8.22,LZ); lo=.10*math.sin(math.pi*np.clip((t-KT)/.24,0,1)); bayang(I,x,y,.42*p,.45,-1); cd=S01(19.62,19.9,t)*(1-S01(KT,KT+.1,t)); M=SM.di(x,y-(jl*.05+lo)*p,p,1,1+.010*math.sin(t*2.8)-.03*cd,-5*cd+2*math.sin(t*11)*(t<19.6)); I=SM.pasang(I,'sk3_badan',M)
    ag=S01(KT+.02,KT+.16,t); sw=26*math.sin(t*11)*(t<19.6); 
    if ag<.05: I,_=lengan(SM,I,'sk3_al',M,0,sw); I,_=lengan(SM,I,'sk3_ar',M,0,sw)
    k='sk3_t_kaget' if kg else 'sk3_t_kiri' if not kedip(t,19.75) else 'sk3_t_kedip'; I=SM.pasang(I,k,M@putar(-3*cd,600,740)); I=topi(SM,I,'tp3_jadi',M,600,508-60*math.sin(math.pi*np.clip((t-KT)/.34,0,1)),.80,-3+3*math.sin(t*11)*(t<19.6)+pegas(t,KT+.1,8,18,5))
    if ag>=.05: I,_=lengan(SM,I,'sk3_al',M,ag*.62,10*math.sin(t*20)*math.exp(-(t-KT)*3)); I,_=lengan(SM,I,'sk3_ar',M,ag*.62,-10*math.sin(t*20)*math.exp(-(t-KT)*3))
    # adiknya di depan
    x,y,p=S.titik(-.62,7.8,LZ); bayang(I,x,y,.46*p,.5,-1); lh=19.02<t<19.5 or t>20.25; gb=not lh; N=LT.di(x,y,p,1,1+.010*math.sin(t*3.)+.012*abs(math.sin(t*9))*(t>20.25)); I=LT.pasang(I,'lt3_badan',N); I=LT.pasang(I,'lt3_buku',N,kuat=.3); I=LT.pasang(I,'lt3_lengan_l',N@putar(1.5*math.sin(t*3),486,850),kuat=0)
    a1,a2=math.sin(t*15.),math.cos(t*15.); I=LT.pasang(I,'lt3_lengan_r',N@Tm(20*a1*gb,13*a2*gb)@putar(3.5*a1*gb,714,850),kuat=0); k='lt3_k_tawa' if t>20.25 else 'lt3_k_lihat' if lh else 'lt3_k_kedip' if kedip(t,18.35,19.75) else 'lt3_k_coret'
    I=LT.pasang(I,k,N@Tm(3*a1*gb,0)@putar(2.4*math.sin(t*7.5)*gb+(4 if lh else 0)+1.5*math.sin(t*2),600,790)); I=tumpuk(I,S.lapis(S.n-1,t)); daun_bayang(I,S,t); f.debu(I,t,.7); return hangat(I,.13)
# ---------------- 7. Penuh garis kusut di tiap halaman
HL=(-40,-40,1180,1280); BALIK=((22.90,.46),(24.12,.42),(25.00,.38)); GR1,GR2=20.95,22.62   # halaman dibalik: mulai, lama. Coretan pertama: mulai, selesai
GC=g.Goresan('bk3_c1',HL,15,40)
@functools.lru_cache(maxsize=24)
def halaman(i,c=1):   # halaman jadi, 0,8 piksel per satuan, dengan bayangan di dekat jilid
    k=.8; def_=lambda n:cv2.resize(cv2.imread(g.PS+n+'.png',-1).astype(f32)/255,(round(HL[2]*k),round(HL[3]*k)),interpolation=cv2.INTER_AREA); a=def_(f'bk3_h{i}'); o=np.dstack([a[...,2::-1]*a[...,3:]*.90,a[...,3:]])
    if c: b=def_(f'bk3_c{i}'); o=o*(1-b[...,3:])+np.dstack([b[...,2::-1]*b[...,3:],b[...,3:]])
    x=np.linspace(0,1,o.shape[1])[None,:,None]; x=1-x if i%2==0 else x; o[...,:3]*=1-.30*np.exp(-x/.07)-.06*(1-x); return o
def kertas(I,o,M,kanan,th=0.,al=1.):   # pasang halaman. th: sudut balik 0 (rata kanan) sampai pi (rata kiri)
    w=1100*(math.cos(th) if kanan else -math.cos(th)); s=math.sin(th); lf=95*s; q=[(0,0),(w,-lf-60*s),(w,1200+lf-60*s),(0,1200)] if kanan else [(-w,-lf-60*s),(0,0),(0,1200),(-w,1200+lf-60*s)]; k=.8; h_,w_=o.shape[:2]
    e=40*k; src=A(*[(e,e),(e+1100*k,e),(e+1100*k,e+1200*k),(e,e+1200*k)]).reshape(4,2); dst=A(*[ke(M,1120+x,y) for x,y in q]).reshape(4,2)
    if abs(w)<14: return I
    Hm=cv2.getPerspectiveTransform(src,dst); L=cv2.warpPerspective(o,Hm,(W,H),flags=cv2.INTER_AREA); L[...,:3]*=1-.38*s; I*=1-L[...,3:]*al; I+=L*1. if L.shape[2]==3 else L[...,:3]*al; return I
_LT=[None]
def buku(t):
    if _LT[0] is None: _LT[0]=cv2.cvtColor(cv2.imread(SINI+'/lapisan/lantai.png'),cv2.COLOR_BGR2RGB)
    u=t-C6; e=halus(u/5.2); zm=1.20-.10*e; Lt=_LT[0]; h,w=Lt.shape[:2]; r=math.radians(-3.2+2.2*e); B=Tm(960+20*math.sin(t*.6),560)@Rm(r)@Sm(zm); I=cv2.warpAffine(Lt,(B@Sm(.94)@Tm(-w/2,-h/2-10))[:2].astype(f32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)/255
    M=B@Sm(.60)@Tm(-1120,-600); q=A(*[ke(M,x,y) for x,y in((-60,-50),(2300,-50),(2300,1262),(-60,1262))]).reshape(4,2); m=np.zeros((H//4,W//4),np.uint8); cv2.fillPoly(m,[np.round((q+[-34,46])/4).astype(np.int32)],255); I*=(1-.62*cv2.resize(cv2.GaussianBlur(m.astype(f32)/255,(0,0),6),(W,H)))[...,None]   # bayangan buku
    BB.ppm=.60*zm; I=BB.pasang(I,'bk3_dasar',M@Tm(0,0),kuat=.0,kt=(-140,-120,2560,1500)); nb=sum(t>=a+l for a,l in BALIK); sd=[(a,l) for a,l in BALIK if a<=t<a+l]
    pg=float(np.clip((t-GR1)/(GR2-GR1),0,1)); pg=pg+.0*pg; kiri,kanan=2*nb,2*nb+1
    def hk(i):   # halaman kanan nomor i; halaman 1 masih sedang dicoret
        return halaman(i) if i!=1 or pg>=1 else None
    I=kertas(I,halaman(kiri),M,0,math.pi)
    if sd:
        a,l=sd[0]; x_=(t-a)/l; th=math.pi*halus(x_); I=kertas(I,halaman(kanan+2),M,1); s=math.sin(th); xb=1120+1100*math.cos(th)
        sh=np.exp(-(((XX[::4,::4]-ke(M,1120+600*math.cos(th),600)[0])/(420*zm))**2)); I*=(1-.30*s*cv2.resize(sh.astype(f32),(W,H)))[...,None]; I=kertas(I,halaman(kanan),M,1,th) if th<math.pi/2 else kertas(I,halaman(kiri+2),M,0,th)
    elif kanan==1 and pg<1: I=kertas(I,halaman(1,0),M,1); BB.ppm=.60*zm; I=BB.pasang(I,'bk3_c1',M@Tm(1120,0),kuat=0,kt=HL,topeng=GC.topeng(pg))
    else: I=kertas(I,halaman(kanan),M,1)
    # tangan adiknya mencoret
    if t<GR2+.5:
        ux,uy=GC.ujung(pg); o=S01(GR2,GR2+.40,t); i_=1-S01(C6-.1,GR1,t); tx,ty=ke(M,1120+ux,uy); BB.ppm=.80; I=BB.pasang(I,'bk3_tangan',Tm(tx+260*o+60*i_,ty+900*o+90*i_)@putar(5*math.sin(t*11),0,0)@Sm(.80),kuat=0,kt=(-420,-260,900,1100))
    for a,l in BALIK:   # tangan Semeru membalik halaman
        if a-.34<t<a+l+.34:
            th=math.pi*halus((t-a)/l); xx=1120+1100*math.cos(th)-20*math.cos(th); yy=1010-60*math.sin(th); ms,kl=1-S01(a-.34,a-.02,t),S01(a+l-.02,a+l+.32,t); tx,ty=ke(M,xx,yy); BB.ppm=.74; I=BB.pasang(I,'bk3_jari',Tm(tx+240*ms-60*kl,ty+780*ms+820*kl)@putar(-14*(1-math.cos(th))*.5,0,0)@Sm(.74),kuat=0,kt=(-420,-260,900,1100))
    X,Y=XX[::8,::8],YY[::8,::8]; w_=np.sin(X*.0045+Y*.003+math.sin(t*.9)*.8)*np.sin(X*.0021-Y*.0052+t*.4); I*=(1.02+.075*cv2.resize(w_.astype(f32),(W,H)))[...,None]*A(1.04,.96,.86); f.debu(I,t,.5); return hangat(I,.12)
BB=Boneka(TK,1.,(0,0),-1,JINGGA,(1.,.97,.92))
# ---------------- 8. Pura-pura marah
BL,AM,PL,LU=27.78,28.22,28.62,29.25   # buang muka, mengambil buku, memeluk, luluh
def marah(t):
    S=tempat('teras'); u=t-C7; e=halus(u/5.6); m=S01(LU-.3,DUR-.6,t); bidik(S,(-.20+.12*m,7.95,LZ+.74+.03*m),960,558-20*m,1.27+.08*e+.14*m,(.10-.18*e,.05+.10*m,0)); I=None
    for i in range(S.n-1): I=tumpuk(I,S.lapis(i,t))
    pk=S01(AM,AM+.18,t)*(1-S01(PL-.16,PL+.04,t)); x,y,p=S.titik(.22,8.08,LZ); bayang(I,x,y,.42*p,.5,-1); ms=t<BL; hn=abs(math.sin((t-26.1)*9))*(26.1<t<26.8)*.03; M=SM.di(x,y-hn*p,p,1+.03*pk,1+.010*math.sin(t*2.6)-.13*pk+.02*(ms and t>26.0)*math.sin(t*5)+pegas(t,PL+.04,.03),(-4*S01(26.0,26.2,t) if ms else 3*(t<AM))-6*pk); I=SM.pasang(I,'sk3_badan',M); bk=t>PL-.12; pg=t<AM+.04
    if pg: 
        for q in 'lr': I=SM.pasang(I,'sk3_pinggang_'+q,M@putar((2.2*math.sin(t*5))*(1 if q=='l' else -1),480 if q=='l' else 720,815),kuat=0)
    elif not bk: I,_=lengan(SM,I,'sk3_al',M,0,-16*pk); I,_=lengan(SM,I,'sk3_ar',M,0,10*pk)
    else:
        dk=1+.02*math.sin(t*2.6); I=SM.pasang(I,'sk3_buku',M@putar(-3+2*math.sin(t*1.8),606,930),kuat=0)
        for q in 'lr': I=SM.pasang(I,'sk3_dekap_'+q,M,kuat=0)
    k='sk3_t_marah' if ms else 'sk3_t_marah_tutup' if t<AM-.12 else 'sk3_t_lirik' if t<LU else 'sk3_t_luluh' if t<LU+.62 else 'sk3_t_sayang'; ks=(1.6*math.sin(t*20) if 26.15<t<26.6 else 0); md=-5*S01(LU,LU+.5,t); K=M@putar(1.2*math.sin(t*2.1)+ks+md+(4 if BL<t<AM-.1 else 0),600,740); I=SM.pasang(I,k,K); y0=505+6*math.sin(t*2)+12*pk; I=topi(SM,I,'tp3_jadi',K,600,y0,.80,-3+1.1*math.sin(t*2.3)+pegas(t,C7+.25,4,18,4)+pegas(t,BL+.05,5,16,5)+pegas(t,PL,5,17,5))
    if 26.25<t<BL+.05: r_=min(1,(t-26.25)/.12); q=ke(K,262,250); I=tanda_kesal(I,q[0],q[1],.125*p*r_*(1+.10*math.sin(t*18)),t)
    # buku di lantai, lalu adiknya
    if t<PL-.12: xb,yb,pb=S.titik(-.22,7.72,LZ); LTD.ppm=pb*LTD.m; I=LTD.pasang(I,'lt3_buku',Tm(xb,yb-.05*pb)@Sm(LTD.ppm)@Tm(-600,-1250),kuat=.2)
    dk=S01(LU+.05,LU+.60,t); tw=t>26.75; lo=abs(math.sin(t*8.5))*.035*(tw)*(1-dk); x,y,p=S.titik(-.80+.30*dk,7.82,LZ); bayang(I,x,y,.36*p,.5,-1); N=LTD.di(x,y-lo*p,p,1,1+.010*math.sin(t*3)+.018*math.sin(t*17)*tw*(1-dk),5*dk); I=LTD.pasang(I,'lt3_diri',N)
    I=LTD.pasang(I,'lt3_angkat_l',N@putar((9*math.sin(t*8.5+.5) if tw else 3*math.sin(t*3))*(1-dk)-70*dk,486,820),kuat=0) if dk<.5 else LTD.pasang(I,'lt3_lengan_l',N@Tm(0,-30),kuat=0)
    I=LTD.pasang(I,'lt3_angkat_r',N@putar((-9*math.sin(t*8.5) if tw else 3*math.sin(t*3+1))*(1-dk)+26*dk,714,820),kuat=0); k='lt3_d_lihat' if not tw else 'lt3_d_tawa' if t<LU+.55 else 'lt3_d_senyum'; I=LTD.pasang(I,k,N@putar(-5*math.sin(t*4)*(1-dk)*tw+9*dk+1.2*math.sin(t*2),600,740))
    I=tumpuk(I,S.lapis(S.n-1,t)); daun_bayang(I,S,t); f.debu(I,t,.8+.5*m); I=hangat(I,.13+.07*m); return I*(A(1.05,.96,.88)*m+(1-m))
def bingkai(n):
    t=n/FPS; I=anyam(t) if t<C1 else kebesaran(t) if t<C2 else jahit(t) if t<C3 else pintu(t) if t<C4 else danau(t) if t<C5 else adik(t) if t<C6 else buku(t) if t<C7 else marah(t)
    I=f.akhir(np.clip(I,0,1.6).astype(f32))
    if t<.5: I=I*ss(0,.5,t)
    if t>DUR-.62: I=I*(1-ss(DUR-.62,DUR-.05,t))
    return f.u8(I)
if __name__=='__main__':
    os.makedirs(SINI+'/hasil',exist_ok=True)
    if sys.argv[1]=='foto':
        for n in sys.argv[2:]: cv2.imwrite(SINI+f'/hasil/f_{float(n):05.2f}.jpg',bingkai(int(round(float(n)*FPS)))[...,::-1],[1,92])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','60','-threads','1','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(bingkai(n).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('tmp_'+o,o); print(o,'jadi',flush=True)
