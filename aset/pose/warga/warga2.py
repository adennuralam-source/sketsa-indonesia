"""Tokoh Episode 2 per potongan: kaki kiri, kaki kanan, badan, kepala (beberapa raut). Lengan digambar mesin 2D."""
from orang import *
W={}
KT=(-150,-10,1500,1500)
def daftar(n,f): W[n]=dict(kotak=KT,fn=f)
def kaki1(g,k,s='#7A4A2A',w=1.,y=1330,cel=None):
    x=600+g*88*w; o=P(f'M{x-28} {y-90} V{y+44} H{x+28} V{y-90}',k)+P(f'M{x-66} {y+74} Q{x-60} {y+34} {x} {y+32} Q{x+60} {y+34} {x+66} {y+74} Z',k)+P(f'M{x-72} {y+74} H{x+72} V{y+96} H{x-72}Z',s)
    if s!=k: o+=P(f'M{x-46} {y+66} Q{x} {y+18} {x+46} {y+66}',w=22)+P(f'M{x-44} {y+66} Q{x} {y+20} {x+44} {y+66}',w=9,st=s)
    if cel: c,y1,wc=cel; o+=P(f'M{x-72*wc} 1020 L{x-84*wc} {y1} Q{x} {y1+22} {x+84*wc} {y1} L{x+72*wc} 1020Z',c)
    return o
def pasang(nama,kaki_,badan_,kepala_,raut):
    daftar(f'{nama}_kk',lambda:kaki_(-1)); daftar(f'{nama}_kn',lambda:kaki_(1)); daftar(f'{nama}_bd',badan_)
    for r,(m,a,ml) in raut.items(): daftar(f'{nama}_k_{r}',(lambda m=m,a=a,ml=ml:kepala_(m,a,ml)))
# ---------------------------------------------------------------- Pak Mitro: caping tua bertambal, kumis putih, kemeja biru pudar, sarung di pundak
def mt_kepala(m,a,ml):
    k=TUA; o=E(600,540,212,176,UBAN)+wajah(k,m,a,ml,al='#D8D2C8')+P('M520 634 Q560 604 600 628 Q640 604 680 634 Q640 660 600 644 Q560 660 520 634Z','#E9E4DC',w=11)
    o+=P('M430 606 l-22 12 M434 628 l-22 16 M770 606 l22 12 M766 628 l22 16',w=7)+P('M560 470 H640',w=7)
    return o+P('M286 462 Q600 140 914 462 Q600 536 286 462Z','#D9A94E')+P('M600 230 V486 M600 230 L436 466 M600 230 L764 466 M600 230 L356 454 M600 230 L844 454',w=7,st='#9A6B2C')+P('M640 330 L742 372 L722 442 L628 414Z','#7F9FB8',w=10)+P('M650 346 l-6 50 M722 380 l-10 44',w=5,st='#F1E6CF')
def mt_badan():
    d,p=pola('kotak','#7A3B2E','#A8573F'); c='#7FA3BC'
    return d+baju(c,.9,1080)+P('M600 760 V1080',w=9)+''.join(E(622,y,8,8,'#F1E6CF',6) for y in(850,930,1010))+lipat('M520 900 V1040','M690 900 V1040')+P('M650 960 h70 v64 h-70Z','#A9C3D4',w=9)+P('M470 742 Q520 800 516 900 L512 1120 L440 1130 L438 900 Q430 800 470 742Z',p,w=14)+P('M452 1130 v30 M476 1128 v30 M500 1124 v30',w=7)
