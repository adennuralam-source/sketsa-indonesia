"""Pose tokoh lain untuk adegan 6 sampai 20. Desain tokohnya tetap dari orang.py, di sini cuma posisi badan dan raut wajah yang diubah.
Cetak: python3 cetakpose.py pose6 P6 [nama ...]"""
from pose import *; import properti as pp
from semeru19 import percik,cepat,tapakm
P6={}
def p6(tokoh,judul,adegan,skala,kotak=(-150,40,1500,1500),**k):
    def d(f): P6[f.__name__]=dict(tokoh=tokoh,judul=judul,adegan=adegan,skala=skala,kotak=kotak,fn=f,**k); return f
    return d
def putar(s,r,x=600,y=760): return G(s,f'rotate({r} {x} {y})')
def teriak(g=0,t=0,s=1.): mx,my=600+g,664+t; return G(P('M-56 -26 Q0 -40 56 -26 Q54 44 0 44 Q-54 44 -56 -26Z','#7B2430',w=14)+P('M-46 -24 Q0 -34 46 -24 L42 -8 Q0 -16 -42 -8Z','#fff',w=6)+P('M-26 36 Q0 12 26 36','#F28A90',w=0),f'translate({mx} {my}) scale({s})')
def diam(w=1): return ''
# ================================================================ SEMERU KECIL, adegan 6
KB='#9A6238'
@p6('Semeru Kecil','Meraut batang pensil',6,.74,(-400,40,1950,1500))
def sk_raut():
    k=LANGSAT; D=lambda s:G(s,'translate(0 175)'); kn=lambda g:tungkai([(600+g*50,1238),(600+g*190,1190),(600+g*150,1300)],CL,k,SD,0,124)
    l,h=tg([(480,995),(330,1070),(330,1150)],BJ,k,74,1); r,h2=tg([(720,995),(890,1050),(800,1130)],BJ,k,74,1)
    bt=G(limb('M-640 0 Q-200 16 520 0',84,KB)+P('M-560 -14 H-300 M-220 14 H60 M140 -16 H420 M-420 20 H-330',w=9,st='#6B4425')+P('M516 -52 L700 -4 L516 48Z','#F0C791')+P('M516 -52 q-26 26 0 50 q-24 22 0 50',w=12)+P('M-250 -44 q-10 -50 30 -70 q20 40 -6 72Z',KB,w=14),'translate(520 1190) rotate(-7) scale(1.12)')
    ps=G(P('M0 0 L108 -26 Q124 -6 104 14 L0 26Z','#C9CDD0',w=14)+limb('M-70 14 L0 13',28,'#8A5A34'),f'translate({h2[0]+38} {h2[1]-8}) rotate(12)')
    sr=''.join(P(f'M{x} {y} q{a} -34 {2*a} 0 q{-a*.4} 22 {-a} 8',w=13,st='#D9A05F') for x,y,a in((930,1392,30),(1030,1420,24),(1120,1384,28),(860,1436,22),(1010,1346,18),(1190,1428,20)))
    return D(baju(BJ,.86,1045)+silat()+E(690,960,11,9,ARANG,0)+E(500,985,13,10,ARANG,0))+kn(-1)+kn(1)+bt+l+ps+r+sr+D(sk_kepala('biasa','galak','datar',34,16,ORG,(600,500,.68,3)))
@p6('Semeru Kecil','Memasang ujung arang',6,.74,(-480,0,1750,1500))
def sk_ujung():   # pensilnya seukuran pensil Semeru 19 tahun
    k=LANGSAT; c=math.cos(math.radians(28)); d=math.sin(math.radians(28)); T=(1110,500); q=lambda u:(T[0]-u*c,T[1]+u*d); a,b,j=q(216+715),q(108),q(205)
    bt=G(pp.img('pensil_batang',-715,-71,1430,142),f'translate({a[0]} {a[1]}) rotate(152)')+G(pp.img('pensil_ujung',-108,-68,216,136),f'translate({b[0]} {b[1]}) rotate(152)')
    l,h=tg([(480,820),(330,1010),(300,930)],BJ,k,74,1); r,h2=tg([(720,820),(900,860),(j[0]-6,j[1]+92)],BJ,k,74,1); bk=P('M1140 440 l40 -56 M1080 400 l6 -70 M1180 500 l66 -20',w=15,st='#F2B632')
    return kaki(k,SD,.85,1230)+bt+bk+sk_badan()+l+r+sk_kepala('biasa','galak','senyum',36,-4,ORG,(600,494,.68,3))
