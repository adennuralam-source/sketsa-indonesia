"""Potongan gambar untuk adegan 6. Bentuk dan warnanya dari pose yang sudah disetujui: sk_raut dan sk_ujung (pose6.py), sk_topi (pose.py), badan Semeru 19 (semeru19.py).
Dipisah per bagian badan supaya bisa digerakkan. Cetak: python3 cetak06.py [nama ...]"""
from pose import *; import properti as pp, semeru19 as s9
A6={}
def ly(kotak=(-150,40,1500,1500),z=1.5):
    def d(f): A6[f.__name__]=dict(kotak=kotak,z=z,fn=f); return f
    return d
def seri(nama,n,fn,kotak,z=1.5): A6.update({f'{nama}_{i}':dict(kotak=kotak,z=z,fn=lambda u=i/n:fn(u)) for i in range(n+1)})
k=LANGSAT; D=lambda s:G(s,'translate(0 175)'); KB='#9A6238'
antara=lambda a,b,u:[tuple(p+(q-p)*u for p,q in zip(i,j)) for i,j in zip(a,b)]
# ---------------- SEMERU KECIL MERAUT (satuan sama dengan sk_raut)
kn=lambda g:tungkai([(600+g*50,1238),(600+g*190,1190),(600+g*150,1300)],CL,k,SD,0,124)
@ly((250,780,700,680))
def s6_r_badan(): return D(baju(BJ,.86,1045)+silat()+E(690,960,11,9,ARANG,0)+E(500,985,13,10,ARANG,0))+kn(-1)+kn(1)
LOG='translate(520 1190) rotate(-7) scale(1.12)'; KL=(-330,1000,1700,360)
runcing=P('M516 -52 L684 -8 L684 8 L516 48Z','#F0C791')+P('M516 -52 q-26 26 0 50 q-24 22 0 50',w=12)
@ly(KL)
def s6_r_kulit(): # dahan yang masih berkulit
    return G(limb('M-640 0 Q-200 16 520 0',84,KB)+P('M-560 -14 H-300 M-220 14 H60 M140 -16 H420 M-420 20 H-330 M-120 -22 h90 M250 18 h110',w=9,st='#6B4425')+P('M-250 -44 q-10 -50 30 -70 q20 40 -6 72Z',KB,w=14)+P('M120 -46 q14 -34 44 -40 q4 34 -10 44Z',KB,w=13)+E(330,0,26,15,'none',8,'#6B4425')+E(330,0,10,6,'#6B4425',0)+limb('M512 -38 Q528 0 512 38',14,'#C99058'),LOG)
@ly(KL)
def s6_r_jadi(): # batang pensil yang sudah halus, ujungnya masih tumpul
    return G(G(pp.img('pensil_batang',-580,-59,1160,118),'translate(-60 0) rotate(180)')+runcing,LOG)
l_r=tg([(480,995),(330,1070),(330,1150)],BJ,k,74,1)
@ly((230,900,340,360))
def s6_r_l(): return l_r[0]
def pisau(u):
    r,h=tg(antara([(720,995),(860,1010),(700,1126)],[(720,995),(930,1030),(890,1108)],u),BJ,k,74,1)
    return G(P('M0 0 L108 -26 Q124 -6 104 14 L0 26Z','#C9CDD0',w=14)+limb('M-70 14 L0 13',28,'#8A5A34'),f'translate({h[0]+38} {h[1]-8}) rotate({14-4*u})')+r
