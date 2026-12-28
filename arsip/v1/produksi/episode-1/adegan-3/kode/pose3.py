"""Potongan badan untuk adegan 3, supaya tangan, kepala, topi, dan mulut bisa bergerak. Bentuk dan warnanya dari pose.py, tidak ada desain yang diubah.
Cetak: python3 cetakpose.py pose3 A3   lalu   python3 goresan3.py (jalur coretan buku). Taruh di kode/tokoh/ bersama pose.py dan pose2.py"""
import cv2,numpy as np
from pose import *; from pose import _h
from pose2 import LIDAH
A3={}
def ly(kotak=(-150,40,1500,1500)):
    def d(f): A3[f.__name__]=dict(kotak=kotak,fn=f); return f
    return d
SINI=os.path.dirname(os.path.abspath(__file__))
# ---------------- topi jerami final, dipisah: sebelum ditambal, tambalannya, dan yang sudah jadi. Skala cetak 1.15
TS=1.15; TK=(-1080,-820,2100,1020); TAMBAL=[(786,103),(972,70),(990,74),(1016,222),(1008,234),(836,270),(812,262)]   # tepi luar tambalan di topi.png
def _u(a): return 'data:image/png;base64,'+base64.b64encode(cv2.imencode('.png',a)[1].tobytes()).decode()
def _img(u,s,x=0,y=0,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><image href="{u}" x="-897" y="-675" width="1740" height="800"/></g>'
def _bahan():
    t=cv2.imread(SINI+'/bahan/topi.png',-1); m=np.zeros(t.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(TAMBAL,np.int32)],255,cv2.LINE_AA); p=t.copy(); p[...,3]=np.minimum(p[...,3],m)
    q=t.copy(); mm=cv2.dilate(m,np.ones((25,25),np.uint8))>0; mm[:,:772]&=False; mm[:60]=False; q[mm]=(88,209,255,255); rng=np.random.default_rng(2); c=t[280:300,560:1000]; q[mm,:3]=c.reshape(-1,4)[rng.integers(0,c.shape[0]*c.shape[1],mm.sum()),:3]; q[mm,:3]=(cv2.GaussianBlur(q[...,:3],(0,0),3))[mm]
    def garis(a,w,k): cv2.polylines(q,[np.array(a,np.int32)],False,k,w,cv2.LINE_AA)
    k=(38,132,204,255)
    for a in(((756,169),(822,170)),((866,167),(926,162)),((968,154),(1040,133)),((752,240),(812,241)),((856,238),(918,232)),((960,223),(1066,198))): garis(a,15,k)
    x=np.linspace(0,1,14); garis(np.c_[(1-x)**2*772+2*x*(1-x)*890+x*x*1004,(1-x)**2*121+2*x*(1-x)*126+x*x*84],27,(20,20,20,255)); return q,p
_q,_p=_bahan(); H_POLOS,H_TAMBAL=_u(_q),_u(_p)
@ly(TK)
def tp3_polos(): return _img(H_POLOS,TS)
@ly(TK)
def tp3_jadi(): return _img(_h,TS)
@ly(TK)
def tp3_tambal(): return _img(H_TAMBAL,TS)
# ---------------- Ibu Kemala
def _kw(): return pola('kawung',KB,'#F0D9A8')
@ly()
def ib3_duduk(): d,p=_kw(); return d+simpuh(p,1.)+badan(HJ,.95,1090,.92)+bukaan('#F6EAD2',.95,1085,30)
@ly()
def ib3_lengan_l(): return tg([(462,815),(330,940),(404,1070)],HJ,LANGSAT,84,1)[0]
@ly()
def ib3_lengan_r(): return tg([(738,815),(870,940),(796,1070)],HJ,LANGSAT,84,1)[0]
@ly()
def ib3_lengan_naik(): return tg([(738,815),(900,860),(930,740)],HJ,LANGSAT,84,1)[0]   # meraih topi
def _st(L): return ''.join(P(f'M{a} {b} l{c} {d}',w=24)+P(f'M{a} {b} l{c} {d}',w=9,st=JR) for a,b,c,d in L)
def any_(n): # topi dianyam bertahap: n baris anyaman
    s=anyaman(600,1160,.96); g=[f'<path d="{q}" fill="none" stroke="{JG}"' for q in('M-220 30 Q0 120 220 30','M-124 4 Q0 46 124 4','M-118 -40 Q0 0 118 -40','M-96 -92 Q0 -56 96 -92')]
    for q in g[n:]: i=s.index(q); j=s.index('/>',i)+2; s=s[:i]+s[j:]
    return s
