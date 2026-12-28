"""Properti episode 1, garis dan pewarnaannya sama dengan orang.py. Cetak: python3 cetakpose.py properti PROP [nama ...]"""
import base64,os
from pose import *
PROP={}
def pr(judul,adegan,kotak,kel='benda'):
    def d(f): PROP[f.__name__]=dict(judul=judul,adegan=adegan,kotak=kotak,kel=kel,skala=1,fn=f); return f
    return d
def img(n,x,y,w,h,t=''): return f'<image href="data:image/png;base64,{base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f"bahan/{n}.png"),"rb").read()).decode()}" x="{x}" y="{y}" width="{w}" height="{h}" {t}/>'
import re
def besar(s,k,b=1.35): return re.sub(r'stroke-width="([\d.]+)"',lambda m:f'stroke-width="{float(m[1])*b/k:.1f}"',s)   # benda kecil diperbesar tanpa garisnya ikut menebal
def TX(t,x,y,s,f=INK,x2='',a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Londrina" font-size="{s}" fill="{f}" {x2}>{t}</text>'
KY,KYT,KYM='#9A6A42','#6B4425','#B98A5A'
def serat(*d): return ''.join(P(i,w=8,st=KYT) for i in d)
# ---------- kaki Semeru (gambar asli 1685 px, kaki diganti)
OX,OY=0,0
def _semeru(kaki_): 
    return f'<g transform="scale(.6)"><g transform="translate(0 -32)">{kaki_}</g></g><!--polos--><g transform="scale(.6)">{img("semeru_tanpakaki",0,0,1685,2188)}</g><!--/polos-->'
def _bot(c,x): 
    t=tua(c,.72); return P(f'M{x-84} 2120 L{x-92} 2216 Q{x-150} 2240 {x-150} 2300 H{x+150} Q{x+150} 2240 {x+92} 2216 L{x+84} 2120Z',c,w=36)+P(f'M{x-96} 2262 Q{x-86} 2236 {x-56} 2230',w=16,st=muda(c,.55))+P(f'M{x-88} 2208 Q{x} 2232 {x+88} 2208',w=16,st=t)+P(f'M{x-160} 2296 H{x+160} V2340 H{x-160}Z','#E9DDBF',w=34)
def _telanjang(x): 
    k=LANGSAT; return P(f'M{x-46} 2130 V2230 Q{x-120} 2262 {x-116} 2318 Q{x-110} 2342 {x} 2342 Q{x+110} 2342 {x+116} 2318 Q{x+120} 2262 {x+46} 2230 V2130Z',k,w=36)+P(f'M{x-58} 2338 v-30 M{x-18} 2338 v-34 M{x+22} 2338 v-34 M{x+62} 2338 v-30',w=16)
XK=(694,1060)
@pr('Sepatu bot, pilihan A','1, 6, 7, 8',(-30,-20,1080,1460),'semeru')
def bot_a(): return _semeru(_bot('#6E7F4E',XK[0])+_bot('#6E7F4E',XK[1]))
def _bottinggi(c,x):
    t=tua(c,.72); return P(f'M{x-112} 2036 Q{x} 2066 {x+112} 2036 L{x+100} 2210 Q{x+150} 2240 {x+150} 2300 H{x-150} Q{x-150} 2240 {x-100} 2210Z',c,w=36)+P(f'M{x-106} 2088 Q{x} 2118 {x+106} 2088',w=16,st=t)+P(f'M{x-66} 2120 V2190 M{x-96} 2262 Q{x-86} 2236 {x-56} 2230',w=16,st=muda(c,.55))+P(f'M{x-160} 2296 H{x+160} V2340 H{x-160}Z','#E9DDBF',w=34)
@pr('Sepatu bot, pilihan B','1, 6, 7, 8',(-30,-20,1080,1460),'semeru')
def bot_b(): c='#6E7F4E'; return f'<!--polos--><g transform="scale(.6)">{img("semeru_tanpakaki",0,0,1685,2188)}</g><!--/polos--><g transform="scale(.6)"><g transform="translate(0 -32)">{_bottinggi(c,XK[0])}{_bottinggi(c,XK[1])}</g></g>'
@pr('Tanpa alas kaki','9, 10, 11',(-30,-20,1080,1460),'semeru')
def kaki_telanjang(): return _semeru(_telanjang(XK[0])+_telanjang(XK[1]))
def _botlepas(c,x,y,r=0,s=1.): return G(P('M-70 -190 L-74 -20 Q-78 60 -70 96 H180 Q196 20 110 -4 Q78 -14 74 -50 L78 -190Z',c)+P('M-70 -190 Q4 -166 78 -190 Q4 -214 -70 -190Z','#33302C')+P('M-76 90 H186 V122 H-76Z','#E9DDBF')+P('M-50 -140 V-30',w=9,st=muda(c,.5))+P('M-72 -150 Q4 -126 76 -150',w=9,st=tua(c,.7)),f'translate({x} {y}) rotate({r}) scale({s})')
@pr('Bot tertelan lumpur','8',(0,0,760,460))
def bot_lumpur():
    c='#6E7F4E'; return G(_botlepas(c,250,220,-16)+_botlepas(c,520,250,14),'')+P('M20 380 C60 300 130 330 180 300 C240 270 300 330 380 310 C450 290 520 330 590 306 C660 300 720 330 740 390 C700 440 60 446 20 380Z','#7A5236')+P('M120 380 q60 -22 120 0 M330 396 q70 -24 150 0 M560 376 q50 -18 100 4',w=9,st='#5B3A24')+E(110,300,16,16,'#7A5236',11)+E(420,262,12,12,'#7A5236',10)+E(660,276,18,16,'#7A5236',11)
# ---------- pengenalan
@pr('Topi setengah jadi','3',(0,0,860,520))
def topi_setengah(): return anyaman(430,300,1.05)
@pr('Kain merah putih dan jarum','3',(0,0,560,460))
def tambalan(): return G(P('M-130 -90 H130 V0 H-130Z','#E3192B',w=0)+P('M-130 0 H130 V90 H-130Z','#FFFFFF',w=0)+P('M-130 -90 H130 V90 H-130Z'),'translate(230 240) rotate(-7)')+P('M372 300 C440 380 520 330 470 250 C440 200 400 210 420 160',w=6,st='#8F8A85')+P('M360 316 L452 100',w=22)+P('M360 316 L452 100',w=8,st='#EDEFF0')
@pr('Buku gambar','2–5, 20B',(0,0,420,420))
def buku_gambar(): return besar(buku(210,210,-6,1.7),1.7)
@pr('Buku gambar penuh coretan','3',(0,0,560,320))
def buku_coretan(): return bukubuka(280,170,1.08,KUSUT)
@pr('Arang','2–6',(0,0,340,220))
def arang_(): return P('M60 150 L90 96 L170 78 L262 60 L286 96 L250 134 L150 158Z',ARANG)+P('M110 110 L176 96 L240 84',w=9,st='#6B645E')+E(66,186,16,8,ARANG,0)+E(300,150,12,7,ARANG,0)
@pr('Karung beras digambari','2',(0,0,520,600))
def karung():
    return P('M120 110 C60 260 50 440 90 548 Q260 592 430 548 C470 440 460 260 400 110 Q260 150 120 110Z','#E6D2A4')+P('M120 110 C90 70 130 40 170 62 Q260 20 350 62 C390 40 430 70 400 110 Q260 150 120 110Z','#D9BE86')+P('M116 116 Q260 156 404 116',w=26)+P('M116 116 Q260 156 404 116',w=11,st='#B98A5A')+P('M150 500 q12 -20 0 -40 M400 470 q-14 -20 0 -44',w=8,st='#B98A5A')+P('M150 330 l60 -84 46 56 30 -34 62 80',w=12,st=ARANG)+E(330,222,22,22,'none',12,ARANG)+P('M170 420 h70 v60 h-70Z M160 424 l45 -44 45 44',w=11,st=ARANG)+P('M300 480 v-60 M300 420 q-34 -22 -40 6 M300 420 q34 -22 40 6 M300 420 q-10 -40 14 -46',w=11,st=ARANG)
@pr('Coretan di dinding','2',(0,0,760,460))
def dinding(): return P('M40 400 L190 170 L290 310 L360 220 L480 400',w=15,st=ARANG)+E(560,120,44,44,'none',14,ARANG)+P('M560 40 v-24 M560 200 v24 M480 120 h-24 M640 120 h24 M504 64 l-16 -16 M616 64 l16 -16',w=12,st=ARANG)+P('M560 400 v-90 M560 310 l-40 40 M560 310 l40 40 M560 400 l-30 46 M560 400 l30 46',w=13,st=ARANG)+E(560,276,30,30,'none',13,ARANG)+P('M660 410 v-56 M660 354 l-26 26 M660 354 l26 26 M660 410 l-20 34 M660 410 l20 34',w=12,st=ARANG)+E(660,330,22,22,'none',12,ARANG)+P('M660 300 q-8 -24 12 -30',w=10,st=ARANG)+P('M70 60 q30 -26 56 0 q30 -26 56 0 M220 100 q24 -20 44 0 q24 -20 44 0',w=11,st=ARANG)
@pr('Peta, satu desa dihapus','5',(0,0,1120,720))
def peta():
    ij='#A9B98A'; o=P('M60 70 Q300 40 560 66 T1060 60 Q1040 220 1062 360 T1050 650 Q800 676 560 652 T64 656 Q84 500 62 360 T60 70Z','#F3E3BC')+P('M100 110 Q300 90 560 108 T1020 104 M100 616 Q330 632 560 612 T1016 612',w=6,st='#C9A66B')
    pl=['M150 170 C200 160 250 230 300 290 C350 340 400 380 396 420 C370 450 320 410 280 360 C230 300 150 230 150 170Z','M400 480 C460 460 540 480 610 500 C640 512 630 540 590 538 C520 540 440 530 400 510Z','M450 210 C500 160 590 180 620 230 C630 290 600 350 560 380 C500 390 450 360 440 310 C430 270 430 240 450 210Z','M690 230 C740 210 780 220 790 236 C760 250 726 250 720 270 C750 280 780 276 790 292 C760 306 736 300 734 320 C750 350 770 370 756 390 C730 390 712 350 704 330 C690 350 690 390 670 384 C664 340 684 300 680 270Z','M640 520 q24 -14 44 4 q-6 24 -34 20Z','M706 530 q40 -16 80 2 q-20 22 -76 14Z M810 536 q44 -20 84 0 q-30 24 -84 12Z','M836 250 q20 -20 30 6 q-6 30 -28 20Z M850 320 q30 -14 44 8 q-20 22 -44 6Z M812 380 q18 -14 32 2 q-10 18 -32 10Z','M900 270 C940 250 960 300 1000 300 C1030 320 1026 400 1020 440 C980 440 960 400 930 380 C900 360 910 330 880 320Z']
    o+=''.join(P(d,ij,w=12) for d in pl)
    for x,y in((230,260),(330,360),(440,498),(580,516),(520,250),(560,330),(724,300),(662,526),(744,536),(866,334),(970,340)): o+=E(x,y,9,9,INK,0)
    o+=E(510,506,40,30,'#EFE2C4',0)+P('M478 500 q14 -18 30 0 t30 0 M484 520 q14 -14 26 0 t26 0',w=6,st='#CDBB92')+''.join(E(x,y,5,4,'#E98AA0',0) for x,y in((470,556),(496,566),(530,560),(556,570)))
    return o+G(P('M-60 -34 H60 V34 H-60Z','#ED7785')+P('M-60 -34 H-10 V34 H-60Z','#5C86B8')+P('M-10 -34 V34',w=11),'translate(560 446) rotate(-34)')
# ---------- pensil
@pr('Pensil besar dan bagiannya','6',(0,0,1660,580))
def pensil(): s=.57; return img('pensil',40,40,2538*s,204*s)+img('pensil_ujung',40,250,308*s,193*s)+img('pensil_batang',270,250,2030*s,202*s)+img('pensil_penghapus',1462,250,274*s,204*s)+P('M120 500 L420 452 L426 476 L130 540Z','#C9CDD0')+limb('M424 466 L560 444',34,'#8A5A34')
@pr('Papan larangan','7',(0,0,640,760))
def papan(): return limb('M190 300 V740',30,'#8E9296')+limb('M450 300 V740',30,'#8E9296')+P('M60 90 H580 V400 H60Z','#A9ADB1')+P('M84 114 H556 V376 H84Z','none',w=8,st='#6F757B')+TX('DILARANG',320,220,104)+TX('MASUK',320,316,104)+TX('TANAH RAWAN',320,360,40,'#4A4F55')+E(104,134,8,8,'#6F757B',0)+E(536,134,8,8,'#6F757B',0)+E(104,356,8,8,'#6F757B',0)+E(536,356,8,8,'#6F757B',0)
# ---------- warung
def centong_(x,y,r=0,s=1.): return G(limb('M0 80 V-150',20,'#C98E4E')+E(0,-190,52,62,'#C98E4E')+E(0,-190,28,36,'#A66F36',0),f'translate({x} {y}) rotate({r}) scale({s})')
@pr('Centong Bu Tum','10, 11',(0,0,360,460))
def centong(): return centong_(150,340,18)
@pr('Dompet','10',(0,0,320,300))
def dompet(): return besar(G(P('M-60 -40 H60 V44 H-60Z','#8A5A34')+P('M-60 0 H60',w=8)+E(38,16,8,8,'#F2B632',5)+P('M-44 -40 v-24 h84 v24','#7FBF7A',w=9),'translate(160 160) rotate(6) scale(1.7)'),1.7)
@pr('Jam tangan','10',(0,0,320,300))
def jam(): return P('M60 160 Q160 110 260 160',w=60)+P('M60 160 Q160 110 260 160',w=28,st='#8A5A34')+E(160,136,64,64,'#FFF8E6')+P('M160 136 v-36 M160 136 h26',w=10)
@pr('Gorengan bekas gigitan','10',(0,0,320,300))
def gorengan(): return besar(G(P('M-56 10 C-60 -50 -10 -64 24 -50 C30 -28 52 -26 60 -10 C62 40 20 56 -10 50 C-44 50 -56 30 -56 10Z','#D9982A')+P('M-26 -10 l14 10 M0 14 l16 6 M-30 24 l10 6',w=7,st='#8A5A20'),'translate(160 154) scale(1.9)'),1.9)
def pintu_(x,y,r=0,s=1.): return G(P('M-150 -330 H150 V330 H-150Z','#2FA7A0')+P('M-112 -290 H112 V-60 H-112Z','#BFE8E2')+P('M-80 -110 L-20 -250 M-30 -100 L30 -240',w=10,st='#FFFFFF')+P('M-112 -20 H112 V290 H-112Z','#24877F',w=11)+P('M-112 60 H112 M-112 140 H112 M-112 220 H112',w=8,st='#1A6660')+E(112,20,16,16,'#F2B632',10)+P('M-150 -250 h-34 v44 h34 M-150 200 h-34 v44 h34','#8C959B',w=11)+TX('BUKA',0,-150,74,'#1A1817'),f'translate({x} {y}) rotate({r}) scale({s})')
@pr('Pintu warung copot','9, 10',(0,0,560,800))
def pintu(): return pintu_(290,400,6)
@pr('Tiga piring nasi','11',(0,0,620,560))
def piring():
    pg=lambda y,isi='':isi+P(f'M90 {y} Q310 {y+96} 530 {y} Q500 {y+92} 380 {y+104} H240 Q120 {y+92} 90 {y}Z','#F4F1EA')+P(f'M140 {y+44} Q310 {y+100} 480 {y+44}',w=9,st='#5C86B8')
    nasi=E(310,258,196,44,'#F4F1EA')+P('M170 256 C170 150 240 96 310 96 C380 96 450 150 450 256 Q310 300 170 256Z','#FFFDF6')+P('M230 190 l16 -8 M290 150 l16 6 M350 190 l14 -10 M270 224 l16 4 M390 226 l14 -6',w=8,st='#CFC7B4')+P('M360 150 C410 110 470 120 486 160 C500 200 450 230 410 214 C380 206 350 180 360 150Z','#A85A2A')+P('M480 150 l44 -34',w=26)+P('M480 150 l44 -34',w=10,st='#FFF4DC')+P('M196 214 q-40 -20 -56 -60 q50 -6 74 36Z','#5E9B47',w=12)
    return pg(420)+pg(340)+nasi+pg(258)+P('M250 60 q-20 -24 0 -44 M330 56 q-20 -24 0 -44',w=10,st='#8F8A85')
def sandal_(x,y,r,s=1.): return G(P('M-60 -150 C-80 -60 -50 0 -64 90 C-70 150 60 150 56 90 C44 0 84 -60 60 -150 C40 -200 -40 -200 -60 -150Z','#FF8FB8')+P('M0 -128 L-58 -40 M0 -128 L62 -40',w=34)+P('M0 -128 L-58 -40 M0 -128 L62 -40',w=16,st='#D0567E')+E(0,-130,10,10,'#D0567E',8),f'translate({x} {y}) rotate({r}) scale({s})')
@pr('Sandal pink Bu Tum','11, 20B',(0,0,520,460))
def sandal(): return sandal_(170,250,-16)+sandal_(350,240,20)
@pr('Bon utang pintu','10',(0,0,420,480))
def bon(): return G(P('M-130 -180 H130 V170 L98 146 66 170 34 146 0 170 -34 146 -66 170 -98 146 -130 170Z','#FFF8E6')+TX('WARUNG BU TUM',0,-126,40)+P('M-100 -98 H100',w=6)+TX('Pintu 1',-100,-44,42,INK,'','start')+TX('35.000',0,60,92,'#6B3FA0')+P('M-70 86 H70',w=9,st='#6B3FA0')+TX('BELUM LUNAS',0,126,38,'#5F656B'),'translate(210 240) rotate(-4)')
def bunga5(x,y,s,c): return G(''.join(f'<ellipse cx="0" cy="-22" rx="15" ry="22" fill="{c}" stroke="{INK}" stroke-width="8" transform="rotate({q})"/>' for q in range(0,360,72))+E(0,0,11,11,'#FFD45E',7),f'translate({x} {y}) scale({s})')
def roda(x,y,r=112): return E(x,y,r,r,'#2B2B2E',18)+E(x,y,r*.55,r*.55,'#C9CDD0',13)+E(x,y,r*.18,r*.18,INK,0)+''.join(E(x+r*.36*math.cos(math.radians(a)),y+r*.36*math.sin(math.radians(a)),7,7,INK,0) for a in range(0,360,60))
def truk_(buka=0):
    U,UT,KG,TS='#7A4FB5','#5A3A8E','#F2B632','#2FA7A0'
    o=P('M130 900 H1880 V960 H130Z','#4A4F55')
    # bak warung
    o+=P('M130 250 H1270 V910 H130Z',U)+P('M130 780 H1270 V910 H130Z',KG)+''.join(bunga5(x,846,1.,c) for x,c in zip(range(200,1260,118),['#FF8FB8','#FFF4DC','#7FE0D2']*4))+P('M130 780 H1270',w=14)
    # atap dan lampu
    o+=P('M90 250 L130 180 H1270 L1310 250Z',TS)+''.join(P(f'M{x} 250 v46 q36 34 72 0 v-46Z','#FFF4DC' if i%2 else '#F08A24',w=12) for i,x in enumerate(range(100,1300,72)))
    o+=P('M90 330 Q280 410 470 336 Q680 420 890 336 Q1090 412 1300 330',w=8)+''.join(E(x,y,17,21,c,9) for x,y,c in((170,366,'#FFE27A'),(280,386,'#7FE0D2'),(390,370,'#FFB0C8'),(560,372,'#FFE27A'),(680,392,'#7FE0D2'),(800,372,'#FFB0C8'),(980,370,'#FFE27A'),(1090,386,'#7FE0D2'),(1200,368,'#FFB0C8')))
    # jendela warung
    o+=P('M200 430 H820 V700 H200Z','#FFD98A')+P('M200 560 H820',w=8,st=KYT)+''.join(P(f'M{x} 556 v-70 q0 -20 14 -26 v-22 h20 v22 q14 6 14 26 v70Z',c,w=10) for x,c in((240,'#8A3F2A'),(310,'#5FA63C'),(380,'#F2B632')))+E(520,500,62,50,'#C9CDD0',12)+P('M458 500 H582',w=10)+P('M640 556 v-60 h110 v60Z','#F4F1EA',w=11)+P('M664 496 v-26 h62 v26',w=9)+P('M180 700 H840 V744 H180Z',KYM)+P('M200 430 L176 376 H844 L820 430Z','#F6EAD2',w=13)
    o+=P('M250 700 v-60 h70 v60 M340 700 v-44 h60 v44','#BFE3C6',w=10)
    # pintu
    o+=P('M905 410 H1190 V910 H905Z','#3A2A20' if buka else TS)
    o+=(P('M930 440 H1166 V900 H930Z','#FFD98A',w=0)+P('M930 700 H1166 M960 900 V700 M1130 900 V700',w=10,st=KYT)+P('M905 480 h-26 v40 h26 M905 780 h-26 v40 h26','#8C959B',w=10)) if buka else G(pintu_(0,0,0,.75),'translate(1047 660)')
    o+=P('M880 910 H1216 V952 H880Z',KYM)+P('M900 952 H1196 V990 H900Z',KYT)
    # papan nama
    o+=G(P('M-330 -72 H330 V72 H-330Z',KYM)+serat('M-300 -40 q80 10 160 0','M120 44 q80 -10 170 0')+TX('WARUNG BU TUM',0,34,108,'#FFF8E6',f'stroke="{INK}" stroke-width="16" paint-order="stroke" stroke-linejoin="round" letter-spacing="4"'),'translate(660 108) rotate(-2)')+P('M400 186 V150 M930 176 V140',w=15)
    # kabin
    o+=P('M1300 910 V430 Q1306 396 1340 392 H1600 Q1640 394 1664 430 L1756 620 Q1868 640 1880 700 V910Z',TS)+P('M1356 446 H1580 Q1604 446 1616 468 L1688 616 H1356Z','#BFE8E2')+P('M1410 590 L1470 470 M1470 596 L1530 476',w=11,st='#FFFFFF')+P('M1330 700 H1880',w=12)+P('M1330 760 H1840',w=22)+P('M1330 760 H1840',w=9,st=KG)+E(1826,690,34,40,'#FFF1B8',14)+P('M1360 660 h70',w=22)+P('M1360 660 h70',w=8,st='#C9CDD0')+P('M1500 446 V910',w=9)+P('M1840 840 H1920 V920 H1840Z','#C9CDD0')
    o+=roda(390,960)+roda(640,960)+roda(1580,960)+P('M250 900 a146 146 0 0 1 530 0',w=0)
    return o+P('M1270 300 h36 v110 h-36Z','#8C959B',w=11)+P('M150 180 v-60 h60 v60','#8C959B',w=13)+P('M180 112 q-34 -34 6 -62 q34 -24 0 -56',w=13,st='#8F8A85')
@pr('Truk warung Bu Tum','8–11, 20B',(40,-20,1920,1130),'kendaraan')
def truk(): return truk_()
@pr('Truk warung tanpa pintu','9–11',(40,-20,1920,1130),'kendaraan')
def truk_copot(): return truk_(1)
# ---------- tambang
@pr('Truk tambang Kekaisaran','12, 13',(40,120,1500,860),'kendaraan')
def truk_tambang():
    a,b,c='#8C9196','#6F757B','#A9ADB1'; o=P('M150 720 H1440 V790 H150Z','#3A3E43')+P('M120 330 H980 L940 700 H240Z',b)+P('M120 330 H980 V384 H132Z',c)+''.join(P(f'M{x} 400 L{x+16} 690',w=11) for x in(330,480,630,780))+P('M190 330 L300 236 L390 280 L500 190 L620 262 L720 210 L820 280 L920 330Z','#5B5348')+P('M300 300 l40 -20 M560 270 l40 -16 M740 290 l40 -14',w=9,st='#3A342C')
    o+=P('M1010 720 V330 H1300 L1410 520 V720Z',a)+P('M1060 380 H1270 L1344 520 H1060Z','#23262A')+P('M1090 450 h70 M1200 450 h70',w=26,st='#F2B632')+P('M1376 600 h56 v56 h-56Z','#FFF1B8',w=13)+TX('LURUS',590,580,150,'#D9DCDE',f'stroke="{INK}" stroke-width="14" paint-order="stroke" letter-spacing="10"')
    return o+roda(370,800,130)+roda(720,800,130)+roda(1230,800,130)
@pr('Lampu sorot','12–14',(0,0,560,900))
def lampu(): return limb('M280 330 L120 860',22,'#6F757B')+limb('M280 330 L440 860',22,'#6F757B')+P('M196 610 H364 M160 730 H400',w=26)+P('M196 610 H364 M160 730 H400',w=9,st='#8E9296')+''.join(G(P('M-90 -70 H90 V70 H-90Z','#4A4F55')+P('M-66 -48 H66 V48 H-66Z','#FFF1B8',w=10)+P('M-22 -48 V48 M22 -48 V48',w=7),f'translate({x} {y}) rotate(-6)') for x,y in((170,130),(380,112),(180,290),(390,272)))
def nisan_(x,y,r=0,s=1.,g=''): return G(P('M-92 210 V-120 L-46 -196 H46 L92 -120 V210Z',KY)+P('M-92 -120 L-46 -196 H46 L92 -120 L46 -164 H-46Z',KYM,w=11)+serat('M-66 160 V70','M-70 -60 V-100','M66 150 V90','M70 -40 V-96','M0 190 V130')+g,f'translate({x} {y}) rotate({r}) scale({s})')
_a='#2F211A'
GT=P('M-52 0 Q0 26 52 0 Q30 -12 28 -44 Q0 -62 -28 -44 Q-30 -12 -52 0Z',w=10,st=_a)                 # topi, ibu
GC=P('M-10 50 L12 -56 M12 -56 L-38 -66 L-44 -34 L6 -26',w=11,st=_a)                                  # cangkul, bapak
GK=P('M-34 6 q4 -50 44 -44 q40 10 26 50 q-24 34 -58 10 q-20 -34 16 -46 q44 -4 36 36 q-30 26 -50 -2',w=9,st=_a)   # coretan, adik
def _tanah(d,c='#7A5236'): return P(d,c)
@pr('Tiga nisan kayu','12, 13, 20A',(0,0,980,640))
def nisan(): return nisan_(190,300,0,1.,GT)+nisan_(440,290,2,1.06,GC)+nisan_(730,330,15,.74,GK)+_tanah('M30 500 Q240 440 470 470 Q640 450 800 480 L770 540 L830 570 L780 610 H60 Q24 560 30 500Z')+P('M120 540 h60 M320 520 h80 M560 540 h70',w=9,st='#5B3A24')+P('M800 480 l60 40 -30 20 M850 590 l24 10',w=11,st='#5B3A24')+''.join(P(f'M{x} {y} q-6 -34 -24 -44 M{x} {y} q4 -40 16 -52',w=11,st='#5E9B47') for x,y in((300,476),(580,466)))
def linggis_(x,y,r,s=1.): return G(limb('M0 -560 V600',34,'#8C959B')+P('M-34 -560 L-16 -690 H16 L34 -560Z','#B8C0C4')+P('M-34 590 L-54 700 L-10 676 L-10 700 L10 700 L10 676 L54 700 L34 590Z','#B8C0C4')+P('M-7 -500 V540',w=7,st='#DDE2E5'),f'translate({x} {y}) rotate({r}) scale({s})')
@pr('Linggis raksasa','13–18',(0,0,1080,300))
def linggis(): return linggis_(540,150,84,.72)
@pr('Linggis patah','19',(-60,0,1180,440))
def linggis_patah():
    a=G(limb('M0 -560 V-10',34,'#8C959B')+P('M-26 -20 L-10 26 L4 -4 L16 30 L26 -20Z','#B8C0C4',w=12)+P('M-34 -560 L-16 -690 H16 L34 -560Z','#B8C0C4')+P('M-7 -500 V-60',w=7,st='#DDE2E5'),'translate(500 210) rotate(-104) scale(.72)')
    b=G(limb('M0 20 V600',34,'#8C959B')+P('M-26 26 L-12 -18 L2 10 L14 -24 L26 26Z','#B8C0C4',w=12)+P('M-34 590 L-54 700 L-10 676 L-10 700 L10 700 L10 676 L54 700 L34 590Z','#B8C0C4')+P('M-7 60 V540',w=7,st='#DDE2E5'),'translate(560 170) rotate(-68) scale(.72)'); return a+b+P('M530 110 l-16 -56 M566 96 l14 -60 M600 120 l44 -40',w=13,st='#F2B632')
@pr('Batu runtuh','14–16',(0,0,760,420))
def batu(): return P('M50 330 L90 170 L200 90 L330 130 L380 260 L330 360 L130 380Z','#6E6258')+P('M200 90 L230 200 L330 230 M230 200 L150 290',w=10,st='#4A4038')+P('M430 300 L460 200 L560 170 L640 230 L650 330 L560 380 L460 370Z','#7D7064')+P('M560 170 L550 260 L640 290',w=9,st='#4A4038')+P('M600 120 L640 70 L700 90 L696 140 L640 156Z','#6E6258')+P('M420 110 l24 -30 34 14 -6 36 -36 6Z','#7D7064',w=13)
@pr('Akar jati','17, 18',(-20,-20,960,640))
def akar():
    o=''
    for d,w in(('M40 40 C160 120 220 220 380 250 C520 280 600 380 860 400',46),('M300 235 C340 330 300 420 360 530',30),('M520 300 C600 250 700 240 800 170',28),('M170 150 C140 260 90 320 70 440',26),('M640 370 C680 440 760 470 780 540',22)): o+=P(d,w=w+30)
    for d,w in(('M40 40 C160 120 220 220 380 250 C520 280 600 380 860 400',46),('M300 235 C340 330 300 420 360 530',30),('M520 300 C600 250 700 240 800 170',28),('M170 150 C140 260 90 320 70 440',26),('M640 370 C680 440 760 470 780 540',22)): o+=P(d,w=w,st=KY)
    return o+serat('M120 100 q60 60 120 90','M420 270 q80 20 140 60','M640 370 q80 20 160 26','M330 320 q0 60 6 100')
# ---------- penutup
def gosok(x,y): return E(x,y,58,20,'#D9C08E',0)+P(f'M{x-46} {y} q14 -18 28 0 t28 0 t28 0',w=8,st='#B99A62')
def surat_(terbaca=1):
    tp='M70 60 L150 74 L230 50 L330 70 L440 48 L560 72 L660 56 L700 120 L684 220 L704 330 L690 470 L708 600 L686 740 L700 860 L620 884 L540 862 L430 890 L300 866 L200 892 L110 868 L60 800 L78 680 L56 540 L76 400 L58 250Z'
    o=P(tp,'#E9CF97')+P('M70 60 L150 74 L230 50 L250 90 L160 130 L110 220 L76 260 L58 250Z M708 600 L686 740 L700 860 L620 884 L590 840 L650 780 L660 660Z M60 800 L110 868 L200 892 L190 850 L120 800 L78 680Z','#4A3426',w=9)+TX('SURAT IZIN TAMBANG',392,188,66)+P('M170 226 H600',w=9)+''.join(P(f'M160 {y} H{x}',w=8,st='#8A6A3E') for y,x in((280,610),(320,580),(360,600),(400,470)))
    for i,(x,y) in enumerate(((200,500),(420,500),(600,500) ,(300,640),(510,640))):
        o+=P(f'M{x-66} {y+34} H{x+66}',w=7)+('' if (i==0 and terbaca) else gosok(x,y))
    if terbaca: o+=P('M140 510 C150 450 170 450 176 506 C184 460 200 460 204 506 q16 -30 30 0 q12 -34 26 -4 q10 -20 20 -2',w=13,st='#D8281F')
    return o+E(400,770,54,54,'none',11,'#6F757B')+P('M368 786 L362 748 L384 766 L400 738 L416 766 L438 748 L432 786Z',w=9,st='#6F757B')
@pr('Surat Izin hangus','20A',(20,20,730,900))
def surat(): return surat_(1)
def coret_kecil(x,y,s): 
    from coretbaru import A; return G(A('biasa','senyum','turun',3),f'translate({x} {y}) scale({s})')
@pr('Buku Nama, Mbah Karso dan coretan lama','20B',(0,0,1180,760))
def buku_nama():
    o=P('M60 640 L110 120 Q340 60 590 130 Q840 60 1070 120 L1120 640 Q860 580 590 660 Q320 580 60 640Z','#8A5A34')+P('M96 604 L140 128 Q350 80 590 146 V640 Q340 560 96 604Z','#FFF4DA',w=13)+P('M1084 604 L1040 128 Q830 80 590 146 V640 Q840 560 1084 604Z','#FFF4DA',w=13)+P('M560 160 V620 M620 160 V620',w=7,st='#D9C7A0')
    return o+G(kr_kepala('senang','lembut'),'translate(150 70) scale(.34)')+TX('MBAH KARSO',352,500,84)+P('M226 526 q60 14 130 2 t124 0',w=9,st=ARANG)+coret_kecil(590,42,.40)