# ================================================================ BU TUM
_bd,_bp=pola('bunga','#6B3FA0','#E7A6D8','#FFD45E')
def bt_kep(mata='biasa',alis='galak',ml='miring',g=0,t=0,x2=''): return muka(SAWO,mata,alis,ml if ml!='teriak' else 'datar',g,t,222,198,1,'#8F8A85')+(E(600+g,664+t,60,20,SAWO,0)+teriak(g,t) if ml=='teriak' else '')+rambut_depan(UBAN,'belahtengah')+E(382,640,12,18,'#FFD45E',9)+E(818,640,12,18,'#FFD45E',9)+P(f'M{700+g} {640+t} q18 8 30 -2',w=7)+x2
def bt_bad(): return _bd+kaki(SAWO,'#D0567E',1.15)+badan(_bp,1.28,1300,.95)+P('M476 900 Q600 930 724 900 L752 1210 Q600 1256 448 1210Z','#FFF3DA')+P('M520 1050 H680 V1130 Q600 1160 520 1130Z','#FFE3A6',w=11)+P('M476 900 L520 748 M724 900 L680 748',w=20)+P('M476 900 L520 748 M724 900 L680 748',w=8,st='#FFF3DA')
SGL=E(600,350,112,92,UBAN)
def bt(q1,q2,kep,blk='',r=0,**a): l,h=tg(q1,_bp,SAWO,92,1); s,h2=tg(q2,_bp,SAWO,92,1); return l,h,s,h2
BTK=[(421,820),(262,905),(388,1000)]   # tangan di pinggang
def ctg(h,r): return pp.centong_(h[0],h[1],r)
@p6('Bu Tum','Memukul pakai centong',10,1.02,(-250,40,1800,1500))
def bt_ketok():
    l,_=tg(BTK,_bp,SAWO,92,1); r,h=tg([(779,820),(960,800),(1080,700)],_bp,SAWO,92,1); gr=P('M1010 330 Q1230 380 1320 590 M1080 270 Q1320 330 1420 560',w=13,st='#8F8A85')
    return gr+bt_bad()+l+ctg(h,78)+r+putar(SGL+bt_kep('biasa','galak','cemberut',34,4),4)
@p6('Bu Tum','Menagih harga pintu',10,1.02,(-250,40,1500,1500))
def bt_tagih():
    r,_=tg([(779,820),(938,905),(812,1000)],_bp,SAWO,92,1); l,h=tg([(421,820),(280,930),(150,880)],_bp,SAWO,92,1); b=G(pp.bon(),f'translate({h[0]-158} {h[1]-250}) scale(.60)')
    return bt_bad()+b+l+r+putar(SGL+bt_kep('biasa','galak','miring',-30,4),-3)
@p6('Bu Tum','Melempar sandal pink',11,1.02,(-550,40,1900,1500))
def bt_lempar():
    l,h=tg([(421,820),(270,830),(130,760)],_bp,SAWO,92,1); r,_=tg([(779,820),(938,905),(812,1000)],_bp,SAWO,92,1)
    sd=G(pp.sandal_(0,0,-64,.46),'translate(-190 560)')+G(pp.sandal_(0,0,-24,.46),'translate(-360 760)')+cepat([(-60,640,70,20),(-210,830,90,16),(-40,560,60,10)])
    return sd+bt_bad()+l+r+putar(SGL+bt_kep('biasa','galak','datar',-36,2),-5)
@p6('Bu Tum','Centong berhenti di udara',11,1.02)
def bt_diam():
    l,_=tg([(421,820),(330,915),(320,1020)],_bp,SAWO,92,1); r,h=tg([(779,825),(890,900),(925,760)],_bp,SAWO,92,1); return bt_bad()+ctg(h,14)+l+r+SGL+bt_kep('biasa','datar','datar',-20,10)