@ly()
def ib3_any1(): return any_(1)
@ly()
def ib3_any2(): return any_(2)
@ly()
def ib3_any3(): return any_(3)
@ly()
def ib3_any4(): return any_(4)
@ly((-60,-260,560,420))
def ib3_jerami(): d='M0 0 C90 -30 150 -110 260 -120 S400 -190 440 -170'; return P(d,w=25)+P(d,w=10,st=JR)
def ibk(mata,ml,g=0,t=0): return E(600,360,120,96,HIT)+ib_kepala(mata,ml,g,t)
@ly()
def ib3_k_anyam(): return ibk('lentik','senyum',0,18)
@ly()
def ib3_k_anyam_kedip(): return ibk('tutup','senyum',0,18)
@ly()
def ib3_k_kanan(): return ibk('lentik','senyum',38,8)
@ly()
def ib3_k_kanan_kedip(): return ibk('tutup','senyum',38,8)
@ly()
def ib3_k_tawa(): return ibk('senang','tawa',38,6)
@ly()
def ib3_k_geli(): return ibk('senang','senyum',38,6)
@ly()
def ib3_berdiri():
    d,p=_kw(); l,_=lengan(-1,'depan',HJ,LANGSAT); return d+kaki(LANGSAT,'#C98A4B')+rok(p,.98,1000,1330,.9)+badan(HJ,.95,1090,.92)+bukaan('#F6EAD2',.95,1085,30)+lipat('M500 900 Q486 1000 492 1070','M700 900 Q714 1000 708 1070')+l
@ly()
def ib3_lengan_panggil(): return tg([(738,815),(930,880),(872,742)],HJ,LANGSAT,84,1)[0]
SEN=lambda cx,my:P(f'M{cx-44} {my-8} Q{cx} {my+30} {cx+44} {my-8}',w=14)
def ganti(s,cx,cy,b):   # ganti mulut senyum dengan bentuk lain
    a=SEN(cx,cy+104); assert a in s; return s.replace(a,b)
@ly()
def ib3_k_pg_o(): return ganti(ibk('senang','senyum',36),636,560,E(636,668,34,38,'#7B2430',13)+P('M618 692 Q636 676 654 692','#F28A90',w=0))   # "o"
@ly()
def ib3_k_pg_a(): return ganti(ibk('senang','senyum',36),636,560,P('M578 638 Q636 650 694 638 Q690 724 636 726 Q582 724 578 638Z','#7B2430',w=13)+P('M604 712 Q636 684 668 712 Q636 726 604 712','#F28A90',w=0))   # "a" lebar
@ly()
def ib3_k_pg_e(): return ibk('senang','tawa',36)
@ly()
def ib3_k_pg_m(): return ibk('senang','senyum',36)
@ly()
def ib3_k_pg_buka(): return ibk('lentik','senyum',36)
# ---------------- Semeru Kecil. Kepala tanpa topi memakai rambut jabrik, kepala bertopi memakai rambut di bawah topi
sl=lambda q:tg(q,BJ,LANGSAT,74,1)
@ly()
def sk3_badan(): return kaki(LANGSAT,SD,.85,1230)+sk_badan()
@ly()
def sk3_lengan_l(): return sl([(480,815),(414,905),(424,1000)])[0]
@ly()
def sk3_lengan_r(): return sl([(720,815),(786,905),(776,1000)])[0]
@ly()
def sk3_topi_l(): return sl([(480,820),(330,850),(318,726)])[0]
@ly()
def sk3_topi_r(): return sl([(720,820),(870,850),(882,726)])[0]
@ly()
def sk3_pinggang_l(): return sl([(480,815),(330,900),(462,972)])[0]
@ly()
def sk3_pinggang_r(): return sl([(720,815),(870,900),(738,972)])[0]
@ly()
def sk3_dekap_l(): return sl([(480,820),(394,930),(520,960)])[0]
@ly()
def sk3_dekap_r(): return sl([(720,820),(820,930),(690,980)])[0]
@ly()
def sk3_buku(): return buku(606,930,-6,1.,0)
def kt(mata,alis,ml,g=0,t=14): return sk_kepala(mata,alis,ml,g,t).replace(rambut_depan(HIT,'jabrik'),rambut_topi(HIT))
@ly()
def sk3_t_tutup(): return kt('','','datar',0,16)
@ly()
def sk3_t_senyum(): return kt('','','senyum',0,16)
@ly()
def sk3_t_o(): return ganti(kt('','','senyum',0,16),600,576,E(600,680,22,24,'#7B2430',12))
@ly()
def sk3_t_intip(): return kt('biasa','naik','senyum',0,18)
@ly()
def sk3_t_kedip(): return kt('tutup','naik','senyum',0,18)
@ly()
def sk3_t_tawa(): return kt('senang','naik','tawa',0,16)
@ly()
def sk3_t_kiri(): return kt('biasa','lembut','senyum',-36,14)
@ly()
def sk3_t_kiri_tawa(): return kt('senang','lembut','tawa',-30,12)
@ly()
def sk3_t_kaget(): return ganti(kt('lebar','naik','senyum',-28,8),572,568,E(572,672,24,28,'#7B2430',12))
@ly()
def sk3_t_marah(): return kt('biasa','galak','cemberut',-34,16)
@ly()
def sk3_t_marah_tutup(): return kt('tutup','galak','cemberut',26,10)
@ly()
def sk3_t_lirik(): return kt('biasa','galak','datar',-30,22)
@ly()
def sk3_t_luluh(): return kt('biasa','lembut','senyum',-22,24)
@ly()
def sk3_t_sayang(): return kt('senang','lembut','senyum',-10,22)
@ly()
def sk3_t_gambar(): return kt('biasa','galak','senyum',18,26)+P('M628 706 q18 34 36 -4',"#F28A90",w=9)
@ly()
def sk3_t_dengar(): return kt('lebar','naik','datar',-24,6)
@ly()
def sk3_duduk():   # duduk di rumput
    kk=lambda g:P(f'M{600+g*20} 1010 C{600+g*150} 1000 {600+g*250} 1090 {600+g*236} 1180 C{600+g*180} 1236 {600+g*60} 1226 {600-g*30} 1190Z',CL)
    return kk(1)+kk(-1)+tapak(LANGSAT,SD,470,1190,14,.86)+tapak(LANGSAT,SD,730,1190,-14,.86)+baju(BJ,.86,1045)+silat()+E(470,985,15,11,ARANG,0)+E(690,960,11,9,ARANG,0)