RM={'biasa':('biasa','lembut','senyum'),'kedip':('tutup','lembut','senyum'),'sedih':('biasa','sedih','cemberut'),'sedihkedip':('tutup','sedih','cemberut'),'takut':('lebar','sedih','takut'),'nangis':('tutup','sedih','takut'),'yakin':('biasa','galak','datar'),'senang':('senang','lembut','tawa'),'datar':('biasa','sedih','datar')}
pasang('mt',lambda g:kaki1(g,TUA,'#6B4A2E',.82,1318,('#5E5340',1230,.92)),mt_badan,mt_kepala,RM)
# ---------------------------------------------------------------- Juragan Timbang: abu-abu Kekaisaran, besar, kalung batu timbangan
def batu(x,y,s=1.,t='',c='#5F666D'): return G(P('M-26 -46 Q-26 -74 0 -74 Q26 -74 26 -46',w=26)+P('M-26 -46 Q-26 -74 0 -74 Q26 -74 26 -46',w=9,st='#C9A227')+P('M-46 -46 H46 L60 50 Q0 66 -60 50Z',c,w=14)+P('M-34 -30 L-42 34',w=8,st='#8D959C')+(f'<text x="4" y="28" font-family="Londrina" font-size="52" text-anchor="middle" fill="#F3E7C4">{t}</text>' if t else ''),f'translate({x} {y}) scale({s})')
def jr_badan():
    w=1.62; o=badan('#7C848C',w,1270,.98)+P('M600 752 V1300',w=10)
    o+=P('M600 744 L470 742 Q430 900 452 1280 M600 744 L730 742 Q770 900 748 1280',w=12)+P('M480 744 L600 900 L720 744Z','#E8E2D2')+P('M590 790 L610 790 L628 880 L600 910 L572 880Z','#3C4248',w=11)
    o+=lipat('M360 940 Q340 1080 344 1220','M840 940 Q860 1080 856 1220')
    o+=P('M300 1130 Q600 1190 900 1130 L906 1204 Q600 1266 294 1204Z','#3C4248')+P('M528 1140 H672 V1240 H528Z','#C9A227')+P('M600 1160 V1218 M556 1178 H644 M556 1178 l-14 30 h28Z M644 1178 l-14 30 h28Z M578 1220 H622',w=8)
    o+=P('M392 776 Q420 1010 600 1030 Q780 1010 808 776',w=26)+P('M392 776 Q420 1010 600 1030 Q780 1010 808 776',w=11,st='#C9A227')
    return o
def jr_kepala(m,a,ml):
    k=MUDA; o=E(600,520,232,180,HIT)+wajah(k,m,a,ml,rx=238,ry=196,al=HIT)
    o+=P('M600 636 Q540 606 478 640 Q520 650 600 648 Q680 650 722 640 Q660 606 600 636Z',HIT,w=8)+P('M478 640 q-22 0 -26 -20 M722 640 q22 0 26 -20',w=9)
    o+=P('M372 560 C346 380 470 310 600 310 C740 310 854 380 828 560 C812 490 780 446 742 424 Q600 380 470 416 C420 440 390 490 372 560Z',HIT)+P('M430 420 Q520 350 640 352 M470 400 Q560 348 700 376',w=8,st='#6A6F75')
    return o+P('M760 700 q14 10 26 4',w=7)
RJ={'biasa':('dingin','galak','miring'),'kedip':('tutup','galak','miring'),'tawa':('senang','galak','tawa'),'gigi':('dingin','galak','gigi'),'kaget':('lebar','naik','takut'),'telan':('tutup','naik','tawa')}
pasang('jr',lambda g:kaki1(g,'#3C4248','#2A2D31',1.25,1318,('#565D64',1330,1.25)),jr_badan,jr_kepala,RJ)
for t in('1','5','10','20'): W[f'batu_{t}']=dict(kotak=(-90,-110,180,190),fn=(lambda t=t:batu(0,0,1.,t)))
# ---------------------------------------------------------------- Bu Tum, desain tetap
def bt_badan():
    d,p=pola('bunga','#6B3FA0','#E7A6D8','#FFD45E'); return d+badan(p,1.28,1300,.95)+P('M476 900 Q600 930 724 900 L752 1210 Q600 1256 448 1210Z','#FFF3DA')+P('M520 1050 H680 V1130 Q600 1160 520 1130Z','#FFE3A6',w=11)+P('M476 900 L520 748 M724 900 L680 748',w=20)+P('M476 900 L520 748 M724 900 L680 748',w=8,st='#FFF3DA')