@p6('Bu Tum','Tangan yang gemetar, dari dekat',11,1.0,(0,-220,1500,1500),dekat=1)
def bt_gemetar():
    b=G(P('M-560 -210 Q-300 -250 -40 -190 L-20 190 Q-300 270 -560 230Z',_bp,w=26)+P('M-60 -196 Q-20 0 -34 196',w=20)+P('M-30 -128 H150 V128 H-30Z',SAWO,w=26)+P('M-24 -112 H150 V112 H-24Z',SAWO,w=0),'translate(560 660) rotate(-9)')
    c=G(P('M-34 -420 V470 Q0 520 34 470 V-420Z','#C98E4E',w=26)+E(0,-560,150,176,'#C98E4E',26)+E(0,-560,84,106,'#A66F36',0)+P('M-10 -380 V380',w=10,st='#8A5A34'),'translate(905 640) rotate(12)')
    j=E(790,640,170,158,SAWO,26)+''.join(G(P('M-120 -40 H86 Q124 -38 124 0 Q124 38 86 40 H-120',SAWO,w=24),f'translate({878+i*4} {534+i*76}) rotate({-6+i*3})') for i in range(4))+P('M720 520 Q790 470 868 498',w=22)+P('M700 560 Q710 640 700 740',w=0)+E(742,640,64,120,SAWO,0)
    gt=P('M1130 440 q34 24 4 52 t4 52 M1190 480 q30 22 4 46 t4 46 M560 330 q-34 24 -4 52 M1120 760 q34 24 4 52 t4 52 M640 900 q30 20 60 0 t60 0 M650 380 q28 -22 56 0 t56 0',w=17,st='#8F8A85')
    return _bd+b+c+j+gt
@p6('Bu Tum','Berteriak, menunjuk sandalnya','20B',1.02,(-250,40,1500,1500))
def bt_teriak():
    l,h=tg([(421,820),(280,900),(120,960)],_bp,SAWO,92,1); t=P(f'M{h[0]} {h[1]} L{h[0]-84} {h[1]+30}',w=54)+P(f'M{h[0]} {h[1]} L{h[0]-84} {h[1]+30}',w=24,st=SAWO); r,h2=tg([(779,825),(890,900),(925,760)],_bp,SAWO,92,1)
    return bt_bad()+t+l+ctg(h2,14)+r+putar(SGL+bt_kep('biasa','galak','teriak',-36,2),-6)+cepat([(300,560,-90,-30),(290,650,-100,4),(312,740,-84,36)],w=16)
# ================================================================ TIGA PELANGGAN, adegan 10
@p6('Pak Sopir','Menyerahkan dompet',10,1.,(-250,40,1500,1500))
def sp_dompet():
    k=SAWO; d,p=pola('garis','#D9E6EC','#5C86B8','#D9E6EC'); l,h=tg([(429,820),(290,870),(150,800)],p,k,90,1); r,_=tg([(771,825),(876,900),(911,770)],p,k,90,1)
    kp_=muka(k,'lebar','sedih','takut',-34,2,222)+P('M388 480 C384 360 490 320 600 320 C710 320 816 360 812 480 Q600 400 388 480Z','#2F6FA8')+P('M560 420 Q760 400 880 470 Q760 470 640 452Z','#234F7C')+P('M836 560 q26 40 0 56 q-26 -16 0 -56Z','#8FD8E6',w=9)+P('M800 700 q22 34 0 48 q-22 -14 0 -48Z','#8FD8E6',w=9)
    dp=G(P('M-60 -40 H60 V44 H-60Z','#8A5A34')+P('M-60 0 H60',w=8)+E(38,16,8,8,'#F2B632',5)+P('M-44 -40 v-24 h84 v24','#7FBF7A',w=9),f'translate({h[0]-20} {h[1]-50}) rotate(-8) scale(1.15)')
    return d+kaki(k,'#33373C',1.15)+celana('#6B5A48',1.2)+putar(baju(p,1.22,1065)+P('M560 744 L600 800 L640 744',w=11)+dp+l+r+kp_,-5,600,1060)