@ly()
def sk3_pangku(): return buku(600,1066,-3,1.05,0)
@ly()
def sk3_duduk_l(): return sl([(480,820),(392,940),(486,1050)])[0]
@ly()
def sk3_duduk_r(): r,h=sl([(720,820),(820,930),(704,1010)]); return arang(h[0]-10,h[1]+20,34)+r
def lari(a):
    d1,d2=((560,1060),(490,1170),(370,1190)),((650,1060),(778,1110),(800,1226)); m=lambda q:tuple((1200-x,y) for x,y in q); k=LANGSAT
    b=tungkai(d1,CL,k,SD,72); d=tungkai(d2,CL,k,SD,-14)
    if a: b=tungkai([(640,1060),(600,1180),(470,1236)],CL,k,SD,50); d=tungkai([(560,1060),(690,1140),(640,1262)],CL,k,SD,4)
    l,h=sl([(480,820),(394,930),(520,960)]); r,h2=sl([(720,820),(850,890),(880,780)] if not a else [(720,820),(850,920),(900,850)])
    return b+d+sk_badan(0)+buku(566,930,-8,.94,0)+l+arang(h2[0],h2[1]-26,14)+r
@ly()
def sk3_lari_a(): return lari(0)
@ly()
def sk3_lari_b(): return lari(1)
@ly()
def sk3_t_lari(): return kt('senang','naik','tawa',44,4)
# ---------------- Bapak Wira
@ly()
def bw3_badan(): d,p=pola('kotak','#2F6FA8','#234F7C'); return d+tapak(LANGSAT,'#7A4A2A',480,1306,14)+tapak(LANGSAT,'#7A4A2A',720,1306,-14)+simpuh(p,1.04,1020,1330)+baju(BW,1.,1060)+P('M600 760 V1060',w=9)
bl=lambda q:tg(q,BW,LANGSAT,84,1)
@ly()
def bw3_lengan_l(): return bl([(460,815),(318,930),(396,1080)])[0]
@ly()
def bw3_lengan_r():   # lengan dan jarum. Ujung jarum lihat adegan3.py
    r,h=bl([(740,815),(900,880),(886,800)]); return P(f'M{h[0]-74} {h[1]-26} L{h[0]+6} {h[1]-6}',w=18)+P(f'M{h[0]-74} {h[1]-26} L{h[0]+6} {h[1]-6}',w=6,st='#EDEFF0')+r
