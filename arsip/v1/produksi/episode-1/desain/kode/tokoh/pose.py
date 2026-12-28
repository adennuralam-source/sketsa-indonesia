"""Pose baru episode 1. Desain tokohnya tetap dari orang.py, di sini cuma posisi badan yang diubah.
Cetak: python3 cetakpose.py [nama ...]"""
import base64,os
from orang import *
POSE={}
def ps(tokoh,judul,adegan,skala,kotak=(-150,40,1500,1500)):
    def d(f): POSE[f.__name__]=dict(tokoh=tokoh,judul=judul,adegan=adegan,skala=skala,kotak=kotak,fn=f); return f
    return d
_h='data:image/png;base64,'+base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bahan/topi.png'),'rb').read()).decode()
def topi(x,y,s=.66,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><image href="{_h}" x="-897" y="-675" width="1740" height="800"/></g>'   # (x,y)=tengah tepi topi di dahi
ARANG='#3A3533'
def tg(q,c,k,L=74,sambung=0,manset=None,tangan=1):   # lengan bebas: q=[bahu,siku,pergelangan]
    (a,b),(d,e),(m,n)=q; r=math.hypot(m-d,n-e) or 1; hx,hy=m+(m-d)/r*(L*.5+16),n+(n-e)/r*(L*.5+16)
    s=(E(hx,hy,40,39,k) if tangan else '')+limb(f'M{a} {b} Q{d} {e} {m} {n}',L,c)
    if sambung: g=1 if a>600 else -1; s+=P(f'M{a-g*46} {b-12} L{a} {b}',w=L-4,st=c)
    return s,(hx,hy)
def tapak(k,s,x,y,rot=0,sc=1.):   # satu kaki bersandal, (0,0)=pergelangan
    return G(P('M-28 -30 V44 H28 V-30',k)+P('M-66 74 Q-60 34 0 32 Q60 34 66 74 Z',k)+P('M-72 74 H72 V96 H-72Z',s)+P('M-46 66 Q0 18 46 66',w=22)+P('M-44 66 Q0 20 44 66',w=9,st=s),f'translate({x} {y}) rotate({rot}) scale({sc})')
def tungkai(q,cp,k,s,rot=0,Lp=128,Lk=58,sc=.86):   # paha bercelana pendek, betis, kaki
    (a,b),(d,e),(m,n)=q; return limb(f'M{d} {e} L{m} {n}',Lk,k)+tapak(k,s,m,n,rot,sc)+limb(f'M{a} {b} L{d} {e}',Lp,cp)
def muka(k,mata,alis,mulut,geser=0,turun=0,rx=215,ry=192,rona=1,al=INK,x='',telinga=(1,1)):   # wajah menoleh: kepala tetap, isi wajah bergeser
    o=''.join(E(600+g*(rx-2),582,34,42,k) for g,t in zip((-1,1),telinga) if t)+E(600,560,rx,ry,k)
    if rona: o+=''.join(f'<ellipse cx="{600+min(max(geser+q*138,-146),146)}" cy="{632+turun}" rx="34" ry="22" fill="#F0607E" opacity=".42"/>' for q in(-1,1))
    w=wajah(k,mata if mata not in('rapat',) else '',alis,mulut,rx,ry,0,0,600+geser,560+turun,al,x); w=w[len(E(600+geser,560+turun,rx,ry,k)):]
    if mata=='rapat': w+=''.join(P(f'M{600+geser+g*82+g*30} {556+turun} L{600+geser+g*82-g*22} {580+turun} L{600+geser+g*82+g*30} {604+turun}',w=14) for g in(-1,1))
    return o+w
def buku(x,y,r=0,s=1.,isi=1): return G(P('M-104 -80 H104 V80 H-104Z','#B9803F')+P('M-104 -80 H-66 V80 H-104Z','#8A5A34',w=11)+P('M-34 -46 H78 V40 H-34Z','#FFF8E6',w=9)+P('M-20 26 L10 -18 L26 4 L38 -8 L64 26',w=8)+E(56,-26,8,8,'none',6),f'translate({x} {y}) rotate({r}) scale({s})')
def arang(x,y,r=0): return G(P('M0 46 V-58',w=36)+P('M0 46 V-58',w=14,st=ARANG),f'translate({x} {y}) rotate({r})')
def rambut_topi(c): # rambut di bawah topi: juntai kiri kanan dan poni
    return P('M392 470 L372 560 L336 596 L374 602 L352 668 L402 640 L412 700 L446 612 L450 480Z',c)+P('M808 470 L828 560 L864 596 L826 602 L848 668 L798 640 L788 700 L754 612 L750 480Z',c)+P('M404 440 L430 520 L470 566 L508 500 L552 556 L598 496 L646 556 L690 500 L730 566 L770 520 L796 440Z',c)
def daunjati(x,y,r,s=1.,c='#5E9B47'): return G(P('M0 0 C-70 -40 -80 -150 0 -230 C80 -150 70 -40 0 0Z',c)+P('M0 0 V-190 M0 -60 l-34 -34 M0 -60 l34 -34 M0 -115 l-34 -34 M0 -115 l34 -34',w=7,st=tua(c,.6)),f'translate({x} {y}) rotate({r}) scale({s})')
# ---------------- SEMERU KECIL
BJ,CL,SD='#F1E6CF','#5B7A8E','#8A5A34'
def sk_badan(celana_=1): return (celana(CL,.84,1000,1215) if celana_ else P('M462 1000 Q600 1026 738 1000 L742 1090 Q600 1130 458 1090Z',CL))+baju(BJ,.86,1045)+silat()+E(470,985,15,11,ARANG,0)+E(690,960,11,9,ARANG,0)
def sk_kepala(mata='biasa',alis='galak',ml='senyum',geser=0,turun=0,rb=HIT,tp=None,telinga=(1,1)):
    o=muka(LANGSAT,mata,alis,ml,geser,turun,telinga=telinga)+E(716+geser*.35,640+turun,20,12,ARANG,0)
    return o+(rambut_topi(rb)+topi(*tp) if tp else rambut_depan(rb,'jabrik'))
TP=(600,492,.68)
@ps('Semeru Kecil','Menggambar',2,.74)
def sk_gambar():
    k=LANGSAT; o=kaki(k,SD,.85,1230)+sk_badan(); l,h=tg([(480,815),(400,905),(420,1000)],BJ,k,74,1); r,h2=tg([(720,815),(850,870),(900,770)],BJ,k,74,1)
    return o+buku(h[0]-22,h[1]+6,-8,.86)+l+arang(h2[0]+14,h2[1]-34,28)+r+sk_kepala('biasa','galak','senyum',34)+P('M644 690 q18 34 36 -4',"#F28A90",w=9)+P('M980 560 q40 -70 90 -20 t90 -30 M1000 650 q50 30 90 -10',w=12,st=ARANG)
@ps('Semeru Kecil','Lari',2,.74)
def sk_lari():
    k=LANGSAT; b=tungkai([(560,1060),(490,1170),(370,1190)],CL,k,SD,72); d=tungkai([(650,1060),(778,1110),(800,1226)],CL,k,SD,-14)
    l,h=tg([(480,820),(390,900),(300,860)],BJ,k,74,1); r,h2=tg([(720,820),(840,900),(880,800)],BJ,k,74,1)
    return P('M120 700 h130 M60 860 h150 M110 1040 h120',w=13,st='#8F8A85')+G(buku(h[0]-20,h[1]-20,-24,.84)+l+b+d+sk_badan(0)+arang(h2[0],h2[1]-26,14)+r+sk_kepala('biasa','naik','tawa',46,0),'rotate(7 600 1000)')
@ps('Semeru Kecil','Topi kebesaran',3,.74)
def sk_topi():
    k=LANGSAT; l,h=tg([(480,820),(330,850),(318,726)],BJ,k,74,1); r,h2=tg([(720,820),(870,850),(882,726)],BJ,k,74,1)
    return kaki(k,SD,.85,1230)+sk_badan()+muka(k,'','','senyum',0,16)+E(716,656,20,12,ARANG,0)+rambut_topi(HIT)+topi(600,640,.80,-2)+l+r
@ps('Semeru Kecil','Lari sambil mendekap buku',4,.74)
def sk_takut():
    k=LANGSAT; b=tungkai([(560,1060),(490,1170),(370,1190)],CL,k,SD,72); d=tungkai([(650,1060),(778,1110),(800,1226)],CL,k,SD,-14)
    l,h=tg([(480,820),(400,930),(520,960)],BJ,k,74,1); r,h2=tg([(720,820),(820,930),(690,980)],BJ,k,74,1)
    return P('M120 700 h130 M60 860 h150 M110 1040 h120',w=13,st='#8F8A85')+G(b+d+sk_badan(0)+buku(606,930,-6,1.,0)+l+r+sk_kepala('lebar','sedih','takut',40,0,HIT,(600,488,.68,-3)),'rotate(7 600 1000)')
@ps('Semeru Kecil','Memeluk dahan',4,.74)
def sk_dahan():
    k=LANGSAT; a=tungkai([(540,1080),(520,1190),(500,1280)],CL,k,SD,8); b=tungkai([(660,1080),(690,1190),(716,1270)],CL,k,SD,-10)
    dh=daunjati(150,1010,-28,.9)+daunjati(1010,1010,24,.95,'#7DB356')+daunjati(1090,1100,140,.8)+P('M-60 1076 C200 1030 420 1010 600 1020 C820 1030 1000 1060 1270 1010 L1270 1120 C1000 1160 820 1140 600 1136 C420 1130 200 1150 -60 1180Z','#8A5A34')+P('M0 1110 q120 -26 220 -22 M300 1100 q60 -10 110 -8 M800 1086 q120 20 210 6 M1080 1076 q80 -10 130 -22 M700 1110 h70',w=8,st='#5B3A20')
    l,h=tg([(480,820),(330,930),(430,1050)],BJ,k,74,1); r,h2=tg([(720,820),(870,930),(770,1050)],BJ,k,74,1)
    return a+b+sk_badan(0)+buku(600,940,3,.94,0)+dh+l+r+sk_kepala('rapat','sedih','takut',0,14,HIT,(600,506,.68,2))
@ps('Semeru Kecil','Memungut arang',5,.74)
def sk_arang():
    k=LANGSAT; D=lambda s:G(s,'translate(0 175)')
    kn=lambda g:tungkai([(600+g*50,1238),(600+g*176,1200),(600+g*124,1296)],CL,k,SD,0,124)
    l,h=tg([(480,995),(392,1100),(510,1130)],BJ,k,74,1); r,h2=tg([(720,995),(872,1080),(866,1230)],BJ,k,74,1)
    return D(baju(BJ,.86,1045)+silat()+E(690,960,11,9,ARANG,0))+buku(590,1096,-8,.86,0)+kn(-1)+kn(1)+l+arang(h2[0]+8,h2[1]+48,64)+r+E(980,1384,34,13,ARANG,0)+E(1040,1372,14,8,ARANG,0)+D(sk_kepala('biasa','galak','datar',30,14,ORG,(600,500,.68,3)))
def sk_diangkat():
    k=LANGSAT; a=tungkai([(540,1080),(500,1180),(520,1280)],CL,k,SD,10); b=tungkai([(660,1080),(700,1180),(690,1270)],CL,k,SD,-6)
    l,h=tg([(480,820),(400,940),(530,960)],BJ,k,74,1); r,h2=tg([(720,820),(870,760),(900,590)],BJ,k,74,1)
    return a+b+sk_badan(0)+buku(590,930,-6,.94,0)+l+r+sk_kepala('lebar','sedih','takut',10,10,HIT,(600,496,.68,-2))
# ---------------- LINTANG
KN,RK,SL='#FFE08A','#4E9E8E','#F2A33C'
def lt_kepala(mata='biasa',ml='tawa',turun=0,geser=0): return muka(LANGSAT,mata,'lembut',ml,geser,turun,al=HIT)+rambut_depan(HIT)+P('M600 336 C560 290 566 236 612 216 C606 256 640 270 652 246 C668 290 640 330 616 338Z',HIT)+P(f'M{700+geser*.7} {616+turun} l30 -10 M{704+geser*.7} {640+turun} l30 -8',w=9)
def bukubuka(x,y,s=1.,isi=''): return G(P('M-230 70 L-196 -70 Q-100 -96 0 -66 Q100 -96 196 -70 L230 70 Q110 40 0 72 Q-110 40 -230 70Z','#B9803F')+P('M-208 52 L-180 -72 Q-96 -92 0 -62 V60 Q-104 30 -208 52Z','#FFF8E6',w=11)+P('M208 52 L180 -72 Q96 -92 0 -62 V60 Q104 30 208 52Z','#FFF8E6',w=11)+isi,f'translate({x} {y}) scale({s})')
KUSUT=P('M-150 10 q10 -60 60 -50 t30 50 t-70 6 t10 -56 t70 20 t-50 44 t-40 -30',w=8,st=ARANG)+P('M50 0 q30 -60 60 -20 t40 10 t-70 26 t0 -50 t70 10',w=8,st=ARANG)
@ps('Lintang','Mencoret buku',3,.66)
def lt_coret():
    k=LANGSAT; b=P('M470 1010 C380 1060 340 1160 352 1216 Q600 1270 848 1216 C860 1160 820 1060 730 1010Z',RK)+lipat('M500 1080 q-40 60 -44 110','M700 1080 q40 60 44 110')+baju(KN,.82,1060)
    l,h=tg([(486,850),(396,980),(450,1090)],KN,k,74,1); r,h2=tg([(714,850),(806,980),(730,1080)],KN,k,74,1)
    return b+bukubuka(600,1230,1.,KUSUT)+l+arang(h2[0]-8,h2[1]+22,38)+r+G(lt_kepala('biasa','senyum',26,0)+P('M596 698 q14 34 34 4','#F28A90',w=9),'translate(0 40)')
@ps('Lintang','Tertawa',3,.66)
def lt_tawa():
    k=LANGSAT; o=kaki(k,SL,.8,1210)+rok(RK,.8,1000,1190)+baju(KN,.82,1040)+lipat('M560 1080 V1170','M640 1080 V1170')
    l,h=tg([(486,820),(380,850),(330,740)],KN,k,74,1); r,h2=tg([(714,820),(820,850),(870,740)],KN,k,74,1)
    return o+arang(h[0]-4,h[1]-30,-20)+l+r+G(lt_kepala('senang','tawa'),'rotate(-5 600 740)')
# ---------------- IBU KEMALA
HJ,KB='#3FA66A','#8A5A34'
def ib_kepala(mata='lentik',ml='senyum',geser=0,turun=0): return muka(LANGSAT,mata,'lembut',ml,geser,turun,al=HIT)+rambut_depan(HIT,'belahtengah')+E(498,372,20,20,'#FFF4DC',11)+E(470,398,16,16,'#FFF4DC',10)
JR,JG='#FFCF55','#C98A1E'
def anyaman(x,y,s=1.): # topi yang belum jadi: tanpa pita, tanpa tambalan, jerami masih mencuat
    st=''.join(P(f'M{a} {b} l{c} {d}',w=24)+P(f'M{a} {b} l{c} {d}',w=9,st=JR) for a,b,c,d in((-250,20,-90,20),(-220,52,-80,60),(-150,80,-50,80),(230,16,110,-30),(236,44,100,26),(190,74,70,66),(70,96,20,76),(-60,96,-14,80)))
    gr=lambda d:P(d,w=11,st=JG,x='stroke-dasharray="46 34"')
    return G(st+E(0,34,270,82,JR)+gr('M-220 30 Q0 120 220 30')+P('M-140 24 C-140 -110 -100 -150 0 -150 C100 -150 140 -110 140 24 Q0 74 -140 24Z',JR)+gr('M-118 -40 Q0 0 118 -40')+gr('M-124 4 Q0 46 124 4')+gr('M-96 -92 Q0 -56 96 -92'),f'translate({x} {y}) scale({s})')
def simpuh(p,w=1.,y0=1010,y1=1330): return P(f'M{600-160*w} {y0} C{600-250*w} {y0+70} {600-330*w} {y1-110} {600-300*w} {y1-10} Q{600} {y1+44} {600+300*w} {y1-10} C{600+330*w} {y1-110} {600+250*w} {y0+70} {600+160*w} {y0}Z',p)
@ps('Ibu Kemala','Menganyam topi',3,.94)
def ib_anyam():
    k=LANGSAT; d,p=pola('kawung',KB,'#F0D9A8'); o=d+E(600,360,120,96,HIT)+simpuh(p,1.)+badan(HJ,.95,1090,.92)+bukaan('#F6EAD2',.95,1085,30)
    l,h=tg([(462,815),(330,940),(404,1070)],HJ,k,84,1); r,h2=tg([(738,815),(870,940),(796,1070)],HJ,k,84,1)
    return o+anyaman(600,1160,.96)+l+r+ib_kepala('lentik','senyum',0,18)
@ps('Ibu Kemala','Memanggil makan',3,.94)
def ib_panggil():
    k=LANGSAT; d,p=pola('kawung',KB,'#F0D9A8'); o=d+E(600,360,120,96,HIT)+kaki(k,'#C98A4B')+rok(p,.98,1000,1330,.9)+badan(HJ,.95,1090,.92)+bukaan('#F6EAD2',.95,1085,30)+lipat('M500 900 Q486 1000 492 1070','M700 900 Q714 1000 708 1070')
    l,_=lengan(-1,'depan',HJ,k); r,h=tg([(738,815),(930,880),(872,742)],HJ,k,84,1)
    return o+l+ib_kepala('senang','tawa',36)+r+P('M930 590 q30 34 24 84 M984 560 q48 54 38 134 M1038 530 q66 74 52 184',w=13,st='#8F8A85')
# ---------------- BAPAK WIRA
BW='#F1E6CF'
def caping(x=0,y=0,r=0): return G(P('M310 452 Q600 180 890 452 Q600 520 310 452Z','#F2C860')+P('M600 262 V470 M600 262 L450 448 M600 262 L750 448 M600 262 L370 440 M600 262 L830 440',w=7,st='#C08A32'),f'translate({x} {y}) rotate({r} 600 400)')
def bw_kepala(mata='biasa',ml='senyum',geser=0,turun=0,cp=1): return E(600,520,214,180,HIT)+muka(LANGSAT,mata,'lembut',ml,geser,turun,al=HIT)+P(f'M{548+geser} {646+turun} Q{600+geser} {622+turun} {652+geser} {646+turun}',w=13,st=HIT)+rambut_depan(HIT,'pendek')+(caping() if cp else '')
@ps('Bapak Wira','Tidur tengkurap, punggung digambari',2,1.,(-150,200,1800,1300))
def bw_tidur():
    k=LANGSAT; d,p=pola('kotak','#2F6FA8','#234F7C')
    kk=''.join(E(x,y,34,56,k)+P(f'M{x+16} {y-34} h14 M{x+22} {y-12} h12 M{x+22} {y+10} h12 M{x+16} {y+32} h12',w=7) for x,y in((1508,1262),(1520,1346)))
    sr=P('M1010 1090 C1140 1060 1330 1130 1476 1190 L1484 1384 C1330 1410 1130 1410 990 1400Z',p); bd=P('M520 1130 C640 1020 860 1010 1030 1080 C1070 1180 1060 1310 1020 1404 L500 1404 C470 1310 470 1200 520 1130Z',BW)
    cor=P('M700 1170 l50 -66 38 44 26 -28 50 62 M880 1130 q30 -44 60 0 q-30 44 -60 0',w=9,st=ARANG)+P('M640 1270 q40 -36 76 0 q40 -36 78 0 q-40 40 -78 12 q-40 28 -76 -12Z',ARANG,w=6,st=ARANG)+P('M880 1240 v60 M850 1270 h60 M940 1210 q40 20 20 60 t20 50',w=9,st=ARANG)
    kep=G(bw_kepala('tutup','tawa',0,0,0),'translate(-270 560)')
    ln=lambda q:tg(q,BW,k,84,0)[0]
    return kk+d+sr+bd+cor+kep+ln([(560,1330),(470,1400),(330,1360)])+ln([(150,1290),(110,1392),(260,1396)])+G('<text font-family="Londrina" font-size="120" fill="#5F656B">Z</text>','translate(500 820) rotate(8)')+G('<text font-family="Londrina" font-size="86" fill="#5F656B">Z</text>','translate(590 730) rotate(14)')
@ps('Bapak Wira','Menjahit tambalan',3,1.)
def bw_jahit():
    k=LANGSAT; d,p=pola('kotak','#2F6FA8','#234F7C'); o=d+tapak(k,'#7A4A2A',480,1306,14)+tapak(k,'#7A4A2A',720,1306,-14)+simpuh(p,1.04,1020,1330)+baju(BW,1.,1060)+P('M600 760 V1060',w=9)
    l,h=tg([(460,815),(318,930),(396,1080)],BW,k,84,1); r,h2=tg([(740,815),(900,880),(886,800)],BW,k,84,1)
    return o+topi(610,1246,.50,0)+l+P(f'M{h2[0]} {h2[1]} C860 860 700 900 640 1010',w=6,st='#5F656B')+P(f'M{h2[0]-34} {h2[1]-44} l44 34',w=16)+P(f'M{h2[0]-34} {h2[1]-44} l44 34',w=5,st='#EDEFF0')+r+bw_kepala('biasa','senyum',0,16)
# ---------------- MBAH KARSO
HT='#3E5A3A'
def kr_kepala(mata='senang',alis='lembut',geser=0,turun=0,senyum=1):
    d2,p2=pola('kawung',HT,'#E9D3A8'); t=f'translate({geser} {turun})'
    return E(600,520,212,176,UBAN)+muka(SAWO,mata,alis,'senyum',geser,turun,al='#8F8A85')+G(P('M480 652 Q600 610 720 652 Q700 790 600 820 Q500 790 480 652Z','#E9E4DC')+P('M562 700 Q600 724 638 700' if senyum else 'M566 716 Q600 696 634 716',w=11)+P('M470 520 l-26 -10 M470 540 l-28 2 M730 520 l26 -10 M730 540 l28 2',w=7),t)+d2+P('M386 500 C372 340 500 300 600 300 C700 300 828 340 814 500 Q600 420 386 500Z',p2)
def kr_badan(): d,p=pola('garis','#6B4425','#A66F36','#E9D3A8'); return d+kaki(SAWO,'#5B3A24')+rok(p,1.,1010,1270)+baju(HT,1.,1060)+silat()
def tongkat(x,y,r=0): return G(limb('M0 -330 Q-26 -60 0 420',26,'#8A5A34')+P('M0 -330 q-46 -40 -20 -86 M0 -300 q44 -20 40 -70',w=18,st='#8A5A34')+P('M34 -380 q50 -40 70 0 q-30 34 -70 0Z','#3FA66A',w=10),f'translate({x} {y}) rotate({r})')
def batang(x,w,y0,y1): return P(f'M{x-w/2} {y0} Q{x-w/2+16} {(y0+y1)/2} {x-w/2-26} {y1} H{x+w/2+26} Q{x+w/2-16} {(y0+y1)/2} {x+w/2} {y0}Z','#9A6A42')+''.join(P(f'M{x-w*.3+((i*37)%int(w*.6))} {y0+40+i*(y1-y0-120)/9} v{60+(i*23)%50}',w=9,st='#6B4425') for i in range(10))
@ps('Mbah Karso','Memeriksa pohon jati',2,.98,(-250,40,1500,1500))
def kr_pohon():
    l,h=tg([(460,815),(330,900),(230,820)],HT,SAWO,84,1); r,h2=lengan(1,'samping',HT,SAWO)
    return batang(80,230,60,1424)+daunjati(-28,336,-70,.9)+daunjati(210,250,64,.8,'#7DB356')+kr_badan()+l+tongkat(*h2)+r+kr_kepala('senang','lembut',-34)
@ps('Mbah Karso','Meraba pohon, tanpa batang (untuk ditempel ke pohon 3D)',2,.98,(-250,40,1500,1500))
def kr_raba():
    l,h=tg([(460,815),(330,900),(230,820)],HT,SAWO,84,1); r,h2=lengan(1,'samping',HT,SAWO)
    return kr_badan()+l+tongkat(*h2)+r+kr_kepala('senang','lembut',-34)
@ps('Mbah Karso','Mengangkat Semeru Kecil ke dahan',4,.98,(-250,-900,1700,2440))
def kr_angkat():
    a=G(sk_diangkat(),'translate(147 -742) scale(.755)')
    dh=P('M60 -330 C400 -372 760 -352 1300 -412 L1300 -292 C760 -236 400 -254 60 -214Z','#8A5A34')+P('M130 -270 q120 -20 200 -16 M960 -318 q160 -8 260 -26 M880 -290 h70',w=8,st='#5B3A20')+daunjati(190,-326,-20,.8)+daunjati(1120,-376,20,.9,'#7DB356')
    l,h=tg([(462,830),(270,690),(424,400)],HT,SAWO,84,1); r,h2=tg([(738,830),(930,690),(776,400)],HT,SAWO,84,1)
    return dh+kr_badan()+a+kr_kepala('biasa','sedih',0,-10,0)+l+r