seri('s6_r_p',10,pisau,(560,900,680,340))
for i,(a,q) in enumerate(((30,1.),(24,.8),(36,1.15))): A6[f's6_serut_{i}']=dict(kotak=(-60,-60,160,120),z=1.5,fn=lambda a=a:P(f'M0 0 q{a} -34 {2*a} 0 q{-a*.4} 22 {-a} 8',w=20)+P(f'M0 0 q{a} -34 {2*a} 0 q{-a*.4} 22 {-a} 8',w=10,st='#E2AE70'))
# ---------------- SEMERU KECIL BERDIRI, memasang ujung arang (satuan sama dengan sk_ujung)
c_,d_=math.cos(math.radians(28)),math.sin(math.radians(28)); T=(1110,500); q=lambda u:(T[0]-u*c_,T[1]+u*d_); a_,b_,j_=q(216+715),q(108),q(205)
@ly((250,700,700,760))
def s6_u_badan(): return kaki(k,SD,.85,1230)+sk_badan()
KU=(-480,300,1750,1100)
def _ujung(bag): # ujung pensil dibagi dua: kayu yang diraut (0) dan arangnya (1)
    i=A6_id(); r='<rect x="-26" y="-80" width="150" height="160"/>' if not bag else '<rect x="-120" y="-80" width="96" height="160"/>'
    return f'<defs><clipPath id="{i}">{r}</clipPath></defs>'+G(f'<g clip-path="url(#{i})">'+pp.img('pensil_ujung',-108,-68,216,136)+'</g>',f'translate({b_[0]} {b_[1]}) rotate(152)')
_n6=[0]
def A6_id(): _n6[0]+=1; return f'u6{_n6[0]}'
@ly(KU)
def s6_u_batang(): return G(pp.img('pensil_batang',-715,-71,1430,142),f'translate({a_[0]} {a_[1]}) rotate(152)')+_ujung(0)+G(P('M-27 -20 V20',w=13),f'translate({b_[0]} {b_[1]}) rotate(152)')
@ly((960,440,220,180),2.)
def s6_u_arang(): return _ujung(1)+G(P('M-25 -17 V17',w=9),f'translate({b_[0]} {b_[1]}) rotate(152)')
@ly((230,740,340,330))
def s6_u_l(): return tg([(480,820),(330,1010),(300,930)],BJ,k,74,1)[0]
PJ=(1092,580)   # letak tangan waktu ujung arangnya persis terpasang
def pasang_ujung(u): # 0: memegang arang di depan badan, 2/3: arang terpasang, 1: tangan pindah ke batang (persis sk_ujung)
    x,y=j_[0]-6,j_[1]+92; p=((720,820),(936,900),(1176,716)),((720,820),(930,846),PJ),((720,820),(900,860),(x,y)); v=u*1.5
    return tg(antara(p[0],p[1],v) if v<=1 else antara(p[1],p[2],(v-1)*2),BJ,k,74,1)[0]