def bwk(mata,ml,g=0,t=0): return bw_kepala(mata,ml,g,t)
@ly()
def bw3_k_jahit(): return bwk('biasa','datar',14,24)+P('M640 686 q14 26 30 -2','#F28A90',w=9)
@ly()
def bw3_k_kedip(): return bwk('tutup','datar',14,24)+P('M640 686 q14 26 30 -2','#F28A90',w=9)
@ly()
def bw3_k_senyum(): return bwk('biasa','senyum',30,10)
@ly()
def bw3_k_tawa(): return bwk('senang','tawa',30,6)
# ---------------- Adik Semeru
ll=lambda q:tg(q,KN,LANGSAT,74,1)
@ly()
def lt3_badan(): return P('M470 1010 C380 1060 340 1160 352 1216 Q600 1270 848 1216 C860 1160 820 1060 730 1010Z',RK)+lipat('M500 1080 q-40 60 -44 110','M700 1080 q40 60 44 110')+baju(KN,.82,1060)
@ly()
def lt3_buku(): return bukubuka(600,1230,1.,KUSUT)
@ly()
def lt3_lengan_l(): return ll([(486,850),(396,980),(450,1090)])[0]
@ly()
def lt3_lengan_r(): r,h=ll([(714,850),(806,980),(730,1080)]); return arang(h[0]-8,h[1]+22,38)+r
def ltk(mata,ml,t=26,g=0,l=0): return G(lt_kepala(mata,ml,t,g)+(P('M596 698 q14 34 34 4','#F28A90',w=9) if l else ''),'translate(0 40)')
@ly()
def lt3_k_coret(): return ltk('biasa','senyum',l=1)
@ly()
def lt3_k_kedip(): return ltk('tutup','senyum',l=1)
@ly()
def lt3_k_lihat(): return ltk('biasa','tawa',2,30)
@ly()
def lt3_k_tawa(): return ltk('senang','tawa',4,24)
@ly()
def lt3_diri(): return kaki(LANGSAT,SL,.8,1210)+rok(RK,.8,1000,1190)+baju(KN,.82,1040)+lipat('M560 1080 V1170','M640 1080 V1170')
@ly()
def lt3_angkat_l(): l,h=ll([(486,820),(380,850),(330,740)]); return arang(h[0]-4,h[1]-30,-20)+l
@ly()
def lt3_angkat_r(): return ll([(714,820),(820,850),(870,740)])[0]
@ly()
def lt3_d_tawa(): return lt_kepala('senang','tawa',0,26)
@ly()
def lt3_d_lihat(): return lt_kepala('biasa','tawa',0,34)
@ly()
def lt3_d_senyum(): return lt_kepala('senang','senyum',0,34)
# ---------------- buku gambar dari dekat. Satuan: halaman 1100x1200, sudut kiri atas (0,0)
HL=(-40,-40,1180,1280)
def hal(isi,kiri=0): return P('M0 0 H1100 V1200 H0Z','#FFF8E6',w=15)+''.join(f'<path d="M{x} 14 V1186" stroke="#C9B48A" stroke-width="{w}" opacity="{o}" fill="none"/>' for x,w,o in(((1086,26,.55),(1060,30,.28)) if kiri else ((14,26,.55),(40,30,.28))))+isi
g=lambda d,w=17:P(d,w=w,st=ARANG); o_=lambda x,y,r,w=17,b=None:E(x,y,r,b or r,'none',w,ARANG)
orang=lambda x,y,s,ex='':G(o_(0,-150,58)+g('M0 -92 V40 M0 -60 L-70 0 M0 -60 L70 0 M0 40 L-46 130 M0 40 L46 130')+P('M-20 -156 v10 M20 -156 v10',w=19,st=ARANG)+g('M-24 -126 q24 22 48 0',12)+ex,f'translate({x} {y}) scale({s})')
GB={'gunung':g('M90 640 L380 260 L560 480 L690 330 L1010 640')+g('M330 326 l40 40 30 -34 40 46')+o_(820,190,74)+g('M820 80 v-40 M930 190 h44 M710 190 h-44 M898 112 l30 -30 M742 112 l-30 -30')+g('M130 760 q60 -40 120 0 t120 0 t120 0 M560 800 q60 -40 120 0 t120 0 t120 0 M260 890 q60 -40 120 0 t120 0 t120 0')+g('M600 1010 l60 70 h170 l50 -70Z M730 1010 v-150 l90 120 h-90'),
 'rumah':g('M200 640 L540 340 L890 640')+g('M260 600 V980 H830 V600')+g('M480 980 V760 H620 V980 M320 700 h90 v100 h-90Z M690 700 h90 v100 h-90Z')+g('M960 980 q20 -260 -20 -460 M940 520 q-70 -80 -140 -30 M940 520 q-40 -110 20 -160 M940 520 q70 -80 120 -20 M940 520 q70 10 90 80')+orang(170,930,.8)+g('M700 330 q30 -40 0 -80 t10 -80',13),
 'pohon':g('M620 1060 V460 M760 1060 V460')+o_(690,300,220,17,170)+g('M560 300 q40 -50 90 0 M700 220 q40 -50 90 0 M690 380 q40 -50 90 0',13)+g('M650 560 v90 M720 700 v110 M660 850 v80',11)+orang(330,890,1.15,g('M-30 -104 q30 90 60 0',13)+g('M-60 -170 q60 -70 120 0',13)+g('M70 -40 V130',14))+g('M90 1070 H1010'),
 'bapak':g('M180 900 H940 M240 900 V1040 M880 900 V1040')+o_(330,760,110)+g('M430 800 Q640 620 860 860 H300')+g('M284 750 q18 16 36 0 M346 750 q18 16 36 0',13)+P('M282 806 q24 -24 48 0 q24 -24 48 0 q-24 26 -48 8 q-24 18 -48 -8Z',ARANG,w=6,st=ARANG)+g('M470 560 h70 l-70 80 h70 M590 440 h90 l-90 100 h90',15),
 'keluarga':orang(230,860,1.25,g('M-34 -204 q34 -60 68 0',14))+orang(520,850,1.4,g('M-90 -176 L0 -250 L90 -176Z',14))+orang(790,900,.95,g('M-46 -190 l14 -34 16 26 16 -34 16 34 18 -26 12 36',12))+orang(970,940,.72)+g('M90 1070 H1010')+o_(180,230,70)+g('M180 120 v-40 M290 230 h40 M70 230 h-30'),
 'ayam':o_(520,700,220,17,170)+o_(760,490,88)+g('M840 480 l70 24 -70 26')+P('M776 470 v12',w=22,st=ARANG)+g('M730 408 q-10 -50 20 -40 q10 -50 34 0 q30 -20 26 44',14)+g('M310 640 q-130 -60 -110 -190 q60 20 90 90 q20 -80 70 -110 q10 90 -10 160')+g('M470 866 v120 l-50 40 M470 986 l50 40 M590 860 v126 l-50 40 M590 986 l50 40')+g('M420 700 q80 90 190 0',14)+o_(880,960,26)+o_(960,990,20)}
