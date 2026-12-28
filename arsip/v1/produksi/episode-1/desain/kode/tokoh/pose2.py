"""Potongan badan untuk adegan 2, supaya tangan dan kepala bisa bergerak. Bentuk dan warnanya dari pose.py, tidak ada desain yang diubah.
Cetak: python3 cetakpose.py pose2 A2   lalu   python3 goresan.py (jalur goresan arang, untuk gambar yang muncul pelan-pelan)"""
from pose import *; from pose import _h
import properti as pp
A2={}
def ly(kotak=(-150,40,1500,1500)):
    def d(f): A2[f.__name__]=dict(kotak=kotak,fn=f); return f
    return d
BK=(-150,200,1800,1300); LIDAH=P('M644 690 q18 34 36 -4',"#F28A90",w=9)
# ---- Semeru Kecil. a = menggambar ke kanan layar, b = ke kiri layar
@ly()
def sk2_badan_a():
    l,h=tg([(480,815),(400,905),(420,1000)],BJ,LANGSAT,74,1); return kaki(LANGSAT,SD,.85,1230)+sk_badan()+buku(h[0]-22,h[1]+6,-8,.86)+l
@ly()
def sk2_lengan_a(): r,h=tg([(720,815),(850,850),(960,815)],BJ,LANGSAT,74,1); return arang(h[0]+26,h[1]-4,84)+r
@ly()
def sk2_badan_b():
    r,h=tg([(720,815),(800,905),(780,1000)],BJ,LANGSAT,74,1); return kaki(LANGSAT,SD,.85,1230)+sk_badan()+buku(h[0]+22,h[1]+6,8,.86)+r
@ly()
def sk2_lengan_b(): l,h=tg([(480,815),(350,850),(240,815)],BJ,LANGSAT,74,1); return arang(h[0]-26,h[1]-4,-84)+l
@ly()
def sk2_k_biasa(): return sk_kepala('biasa','galak','senyum',34)+LIDAH
@ly()
def sk2_k_kedip(): return sk_kepala('tutup','galak','senyum',34)+LIDAH
@ly()
def sk2_k_depan(): return sk_kepala('biasa','galak','senyum',0)
@ly()
def sk2_k_depan_kedip(): return sk_kepala('tutup','galak','senyum',0)
@ly()
def sk2_k_tawa(): return sk_kepala('senang','galak','tawa',10)
@ly()
def sk2_k_kiri(): return sk_kepala('biasa','galak','senyum',-34,14)
@ly()
def sk2_k_kiri_kedip(): return sk_kepala('tutup','galak','senyum',-34,14)
@ly()
def sk2_k_kaget(): return sk_kepala('lebar','naik','takut',-26,4)
@ly()
def sk2_k_kiri_tawa(): return sk_kepala('senang','galak','tawa',-26,6)
# ---- Bapak Wira tengkurap
def bwk(mata,alis,ml,geser=0,turun=0): return E(600,520,214,180,HIT)+muka(LANGSAT,mata,alis,ml,geser,turun,al=HIT)+P(f'M{548+geser} {646+turun} Q{600+geser} {622+turun} {652+geser} {646+turun}',w=13,st=HIT)+rambut_depan(HIT,'pendek')
gk=lambda s:G(s,'translate(-270 560)')
@ly(BK)
def bw2_badan():
    k=LANGSAT; d,p=pola('kotak','#2F6FA8','#234F7C'); kk=''.join(E(x,y,34,56,k)+P(f'M{x+16} {y-34} h14 M{x+22} {y-12} h12 M{x+22} {y+10} h12 M{x+16} {y+32} h12',w=7) for x,y in((1508,1262),(1520,1346)))
    return kk+d+P('M1010 1090 C1140 1060 1330 1130 1476 1190 L1484 1384 C1330 1410 1130 1410 990 1400Z',p)+P('M520 1130 C640 1020 860 1010 1030 1080 C1070 1180 1060 1310 1020 1404 L500 1404 C470 1310 470 1200 520 1130Z',BW)