seri('s6_u_r',24,pasang_ujung,(600,480,660,460))
def kpk(mata,ml,geser,turun,al='galak'): return sk_kepala(mata,al,ml,geser,turun,ORG,(600,494,.68,3))
for n,a in dict(lihat=('biasa','datar',44,-4),senyum=('biasa','senyum',40,-4),kedip=('tutup','datar',44,-4),senyum_kedip=('tutup','senyum',40,-4),bawah=('biasa','datar',36,34),bawah_kedip=('tutup','datar',36,34),depan=('biasa','datar',0,6),depan_kedip=('tutup','datar',0,6)).items(): A6['s6_uk_'+n]=dict(kotak=(-150,0,1500,900),z=1.5,fn=lambda a=a:kpk(*a))
# ---------------- SEMERU KECIL BERDIRI DI SAMPING PENSIL: kepala tanpa topi, topinya lepas
def muka6(mata,ml='datar',g=0,t=4): return muka(k,mata,'galak',ml,g,t)+E(716+g*.35,640+t,20,12,ARANG,0)+rambut_topi(ORG)
for n,a in dict(biasa=('biasa',),tutup=('tutup',),atas=('biasa','datar',16,-14)).items(): A6['s6_m_'+n]=dict(kotak=(280,380,640,420),z=1.5,fn=lambda a=a:muka6(*a))
@ly((-150,0,1500,720))
def s6_topi(): return topi(600,494,.68,3)
TANGAN_L=((480,820),(396,926),(408,1036)); TOPI_L=((480,820),(320,860),(300,690))
seri('s6_b_l',10,lambda u:tg(antara(TANGAN_L,TOPI_L,u),BJ,k,74,1)[0],(180,560,420,580))
@ly((640,700,420,320))
def s6_b_r(): return tg([(720,820),(820,930),(880,884)],BJ,k,74,1)[0]
# ---------------- SEMERU 19 TAHUN
@ly((330,1000,540,470))
def s6_d_kaki(): return s9.berdiri('bot')
@ly((240,700,700,660))
def s6_d_badan(): return s9.dada()+s9.selendang()+s9.jaket()
_ln=lambda q:''.join(s9.lgn(q)[:2])
@ly((640,740,420,420))
def s6_d_r(): return _ln(((702,800),(800,960),(858,892)))
seri('s6_d_l',12,lambda u:_ln(antara(s9.AKI,((512,800),(330,800),(300,590)),u)),(120,400,520,760))
for n,a in dict(biasa=(),kedip=('tutup',),senyum=('tutup','datar','senyum'),bawah=('bawah','galak','datar',0,6)).items(): A6['s6_dk_'+n]=dict(kotak=(-10,60,1120,760),z=1.5,fn=lambda a=a:s9.kp(*a))
@ly((-140,-120,280,1700),1.5)
def s6_pensil(): return s9.pz(0,720)   # berdiri tegak, ujung di atas
# tampak belakang, bersepatu bot
@ly((240,700,720,780))
def s6_l_badan(): return s9.sosok(s9.berdiri('bot'),((512,800),(400,880),(392,1040)),((702,800),(828,880),(842,1040)),'',0,blkg=1,z=(1,1))
@ly((-10,40,1240,760))
def s6_l_kp(): return s9.kp_blk()
@ly((-250,-160,1650,1650))
def s6_l_pensil(): return s9.pz(600,820,-32.4)
# ---------------- PENSIL DARI DEKAT, ukuran sama dengan bahan/pensil.png (2538 x 204), digambar ulang supaya tajam waktu diperbesar
def pensil_svg():
    g='#A05D28','#BC7737','#6B3A18'; o=P('M300 18 H2282 V186 H300Z',g[0],w=26)+f'<path d="M313 82 H2270 V130 H313Z" fill="{g[1]}"/>'
    o+=''.join(P(f'M{x} {y} h{w}',w=9,st=g[2]) for x,y,w in((356,62,108),(378,123,104),(458,162,78),(766,157,70),(866,119,122),(944,91,142),(856,135,136),(1208,109,56),(1212,136,130),(1318,164,88),(1350,64,100),(1362,94,100),(1480,87,68),(1590,56,136),(1788,56,90),(1544,140,152),(1726,152,138),(1914,108,132),(2104,72,120),(2066,149,66),(1832,135,64)))
    o+=P('M300 18 L14 102 Q6 108 14 114 L300 186Z','#F1CC92',w=26)+P('M120 71 L14 102 Q6 108 14 114 L120 141 L104 106Z','#2B282B',w=20)+P('M300 20 L250 50 L272 78 L244 104 L272 132 L250 158 L300 184',INK,w=22)
    return o+P('M2280 18 H2404 V188 H2280Z','#C89E45',w=26)+P('M2318 34 V172 M2360 34 V172',w=12,st='#8A5F22')+P('M2404 24 H2486 Q2522 50 2522 104 Q2522 156 2486 184 H2404Z','#EE7684',w=26)
@ly((-40,-20,2620,250),2.4)
def s6_pensil_dekat(): return pensil_svg()
# ---------------- BUKU GAMBAR, dilihat dari atas (satuan sama dengan s5_buku)
import pose5 as p5
@ly((0,0,1500,960),2.)
def s6_buku(): return p5.s5_buku()
@ly((0,0,1500,960),2.)
def s6_lukisan_lama(): return p5.s5_lukisan()
MX,MY=1096,566
GARIS=[P(f'M{MX-128} {MY-66} C{MX-150} {MY+40} {MX-92} {MY+142} {MX} {MY+142} C{MX+92} {MY+142} {MX+150} {MY+40} {MX+128} {MY-66}',w=14,st=ARANG),
 P(f'M{MX-240} {MY-92} Q{MX-120} {MY-50} {MX} {MY-54} Q{MX+130} {MY-50} {MX+240} {MY-98} Q{MX+150} {MY-140} {MX+112} {MY-138} M{MX-240} {MY-92} Q{MX-150} {MY-140} {MX-112} {MY-136}',w=14,st=ARANG),
 P(f'M{MX-112} {MY-120} L{MX-96} {MY-262} Q{MX} {MY-300} {MX+94} {MY-264} L{MX+112} {MY-120} Q{MX} {MY-86} {MX-112} {MY-120}',w=14,st=ARANG),
 P(f'M{MX+112} {MY-152} l74 -52 l-14 58 l52 26 l-104 -8',w=12,st=ARANG),
 P(f'M{MX-126} {MY-44} l22 52 l28 -48 l30 44 l32 -46 l30 46 l34 -48 l28 44 l30 -50',w=12,st=ARANG),
 P(f'M{MX-50} {MY+32} v20',w=30,st=ARANG),P(f'M{MX+50} {MY+32} v20',w=30,st=ARANG)]