def kusut(se,n=3,x0=110,x1=990,y0=150,y1=1060):   # garis kusut balita: lingkaran berulang yang bergeser
    r=random.Random(se); S=[]
    for k in range(n):
        cx,cy=((.3,.27),(.7,.36),(.46,.56),(.26,.80),(.74,.78))[k%5]; cx=x0+(x1-x0)*cx+r.uniform(-60,60); cy=y0+(y1-y0)*cy+r.uniform(-60,60); a=r.uniform(0,6.3); q=[]; m=r.randint(22,30); R=r.uniform(150,250)
        for i in range(m): a+=r.uniform(.75,1.25); rr=R*r.uniform(.55,1.18); cx=min(max(cx+r.uniform(-46,46),x0+150),x1-150); cy=min(max(cy+r.uniform(-46,46),y0+150),y1-150); q.append((min(max(cx+rr*math.cos(a),x0-40),x1+40),min(max(cy+rr*math.sin(a)*.86,y0-40),y1+40)))
        d=f'M{q[0][0]:.0f} {q[0][1]:.0f}'
        for i in range(1,len(q)-1): d+=f' Q{q[i][0]:.0f} {q[i][1]:.0f} {(q[i][0]+q[i+1][0])/2:.0f} {(q[i][1]+q[i+1][1])/2:.0f}'
        S.append(P(d,w=15,st=ARANG))
    return S