@p6('Bu Sayur','Menyerahkan jam',10,.95,(-250,40,1500,1500))
def sy_jam():
    k=MUDA; d,p=pola('bunga','#D96F3E','#FFD9A8','#FFF1D0'); l,h=tg([(443,820),(300,900),(150,850)],p,k,88,1); r,_=tg([(757,820),(850,930),(720,985)],p,k,88,1); q=(h[0]-6,h[1]-70)
    jm=P(f'M{q[0]-46} {q[1]+6} Q{q[0]-70} {q[1]+70} {q[0]-20} {q[1]+96} M{q[0]+46} {q[1]+6} Q{q[0]+70} {q[1]+60} {q[0]+24} {q[1]+96}',w=34)+P(f'M{q[0]-46} {q[1]+6} Q{q[0]-70} {q[1]+70} {q[0]-20} {q[1]+96} M{q[0]+46} {q[1]+6} Q{q[0]+70} {q[1]+60} {q[0]+24} {q[1]+96}',w=14,st='#8A5A34')+E(q[0],q[1],42,42,'#FFF8E6',12)+P(f'M{q[0]} {q[1]} v-22 M{q[0]} {q[1]} h16',w=8)
    kp_=muka(k,'lebar','naik','takut',-30,2)+P('M374 640 C340 380 470 318 600 318 C730 318 860 380 826 640 C840 740 740 800 600 806 C460 800 360 740 374 640Z M414 580 C414 690 500 748 600 748 C700 748 786 690 786 580 C786 470 716 424 600 424 C484 424 414 470 414 580Z','#3E8E7E',x='fill-rule="evenodd"')
    return d+kaki(k,'#8A5A34')+badan(p,1.12,1290,.98)+jm+l+r+putar(kp_,-4)
@p6('Mas Motor','Menyerahkan gorengan',10,.98,(-250,40,1500,1500))
def mm_gorengan():
    k=LANGSAT; c='#6BB04A'; l,h=tg([(460,820),(320,880),(180,830)],c,k,84,1); r,_=tg([(740,820),(880,760),(800,660)],c,k,84,1)
    gr=G(P('M-56 10 C-60 -50 -10 -64 24 -50 C30 -28 52 -26 60 -10 C62 40 20 56 -10 50 C-44 50 -56 30 -56 10Z','#D9982A')+P('M-26 -10 l14 10 M0 14 l16 6 M-30 24 l10 6',w=7,st='#8A5A20'),f'translate({h[0]-10} {h[1]-56}) rotate(-8) scale(1.12)')
    kp_=muka(k,'lebar','sedih','gigi',-32,2)+P('M372 560 C360 380 470 300 600 300 C730 300 840 380 828 560 L790 560 C780 480 720 440 600 440 C480 440 420 480 410 560Z','#F2B632')+P('M412 470 Q600 400 788 470',w=8)+P('M560 304 V410 M640 304 V410',w=9)
    return kaki(k,'#33373C')+celana('#3D5A80')+putar(baju(c,1.,1066)+P('M600 760 V1062',w=9)+P('M470 1000 h70 M660 1000 h70',w=9)+r+gr+l+kp_,-4,600,1060)