@ly((0,0,1500,960),2.)
def s6_muka_garis(): return ''.join(GARIS)
SENYUM=P(f'M{MX-50} {MY+82} Q{MX} {MY+126} {MX+50} {MY+82}',w=14,st=ARANG)
def senyum(u): # u 0 senyum, 1 datar, sedikit di atas 1 melengkung ke bawah
    e=44*(1-u); y=MY+82+12*u; s=50-8*u; return P(f'M{MX-s} {y} Q{MX} {y+e} {MX+s} {y}',w=14,st=ARANG)
A6.update({f's6_sy_{i}':dict(kotak=(MX-100,MY+20,200,140),z=2.,fn=lambda u=i/12:senyum(u)) for i in range(16)})   # 12 = datar, 13-15 = kebablasan
@ly((-140,-220,1900,1700),1.4)
def s6_pensil_gores(): # (0,0) = ujung arang. Dua tangan kecil memegang pensil besar
    b=G(G(pensil_svg(),'translate(-10 -108)'),'rotate(44) scale(1.3)'); r=math.radians(44); u=lambda s,o=0:(s*math.cos(r)-o*math.sin(r),s*math.sin(r)+o*math.cos(r)); o=''
    for s,(tx,ty) in((980,(1500,420)),(700,(520,1500))):
        x,y=u(s); o+=limb(f'M{x+(tx-x)*.10} {y+(ty-y)*.10} Q{(x+tx)/2+70} {(y+ty)/2+70} {tx} {ty}',150,BJ)+E(x,y,96,88,k)+P(f'M{x-56} {y-40} q26 10 34 40 M{x-20} {y-66} q26 14 30 44',w=12)
    return b+o
@ly((-120,-160,1300,1300),1.4)
def s6_tangan(): # tangan s5_tangan_arang tanpa arangnya
    return limb('M196 204 Q420 420 820 1010',138,BJ)+P('M330 300 q40 26 66 70 M470 520 q30 20 50 56',w=9,st='#CDBFA0')+E(118,122,84,78,k)+P('M66 72 q-34 14 -26 54 M96 172 q-6 22 14 36 M136 182 q0 18 16 28',w=12)
@ly((-60,-60,200,200),1.6)
def s6_arang(): return P('M8 8 L74 74',w=46)+P('M8 8 L74 74',w=22,st=ARANG)
for i,p in enumerate(('M-16 -10 L10 -16 L18 6 L-6 18Z','M-12 -8 L8 -14 L16 4 L0 14Z','M-9 -6 L8 -8 L8 8 L-8 6Z')): A6[f's6_arang_p{i}']=dict(kotak=(-40,-40,80,80),z=1.6,fn=lambda p=p:P(p,ARANG,w=9))
# ---------------- INGATAN: Semeru Kecil memeluk dahan (garis arang saja, dari sk4_d_badan dan sk4_d_tangan adegan 4)
@ly((-150,0,1500,1420),1.)
def s6_ingat():
    l,_=tg([(480,820),(330,930),(430,1050)],BJ,k,74,1); r,_=tg([(720,820),(870,930),(770,1050)],BJ,k,74,1)
    return tungkai([(540,1080),(520,1190),(500,1280)],CL,k,SD,8)+tungkai([(660,1080),(690,1190),(716,1270)],CL,k,SD,-10)+sk_badan(0)+buku(600,925,3,.94,0)+l+r+sk_kepala('tutup','sedih','datar',0,14,HIT,(600,506,.68,2))