ln=lambda q:tg(q,BW,LANGSAT,84,0)[0]
@ly(BK)
def bw2_lengan(): return ln([(560,1330),(470,1400),(330,1360)])+ln([(150,1290),(110,1392),(260,1396)])
@ly(BK)
def bw2_lengan_minta(): return ln([(150,1290),(110,1392),(260,1396)])+ln([(560,1340),(610,1392),(500,1262)])
@ly(BK)
def bw2_k_tidur(): return gk(bwk('tutup','lembut','tawa'))
@ly(BK)
def bw2_k_kaget(): return gk(bwk('lebar','naik','datar',20,-6))
@ly(BK)
def bw2_k_marah(): return gk(bwk('biasa','galak','cemberut',46,-10))
@ly(BK)
def bw2_k_minta(): return gk(bwk('biasa','lembut','senyum',34,-8))
@ly(BK)
def bw2_k_senang(): return gk(bwk('senang','lembut','tawa',24,-4))
@ly(BK)
def bw2_zz(): return G('<text font-family="Londrina" font-size="120" fill="#FFF4DC" stroke="#1E1A1A" stroke-width="16" stroke-linejoin="round" paint-order="stroke">Z</text>','translate(500 820) rotate(8)')
# ---- coretan arang, tiap goresan satu entri supaya bisa muncul berurutan
C_PUNGGUNG=[P('M700 1160 l50 -66 38 44 26 -28 50 62',w=9,st=ARANG),P('M892 1128 q30 -44 60 0 q-30 44 -60 0',w=9,st=ARANG),P('M700 1290 C700 1206 830 1206 830 1290 C830 1376 700 1376 700 1290Z',w=9,st=ARANG),P('M712 1246 l-8 -30 M738 1226 l-4 -30 M766 1220 v-30 M794 1226 l6 -30 M818 1246 l10 -28',w=9,st=ARANG),P('M742 1272 v10',w=15,st=ARANG),P('M788 1272 v10',w=15,st=ARANG),P('M742 1330 q23 20 46 0',w=9,st=ARANG),P('M900 1232 v60 M870 1262 h60',w=9,st=ARANG),P('M948 1216 q40 20 20 60 t20 50',w=9,st=ARANG)]
C_KUMIS=[P('M640 1270 q40 -36 76 0 q40 -36 78 0 q-40 40 -78 12 q-40 28 -76 -12Z',ARANG,w=6,st=ARANG,x='transform="translate(249 412) scale(.72)"')]
C_KARUNG=[P('M150 330 l60 -84 46 56 30 -34 62 80',w=12,st=ARANG),E(330,222,22,22,'none',12,ARANG),P('M170 420 h70 v60 h-70Z',w=11,st=ARANG),P('M160 424 l45 -44 45 44',w=11,st=ARANG),P('M300 480 v-60 M300 420 q-34 -22 -40 6 M300 420 q34 -22 40 6 M300 420 q-10 -40 14 -46',w=11,st=ARANG)]
# urutan dinding: orang dulu (kanan), matahari, gunung, burung, jadi Semeru bergeser ke kiri dan tidak menutupi gambarnya
C_DINDING=[E(660,330,22,22,'none',12,ARANG),P('M660 410 v-56 M660 354 l-26 26 M660 354 l26 26 M660 410 l-20 34 M660 410 l20 34',w=12,st=ARANG),P('M660 300 q-8 -24 12 -30',w=10,st=ARANG),E(560,276,30,30,'none',13,ARANG),P('M560 400 v-90 M560 310 l-40 40 M560 310 l40 40 M560 400 l-30 46 M560 400 l30 46',w=13,st=ARANG),E(560,120,44,44,'none',14,ARANG),P('M560 40 v-24 M560 200 v24 M480 120 h-24 M640 120 h24 M504 64 l-16 -16 M616 64 l16 -16',w=12,st=ARANG),P('M480 400 L360 220 L290 310 L190 170 L40 400',w=15,st=ARANG),P('M220 100 q24 -20 44 0 q24 -20 44 0 M70 60 q30 -26 56 0 q30 -26 56 0',w=11,st=ARANG)]
@ly(BK)
def c_punggung(): return ''.join(C_PUNGGUNG)
@ly(BK)
def c_kumis(): return ''.join(C_KUMIS)
@ly((0,0,520,600))
def c_karung(): return ''.join(C_KARUNG)
@ly((0,0,760,460))
def c_dinding(): return ''.join(C_DINDING)
@ly((0,0,520,600))
def karung_polos():
    s=pp.karung(); i=s.index(P('M150 330 l60 -84 46 56 30 -34 62 80',w=12,st=ARANG)); return s[:i]
# ---- Mbah Karso
@ly((-250,40,1500,1500))
def kr2_badan(): return kr_badan()
@ly((-250,40,1500,1500))
def kr2_lengan(): return tg([(460,815),(330,900),(230,820)],HT,SAWO,84,1)[0]
@ly((-250,40,1500,1500))
def kr2_depan(): r,h2=lengan(1,'samping',HT,SAWO); return tongkat(*h2)+r+kr_kepala('senang','lembut',-34)
GORES=dict(c_punggung=C_PUNGGUNG,c_kumis=C_KUMIS,c_karung=C_KARUNG,c_dinding=C_DINDING)