# ================================================================ PEKERJA TAMBANG
PB='#8FA3AE'
def pk_bad(): return kaki('#4A3A2C','#3A2C20')+celana('#5B6470')
def pk_baju(): return baju(PB,1.,1066)+P('M470 960 q30 18 60 0 M680 900 q24 14 44 0',w=9,st='#5B6470')+P('M470 746 L452 1060 M730 746 L748 1060',w=30)+P('M470 746 L452 1060 M730 746 L748 1060',w=12,st='#F08A24')
def helm(x=0,y=0,r=0,s=1.): return G(P('M390 470 C382 310 500 276 600 276 C700 276 818 310 810 470Z','#D9DCDE')+P('M354 478 Q600 410 846 478 L830 508 Q600 450 370 508Z','#B8BDC1'),f'translate({x} {y}) rotate({r} 600 420) translate({600*(1-s)} {420*(1-s)}) scale({s})')
def pk_kep(mata='biasa',alis='sedih',ml='datar',g=0,t=0,hl=1): return muka(SAWO,mata,alis,ml,g,t)+P(f'M{452+g} {640+t} l40 14 M{720+g*.6} {620+t} l30 20',w=12,st='#7A5236')+(helm() if hl else rambut_depan(HIT,'pendek'))
@p6('Pekerja Tambang','Menyekop',12,.98,(-350,40,1700,1500))
def pk_sekop():
    l,h=tg([(460,820),(330,930),(250,1040)],PB,SAWO,84,1); r,h2=tg([(740,825),(770,985),(540,925)],PB,SAWO,84,1); sk=G(limb('M0 -330 V240',26,'#9A6238')+P('M-60 -330 H60',w=36)+P('M-60 -330 H60',w=14,st='#9A6238')+P('M-66 236 H66 V350 Q0 410 -66 350Z','#8C959B'),'translate(275 1010) rotate(52)')
    tn=P('M-340 1424 Q-290 1310 -190 1290 Q-100 1240 -20 1300 Q90 1330 130 1424Z','#5C5856')+P('M-240 1360 q30 -20 60 0 M-100 1330 q30 -20 60 0 M0 1390 q24 -16 50 0',w=10,st='#3B3634')
    return pk_bad()+tn+putar(pk_baju()+r+sk+l+pk_kep('bawah' if 0 else 'biasa','sedih','datar',-34,18),-10,600,1060)
@p6('Pekerja Tambang','Melepas helm, menatap hutan',19,.98)
def pk_tatap():
    l,h=tg([(460,820),(360,930),(370,1040)],PB,SAWO,84,1); r,h2=tg([(740,820),(880,930),(690,960)],PB,SAWO,84,1)
    return pk_bad()+pk_baju()+helm(-250,740,-20,.74)+l+r+putar(pk_kep('lebar','naik','datar',22,-22,0),3)+P('M690 600 q10 22 0 32 q-12 -10 0 -32Z','#8FD8E6',w=8)
@p6('Pekerja Tambang','Mematikan mesin',19,.98,(-150,40,1700,1500))
def pk_mesin():
    l,h=tg([(460,820),(360,930),(370,1040)],PB,SAWO,84,1); r,h2=tg([(740,820),(880,900),(1040,1010)],PB,SAWO,84,1)
    pn=P('M960 1110 H1400 V1420 H960Z','#7C8288')+P('M960 1110 H1400 V1160 H960Z','#A9ADB1',w=13)+E(1060,1260,38,38,'#5F656B')+E(1190,1260,38,38,'#5F656B')+P('M1290 1220 H1360 M1290 1262 H1360 M1290 1304 H1360',w=12)+P(f'M1080 1130 L{h2[0]+6} {h2[1]-10}',w=46)+P(f'M1080 1130 L{h2[0]+6} {h2[1]-10}',w=22,st='#C9CDD0')+E(h2[0]+4,h2[1]-24,34,34,'#3B3F44',14)
    return pk_bad()+pk_baju()+helm(-250,740,-20,.74)+l+pn+r+pk_kep('biasa','sedih','datar',34,10,0)
# ================================================================ MANDOR LINGGIS
_md,_mp=pola('garis','#7C8288','#5F656B','#7C8288'); MK,MC,MS,ML_='#4A3A2C','#5B5348','#3A2C20',108
def md_kep(mata='dingin',alis='galak',ml='gigi',g=0,t=0,sl=0):
    m=muka(SAWO,mata,alis,ml if ml not in('teriak','ngakak') else 'datar',g,t,222,196,0)
    if ml in('teriak','ngakak'): m+=E(600+g,664+t,60,20,SAWO,0)+teriak(g,t-6,1.05 if ml=='teriak' else 1.25)
    return m+P('M424 646 Q440 750 600 768 Q760 750 776 646 Q740 712 672 712 H528 Q460 712 424 646Z',HIT)+P('M388 470 C380 300 500 262 600 262 C700 262 820 300 812 470Z','#F2B632')+P('M350 480 Q600 410 850 480 L834 512 Q600 452 366 512Z','#D9982A')+P('M560 270 H640 V420 H560Z','#F7CE6A',w=12)+E(600,372,38,38,'#FFF8E6')+(P(f'M{700+g} {556+t} l40 60',w=9,st=tua(SAWO,.6)))