def bt_kepala(m,a,ml): return E(600,350,112,92,UBAN)+wajah(SAWO,m,a,ml,rx=222,ry=198,al='#8F8A85')+rambut_depan(UBAN,'belahtengah')+E(382,640,12,18,'#FFD45E',9)+E(818,640,12,18,'#FFD45E',9)+P('M700 640 q18 8 30 -2',w=7)
RB={'biasa':('biasa','galak','miring'),'kedip':('tutup','galak','miring'),'senyum':('biasa','lembut','senyum'),'kaget':('lebar','naik','takut'),'teriak':('biasa','galak','tawa'),'datar':('biasa','sedih','datar'),'datarkedip':('tutup','sedih','datar'),'lirik':('sipit','naik','datar')}
pasang('bt',lambda g:kaki1(g,SAWO,'#D0567E',1.15),bt_badan,bt_kepala,RB)
def centong(): return limb('M0 80 V-150',20,'#C98E4E')+E(0,-190,52,62,'#C98E4E')+E(0,-190,28,36,'#A66F36',0)
W['centong']=dict(kotak=(-80,-280,160,390),fn=centong)
def ubin(n,k,a,b,c,s): W[n]=dict(kotak=(0,0,s,s),fn=lambda:(lambda d,p:d+f'<rect width="{s}" height="{s}" fill="{p}"/>')(*pola(k,a,b,c)))
ubin('ubin_bunga','bunga','#6B3FA0','#E7A6D8','#FFD45E',420)
# ---------------------------------------------------------------- tetangga: tiga petani lain
def tg_(nama,kulit,baju_,tutup,cel,wn=.95):
    def bd(): return baju(baju_,wn,1080)+P('M600 760 V1080',w=9)+lipat('M520 900 V1040','M690 900 V1040')
    def kp(m,a,ml):
        o=E(600,520,214,180,HIT)+wajah(kulit,m,a,ml,al=HIT)
        if tutup=='caping': return o+rambut_depan(HIT,'pendek')+P('M300 456 Q600 170 900 456 Q600 524 300 456Z','#E8C878')+P('M600 254 V474 M600 254 L440 456 M600 254 L760 456',w=7,st='#A87B35')
        if tutup=='kerudung': d,p=pola('manik','#2E8B78','#FFD45E','#F1E6CF'); return d+P('M366 560 C340 380 470 300 600 300 C730 300 860 380 834 560 C840 700 800 790 720 830 L600 860 L480 830 C400 790 360 700 366 560Z',p)+E(600,572,186,166,kulit)+wajah(kulit,m,a,ml,rx=180,ry=160,telinga=0,al=HIT)
        return o+rambut_depan(HIT,'pendek')+P('M392 486 Q600 380 808 486 L812 432 Q600 330 388 432Z','#B5452F')+P('M800 460 l60 -30 l-10 60 l40 30 l-80 -10Z','#B5452F',w=12)
    pasang(nama,lambda g:kaki1(g,kulit,'#6B4A2E',.86,1318,(cel,1240,.95)),bd,kp,{r:RM[r] for r in('biasa','kedip','sedih','sedihkedip','takut','yakin','senang')})
tg_('t1',SAWO,'#C96F4A','caping','#4E5A3E'); tg_('t2',MUDA,'#F0C04A','kerudung','#7A3B2E'); tg_('t3',TUA,'#5E8C61','ikat','#4A4F63',1.02)
# ---------------------------------------------------------------- pancingan Episode 3: anak berjaket dan penunggang
def an_kepala(m,a,ml):
    k=MUDA; return E(600,540,206,170,HIT)+wajah(k,m,a,ml,rx=206,ry=184,al=HIT)+P('M392 520 C372 340 480 262 600 262 C720 262 828 340 808 520 Q600 440 392 520Z','#D9532F')+P('M386 530 Q600 446 814 530 L806 462 Q600 384 394 462Z','#F2C860')+E(600,250,44,40,'#F2C860')
pasang('an',lambda g:kaki1(g,'#3C4A66','#4A3524',.72,1318,('#3C4A66',1330,.8)),lambda:baju('#2F7F8C',.86,1110)+P('M600 780 V1110',w=9)+P('M470 742 Q600 830 730 742 L742 800 Q600 890 458 800Z','#D9532F')+P('M690 820 L760 1010 L716 1024 L660 846Z','#D9532F',w=13),an_kepala,{r:RM[r] for r in('biasa','kedip','takut','senang')})
def pg_kepala(m,a,ml):
    return E(600,560,206,182,'#1B1A22')+P('M388 530 C368 330 480 262 600 262 C720 262 832 330 812 530 Q600 450 388 530Z','#4A4636')+P('M384 540 Q600 452 816 540 L808 474 Q600 392 392 474Z','#6B6550')+E(518,590,10,10,'#8FB6D9',0)+E(682,590,10,10,'#8FB6D9',0)
pasang('pg',lambda g:kaki1(g,'#1B1A22','#1B1A22',.9),lambda:badan('#5A5142',1.15,1230,.98)+P('M430 760 Q600 900 770 760 L820 900 Q600 1050 380 900Z','#7A6A4A')+lipat('M470 940 Q460 1080 470 1200','M730 940 Q740 1080 730 1200','M600 980 V1210'),pg_kepala,{'biasa':('biasa','datar','datar')})