GB['ikan']=o_(520,620,250,17,140)+g('M770 620 l150 -110 q-40 110 0 220Z')+P('M400 580 v14',w=24,st=ARANG)+g('M330 660 q50 40 100 10 M560 540 q40 80 0 160 M640 550 q34 70 0 140',14)+o_(250,420,26)+o_(290,340,18)+g('M120 960 q70 -46 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 M160 1060 q70 -46 140 0 t140 0 t140 0 t140 0 t140 0')
GB['truk']=g('M170 820 V430 H700 V820Z M700 540 H860 L950 690 V820 H700')+g('M750 580 h90 l54 100 h-144Z',14)+o_(320,850,70)+o_(790,850,70)+g('M90 922 H1020')+orang(430,660,.7)+orang(560,660,.6)
HAL=[('gunung',1),('rumah',0),('pohon',1),('keluarga',0),('bapak',1),('ayam',0),('ikan',1),('truk',0)]; GORES3={f'bk3_c{i}':kusut(40+i*7,5) for i in range(8)}
def _daf(i,n,k):
    A3[f'bk3_h{i}']=dict(kotak=HL,fn=lambda:hal(GB[n],k)); A3[f'bk3_c{i}']=dict(kotak=HL,fn=lambda:''.join(GORES3[f'bk3_c{i}']))
for i,(n,k) in enumerate(HAL): _daf(i,n,k)
@ly((-140,-120,2560,1500))
def bk3_dasar(): return P('M-60 -50 H2300 V1262 H-60Z','#8A5A34',w=20)+P('M-30 -24 H2270 V1236 H-30Z','#B9803F',w=10)+''.join(P(f'M{-6+i*5} {-4+i*3} H{2246-i*5} V{1216+8-i*3} H{-6+i*5}Z','#EFE3C6',w=6,st='#8D7A58') for i in(0,1,2))
@ly((-420,-260,900,1100))
def bk3_tangan():   # tangan kecil memegang arang, datang dari bawah kanan. Ujung arang di (0,0)
    return P('M10 6 L96 92',w=74)+P('M10 6 L96 92',w=42,st=ARANG)+limb('M210 250 Q290 420 330 860',190,KN)+E(150,170,104,96,LANGSAT)+P('M70 130 Q96 96 140 110 M66 178 Q100 150 146 160',w=15)
@ly((-420,-260,900,1100))
def bk3_jari():   # tangan Semeru membalik halaman, memegang tepi kertas di (0,0)
    return limb('M170 190 Q260 380 300 860',190,BJ)+E(110,120,104,92,LANGSAT)+P('M10 40 Q50 4 104 40 M-2 92 Q44 62 100 90',w=15)

# ---------------- lengan yang bergerak dari posisi A ke B, dicetak bertahap. Letak tangan disimpan di pose/seri3.json
import json; SERI={}; TANGAN={}
def seri(nama,A,B,n,fn,hias=None):
    for i in range(n):
        u=i/(n-1); q=[tuple(a*(1-u)+b*u for a,b in zip(p,r)) for p,r in zip(A,B)]; s,h=fn(q); TANGAN.setdefault(nama,[]).append([round(h[0],1),round(h[1],1)])
        A3[f'{nama}{i}']=dict(kotak=(-150,40,1500,1500),fn=lambda s=s,h=h:(hias(h) if hias else '')+s)
ih=lambda q:tg(q,HJ,LANGSAT,84,1)
seri('sk3_al',[(480,815),(414,905),(424,1000)],[(480,820),(330,850),(318,726)],9,sl); seri('sk3_ar',[(720,815),(786,905),(776,1000)],[(720,820),(870,850),(882,726)],9,sl)
seri('ib3_ar',[(738,815),(870,940),(796,1070)],[(738,815),(925,890),(950,985)],8,ih); seri('ib3_pg',[(738,815),(840,930),(800,1010)],[(738,815),(930,880),(872,742)],8,ih); seri('ib3_np',[(738,815),(880,930),(850,1040)],[(738,815),(900,840),(985,760)],8,ih)
jarum=lambda h:P(f'M{h[0]-74} {h[1]-26} L{h[0]+6} {h[1]-6}',w=18)+P(f'M{h[0]-74} {h[1]-26} L{h[0]+6} {h[1]-6}',w=6,st='#EDEFF0')
seri('bw3_ar',[(740,815),(890,925),(742,985)],[(740,815),(900,880),(886,800)],10,bl,jarum)
json.dump(TANGAN,open(os.path.join(SINI,'pose/seri3.json'),'w'))