def md_baju(): return baju(_mp,1.34,1060)+P('M470 746 L440 1062 H520 L540 752Z M730 746 L760 1062 H680 L660 752Z','#F08A24')+P('M452 930 H526 M674 930 H748',w=16,st='#FFF1D0')+P('M424 1052 H776 V1100 H424Z','#3A2C20')+P('M566 1048 H634 V1104 H566Z','#C9CDD0',w=11)
def md_kaki(a=None,b=None,ra=0,rb=0):
    if a is None: return kaki(MK,MS,1.25)+celana(MC,1.3,1030,1320)
    return tungkai(a,MC,MK,MS,ra,176,70,1.)+tungkai(b,MC,MK,MS,rb,176,70,1.)+P('M412 1040 H788 L772 1150 Q600 1200 428 1150Z',MC)+P('M446 1092 H754 L744 1144 Q600 1180 456 1144Z',MC,w=0)
def mt(q): return tg(q,SAWO,SAWO,ML_,1)
def lgs(x,y,r,s=.74,ges=0): return G(G(pp.linggis_(0,0,0,1.),f'translate(0 {ges})'),f'translate({x} {y}) rotate({r}) scale({s})')
LSM=1.1
def md(kk_,isi,r=0,x=600,y=1060): return _md+kk_+putar(isi,r,x,y)
@p6('Mandor Linggis','Menyeret linggis',13,LSM,(-350,40,2300,1500))
def md_seret():
    l,_=mt([(407,825),(290,930),(330,1060)]); r,h=mt([(793,825),(930,930),(990,1060)]); k=md_kaki([(520,1110),(420,1200),(330,1300)],[(680,1110),(780,1190),(850,1290)],8,-16)
    gs=P('M1500 1424 H1880 M1640 1396 H1800',w=13,st='#8F8A85')+percik(1830,1380,.62,8,'#FFB000',4)
    return md(k,l+md_baju()+md_kep('dingin','galak','gigi',-30,4),-4)+lgs(h[0],h[1]-6,-68,.74,520)+putar(r,-4,600,1060)+gs
@p6('Mandor Linggis','Mengangkat linggis di atas nisan',13,LSM,(-650,-400,2100,1940))
def md_angkat():
    l,h=mt([(407,825),(230,700),(200,480)]); r,h2=mt([(793,825),(980,640),(880,330)]); k=md_kaki([(520,1110),(420,1200),(380,1310)],[(680,1110),(780,1200),(820,1310)],4,-4); a=math.degrees(math.atan2(h[0]-h2[0],-(h[1]-h2[1])))+180
    return md(k,md_baju()+md_kep('dingin','galak','gigi',-32,8)+lgs((h[0]+h2[0])/2,(h[1]+h2[1])/2,a,.74,60)+l+r,-3)
@p6('Mandor Linggis','Menusuk tanah',14,LSM,(-650,40,2000,1500))
def md_tusuk():
    l,h=mt([(407,825),(250,900),(120,930)]); r,h2=mt([(793,825),(700,1040),(330,1060)]); k=md_kaki([(520,1110),(400,1190),(360,1310)],[(680,1110),(830,1170),(900,1300)],4,-14)
    rt=P('M40 1390 L-60 1370 L-130 1410 L-260 1380 L-350 1420 L-520 1390 M40 1390 L150 1420 L230 1392 M-60 1370 L-120 1320 M-260 1380 L-300 1440',w=22)+P('M-110 1250 l-50 -70 l70 -30 l50 60Z M170 1230 l30 -66 l64 30 l-24 66Z M-250 1290 l-36 -44 l50 -30 l36 44Z','#6B6462',w=15)
    return rt+md(k,md_baju()+md_kep('dingin','galak','teriak',-34,14),-9)+lgs(44,1010,4,.74,-160)+putar(l,-9,600,1060)+putar(r,-9,600,1060)+cepat([(-130,900,0,-130),(190,820,0,-110)],w=15)
@p6('Mandor Linggis','Tertawa',14,LSM,(-350,-60,1900,1600))
def md_tawa():
    l,h=mt([(407,825),(270,960),(440,1000)]); r,h2=mt([(793,825),(960,900),(930,740)])
    return md(md_kaki(),lgs(h2[0]-10,h2[1],62,.74,-40)+md_baju()+putar(md_kep('senang','galak','ngakak',0,-14),7)+l+r,3)+cepat([(250,430,-70,-50),(230,560,-90,-10),(250,690,-80,34)],w=15)
@p6('Mandor Linggis','Turun pelan dengan lampu helm',15,LSM,(-750,-460,2100,2000))
def md_turun():
    a=pp._id() if hasattr(pp,'_id') else 'sr1'; l,h=mt([(407,825),(290,930),(330,1060)]); r,h2=mt([(793,825),(960,760),(900,520)])
    sn=f'<defs><linearGradient id="{a}" gradientUnits="userSpaceOnUse" x1="560" y1="380" x2="-500" y2="1100"><stop offset="0" stop-color="#FFF3B8" stop-opacity=".95"/><stop offset="1" stop-color="#FFF3B8" stop-opacity="0"/></linearGradient></defs><path d="M560 350 L-740 700 L-420 1500 L590 410Z" fill="url(#{a})"/>'
    tl=limb(f'M{h2[0]+4} -460 V1370',20,'#C9A56A')+''.join(P(f'M{h2[0]-6} {y} l20 16',w=7,st='#8A5A34') for y in range(-420,1360,60)); k=md_kaki([(520,1110),(450,1230),(500,1330)],[(680,1110),(800,1180),(870,1290)],6,-6)
    return tl+sn+md(k,lgs(330,1010,16,.60,0)+l+md_baju()+md_kep('dingin','galak','datar',-34,14),0)+r
@p6('Mandor Linggis','Menusuk ke bawah di udara',19,LSM,(-750,-160,2300,2150))
def md_udara():
    l,h=mt([(407,825),(270,960),(330,1080)]); r,h2=mt([(793,825),(760,1010),(560,1120)]); k=md_kaki([(520,1100),(620,1230),(820,1220)],[(680,1090),(860,1120),(1010,1000)],-70,-96); a=math.degrees(math.atan2(h[0]-h2[0],-(h[1]-h2[1])))
    return cepat([(860,220,60,-140),(1010,360,70,-130),(1120,560,60,-120)])+md(k,md_baju()+md_kep('dingin','galak','teriak',-30,16)+lgs(330,1180,20,.74,60)+l+r,-24,600,900)
@p6('Mandor Linggis','Terlempar, linggisnya patah',19,LSM,(-850,-420,2600,2050))
def md_lempar():
    l,h=mt([(407,825),(250,760),(120,620)]); r,h2=mt([(793,825),(960,760),(1090,640)]); k=md_kaki([(520,1100),(400,1180),(250,1130)],[(680,1100),(780,1230),(930,1240)],70,-50)
    pt=G(limb('M0 -560 V-10',34,'#8C959B')+P('M-26 -20 L-10 26 L4 -4 L16 30 L26 -20Z','#B8C0C4',w=16)+P('M-34 -560 L-16 -690 H16 L34 -560Z','#B8C0C4')+P('M-7 -500 V-60',w=7,st='#DDE2E5'),'translate(-180 440) rotate(-48) scale(.74)')+G(limb('M0 20 V600',34,'#8C959B')+P('M-26 26 L-12 -18 L2 10 L14 -24 L26 26Z','#B8C0C4',w=16)+P('M-34 590 L-54 700 L-10 676 L-10 700 L10 700 L10 676 L54 700 L34 590Z','#B8C0C4')+P('M-7 60 V540',w=7,st='#DDE2E5'),'translate(1330 120) rotate(-24) scale(.74)')
    return cepat([(-420,1040,-170,60),(-380,1180,-170,90),(-430,900,-150,30)])+pt+md(k,l+r+md_baju()+md_kep('lebar','naik','teriak',14,-6),24,600,900)
@p6('Mandor Linggis','Lari, kertasnya jatuh','20A',LSM,(-350,40,2100,1500))
def md_lari():
    l,_=mt([(407,825),(300,950),(400,1040)]); r,h=mt([(793,825),(930,940),(1040,850)]); k=md_kaki([(520,1100),(400,1190),(250,1190)],[(680,1100),(860,1130),(880,1260)],76,-16)
    ks=G(P('M-90 -110 L90 -110 L90 60 L70 110 L20 92 L-30 112 L-90 90Z','#E9D9B4')+P('M90 60 L70 110 L20 92 L-30 112 L-90 90',w=20,st='#4A3A2C')+P('M-54 -66 H54 M-54 -30 H54 M-54 6 H20',w=9,st='#8C7A58'),'translate(1240 1130) rotate(24)')+P('M1130 960 q40 30 20 70 M1330 900 q-30 40 0 80',w=13,st='#8F8A85')
    return P('M1050 620 h150 M1090 760 h170 M-20 0',w=13,st='#8F8A85')+ks+G(md(k,r+md_baju()+md_kep('lebar','sedih','gigi',20,4)+l,8),'translate(1200 0) scale(-1 1)')+''
# ================================================================ CORET, adegan 20B (gaya garis sendiri, bentuk A dari desain final)
from coretbaru import A as CA,mata as cmata,AR,KR,jambul,mulut as cmulut,goresan as cgor,kusut
CK=dict(coret=1); CS=.588
def merem(): return ''.join(P(f'M{606+g*68-34} 866 Q{606+g*68} 892 {606+g*68+34} 866',w=15,st=AR) for g in(-1,1))
@p6('Coret','Berkedip','20B',CS,(-150,560,1400,900),**CK)
def cr_kedip(): return CA('','senyum','turun',3,ekor=0)+merem()
@p6('Coret','Mengintip dari halaman','20B',CS,(-150,540,1500,720),**CK)
def cr_intip():
    s=CA('biasa','',"turun",3,(-2,3),ekor=0); return f'<defs><clipPath id="ci"><rect x="-150" y="400" width="1500" height="560"/></clipPath></defs><g clip-path="url(#ci)">{s}</g>'+P('M60 960 Q600 930 1150 960',w=15,st='#D9C7A0')+P('M352 940 q-6 -34 22 -40 M392 936 q-2 -36 26 -38 M432 936 q4 -34 28 -30 M860 936 q-4 -34 -28 -30 M900 938 q0 -36 -26 -38 M940 942 q4 -36 -22 -42',w=16,st=AR)
@p6('Coret','Melompat keluar','20B',CS,(-150,440,1500,1100),**CK)
def cr_lompat():
    s=CA('senang','tawa','angkat',5,jr=8).replace('M556 1240 L540 1400 q-6 26 -50 22 M650 1240 L668 1400 q6 26 50 22','M556 1240 L452 1330 q-26 14 -46 -20 M650 1240 L772 1310 q30 10 44 -26'); return G(s,'rotate(-8 606 950)')+P('M480 1440 l-30 60 M610 1450 v64 M740 1440 l30 60',w=15,st=AR)
# ================================================================ PROPERTI BARU
@p6('Lentera Semeru','Cahaya hangat di tepi danau','20B',.6,(0,0,560,760),benda=1)
def lentera(): return P('M170 250 C150 90 230 40 280 40 C330 40 410 90 390 250',w=16,st='#6F757B')+P('M210 190 H350 L330 120 H230Z','#6F757B')+P('M196 250 H364 V200 H196Z','#4A4F55')+P('M200 254 C150 340 160 470 206 540 H354 C400 470 410 340 360 254Z','#FFE39A')+P('M280 330 C330 400 326 470 280 500 C234 470 230 400 280 330Z','#FF9E2C',w=11)+E(280,466,18,26,'#FFF6CF',0)+P('M172 300 V540 M388 300 V540',w=14)+P('M180 540 H380 L404 640 H156Z','#6F757B')+P('M150 640 H410 V676 H150Z','#4A4F55')
