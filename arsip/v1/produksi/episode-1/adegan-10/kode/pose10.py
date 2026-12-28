"""Potongan badan untuk adegan 10, supaya kaki, tangan, kepala, dan pintunya bisa bergerak. Bentuk dan warnanya dari semeru19.py dan pose6.py, nggak ada desain yang diubah.
Pelanggan di sini menghadap ke kanan (ke Semeru), digambar ulang dengan tangan kanan yang maju, bukan gambar yang dibalik.
Cetak: python3 cetak10.py [nama ...]. Titik tangan tiap lengan ikut disimpan di pose/seri10.json"""
import random
from pose import *; import properti as pp; import pose6 as p6; import semeru19 as s9
from pose6 import bt_bad,bt_kep,SGL,_bp,_bd,putar,BTK
from semeru19 import lgn,kk,kk2,kp,wj,dada,selendang,jaket,berdiri,PINTU,LANGSAT,HK
A10={}; TANGAN={}
KS=(-250,-160,1700,1650); KU=(-250,40,1700,1500)
def ly(nama,fn,kotak=KU,z=1.): A10[nama]=dict(kotak=kotak,fn=fn,z=z)
def cam(a,b,u): return a+(b-a)*u
def seri(nama,q0,q1,n,buat,kotak=KU,z=1.,tengah=None):   # lengan bertahap dari q0 ke q1. tengah = geseran pergelangan dan siku di tengah jalan (biar lintasannya melengkung)
    T=[]
    for i in range(n):
        u=i/(n-1); q=[(cam(a[0],b[0],u),cam(a[1],b[1],u)) for a,b in zip(q0,q1)]; k=4*u*(1-u)
        if tengah: q[1]=(q[1][0]+tengah[0][0]*k,q[1][1]+tengah[0][1]*k); q[2]=(q[2][0]+tengah[1][0]*k,q[2][1]+tengah[1][1]*k)
        s,h=buat(q,u); T.append([round(h[0],1),round(h[1],1)]); ly(f'{nama}{i}',(lambda s=s:s),kotak,z)
    TANGAN[nama]=T
# ================================================================ SEMERU 19, tanpa alas kaki, pintu di punggung
ly('s10_pintu',lambda:PINTU,KS)
for i,b in enumerate((-1,-.5,0,.5,1)): ly(f's10_badan{i}',(lambda b=b:dada()+selendang(46*b,40*b)+jaket((34*b,-10*abs(b),30*b,-8*abs(b)))),KS)
ly('s10_kaki',lambda:berdiri('telanjang'),KS)
NJ=12
def langkah(f):   # satu gambar kaki melangkah ke kiri, f = 0..1
    def k(p,hx,kaca):
        a=2*math.pi*p; x=hx-128*math.cos(a); naik=max(0,-math.sin(a)); y=1322-120*naik; hy=1068; d=math.hypot(x-hx,y-hy); L=max(d/2+2,140); h=math.sqrt(max(0,L*L-d*d/4)); mx,my=(hx+x)/2,(hy+y)/2; nx,ny=-(y-hy)/d,(x-hx)/d
        if nx>0: nx,ny=-nx,-ny
        return kk2((hx,hy),(mx+nx*h,my+ny*h),(x,y),-26*naik*(1 if math.cos(a)<0 else -.5),'telanjang',(94,86,98),kaca)
    return k(f+.5,664,-1)+k(f,546,1)
for i in range(NJ): ly(f's10_jalan{i}',(lambda i=i:langkah(i/NJ)),KS)
AL=((512,800),(380,880),(372,1050)); AR=((702,800),(830,880),(838,1050))
def _lg(q,u,jari=0):
    k,t,h,a=lgn(q); s=k+t
    if jari: p=jari; s+=P(f'M{h[0]} {h[1]-34} V{h[1]-34-78*p:.0f}',w=54)+P(f'M{h[0]} {h[1]-30} V{h[1]-34-78*p:.0f}',w=20,st=HK)
    return s,h
seri('s10_al',AL,((512,800),(388,930),(268,914)),6,_lg,KS)                                   # menadahkan tangan kiri untuk barang
seri('s10_ar',AR,((702,800),(860,860),(890,720)),7,lambda q,u:_lg(q,u,max(0,(u-.6)/.4)),KS,tengah=((30,10),(74,0)))   # mengangkat satu jari
KEP=dict(datar=('biasa','galak','datar',0,0),kedip=('tutup','galak','datar',0,0),kiri=('biasa','galak','datar',-15,3),kiri_kedip=('tutup','galak','datar',-15,3),omong=('biasa','galak','kecil',8,0),omong_o=('biasa','galak','o',8,0),omong_d=('biasa','galak','datar',8,0),
    kena=('rapat','galak','gigit',0,12),bawah=('bawah','galak','datar',-14,10),atas=('biasa','galak','datar',-6,-12))
for n,a in KEP.items(): ly('s10_k_'+n,(lambda a=a:kp(*a)),KS)
# wajah dekat: alis dicetak terpisah supaya bisa bergerak sendiri. Alisnya sama persis dengan desain final
ALIS=P('M458 565 L558.6 607 M637.8 607 L738.6 565',w=26)
def tanpa_alis(s): assert s.count(ALIS)==1,s.count(ALIS); return s.replace(ALIS,'')
ly('s10_dekat',lambda:tanpa_alis(kp('biasa','galak','datar')),(120,170,960,640),2.5); ly('s10_dekat_kedip',lambda:tanpa_alis(kp('tutup','galak','datar')),(120,170,960,640),2.5); ly('s10_dekat_alis',lambda:ALIS,(120,170,960,640),2.5)
# ================================================================ BARANG
DP=lambda:G(P('M-60 -40 H60 V44 H-60Z','#8A5A34')+P('M-60 0 H60',w=8)+E(38,16,8,8,'#F2B632',5)+P('M-44 -40 v-24 h84 v24','#7FBF7A',w=9),'scale(1.15)')
def JM(): q=(0,0); return P(f'M-46 6 Q-70 60 -26 78 M46 6 Q70 56 26 78',w=34)+P(f'M-46 6 Q-70 60 -26 78 M46 6 Q70 56 26 78',w=14,st='#8A5A34')+E(0,0,42,42,'#FFF8E6',12)+P('M0 0 v-22 M0 0 h16',w=8)
GRB='M-56 10 C-60 -50 -10 -64 24 -50 C30 -28 52 -26 60 -10 C62 40 20 56 -10 50 C-44 50 -56 30 -56 10Z'   # sudah tergigit di kanan atas, sama dengan desainnya
GR=lambda:G(P(GRB,'#D9982A')+P('M-26 -10 l14 10 M0 14 l16 6 M-30 24 l10 6',w=7,st='#8A5A20'),'scale(1.12)')
GR_UTUH=lambda:G(P('M-56 10 C-60 -50 -10 -64 24 -56 C52 -50 66 -30 62 -4 C62 40 20 56 -10 50 C-44 50 -56 30 -56 10Z','#D9982A')+P('M-26 -10 l14 10 M0 14 l16 6 M-30 24 l10 6 M20 -30 l14 8',w=7,st='#8A5A20'),'scale(1.12)')
KB_=(-150,-150,300,300)
for n,s in(('dompet',DP),('jam',JM),('gorengan',GR),('gorengan_utuh',GR_UTUH)): ly('b10_'+n,s,KB_,1.6)
ly('b10_gelas',lambda:P('M-34 -50 L-28 50 H28 L34 -50Z','#E9C08A',w=14)+P('M-31 -14 L-26 46 H26 L31 -14Z','#8A4A24',w=0)+P('M-34 -50 L-28 50 H28 L34 -50Z',w=14),KB_,1.3)
ly('b10_bon',lambda:G(pp.bon(),'translate(-210 -240)'),(-190,-240,380,480),2.4)
ly('b10_centong',lambda:pp.centong_(0,0,0),(-120,-290,240,420),1.6)
def balon():
    o=P('M-250 20 C-300 -90 -230 -190 -120 -176 C-70 -260 90 -262 130 -180 C240 -196 312 -90 252 6 C290 110 190 180 100 150 C40 210 -90 206 -124 146 C-220 170 -300 100 -250 20Z','#FFFDF6',w=20)
    return o+E(-232,206,30,24,'#FFFDF6',15)+E(-286,262,17,14,'#FFFDF6',12)+s9.piring_(0,56,1.05)
ly('b10_balon',balon,(-340,-300,680,620),1.4)
ly('b10_bintang',lambda:P('M'+' L'.join(f'{math.cos(-1.5708+i*math.pi/5)*(60 if i%2==0 else 26):.1f} {math.sin(-1.5708+i*math.pi/5)*(60 if i%2==0 else 26):.1f}' for i in range(10))+'Z','#FFD23F',w=15),(-90,-90,180,180),1.4)
ly('b10_keringat',lambda:P('M0 -34 Q30 10 0 30 Q-30 10 0 -34Z','#8FD8E6',w=10),(-60,-60,120,120),1.6)
# ================================================================ TIGA PELANGGAN
KE=((-1,))
_s,_sp=pola('garis','#D9E6EC','#5C86B8','#D9E6EC'); _y,_yp=pola('bunga','#D96F3E','#FFD9A8','#FFF1D0'); HJ_='#6BB04A'
ly('sp10_badan',lambda:_s+kaki(SAWO,'#33373C',1.15)+celana('#6B5A48',1.2)+baju(_sp,1.22,1065)+P('M560 744 L600 800 L640 744',w=11))
ly('sy10_badan',lambda:_y+kaki(MUDA,'#8A5A34')+badan(_yp,1.12,1290,.98))
ly('mm10_badan',lambda:kaki(LANGSAT,'#33373C')+celana('#3D5A80')+baju(HJ_,1.,1066)+P('M600 760 V1062',w=9)+P('M470 1000 h70 M660 1000 h70',w=9))
def _t(d,c,k,L): return lambda q,u:(lambda r:(d+r[0],r[1]))(tg(q,c,k,L,1))
seri('sp10_ar',[(771,820),(860,930),(740,990)],[(771,820),(910,870),(1050,800)],6,_t(_s,_sp,SAWO,90),tengah=((20,0),(40,20))); seri('sp10_al',[(429,825),(330,925),(430,990)],[(429,825),(324,900),(289,770)],4,_t(_s,_sp,SAWO,90))
seri('sy10_ar',[(757,820),(850,930),(730,960)],[(757,820),(900,900),(1050,850)],6,_t(_y,_yp,MUDA,88),tengah=((20,0),(40,20))); seri('sy10_al',[(443,820),(340,930),(470,985)],[(443,820),(330,900),(330,770)],4,_t(_y,_yp,MUDA,88))
seri('mm10_ar',[(740,820),(850,900),(720,760)],[(740,820),(880,880),(1020,830)],6,_t('',HJ_,LANGSAT,84),tengah=((20,10),(50,40))); seri('mm10_al',[(460,820),(350,930),(460,1010)],[(460,820),(320,760),(400,660)],4,_t('',HJ_,LANGSAT,84))
seri('mm10_ambil',[(740,820),(850,900),(790,960)],[(740,820),(905,700),(925,440)],7,_t('',HJ_,LANGSAT,84),tengah=((20,10),(50,0)))
SPT=P('M388 480 C384 360 490 320 600 320 C710 320 816 360 812 480 Q600 400 388 480Z','#2F6FA8')+P('M560 420 Q760 400 880 470 Q760 470 640 452Z','#234F7C')
def sp_k(m,a,l,g=34,t=2,kr=1): return muka(SAWO,m,a,l,g,t,222)+SPT+(P('M364 560 q-26 40 0 56 q26 -16 0 -56Z','#8FD8E6',w=9) if kr else '')
KRD=P('M374 640 C340 380 470 318 600 318 C730 318 860 380 826 640 C840 740 740 800 600 806 C460 800 360 740 374 640Z M414 580 C414 690 500 748 600 748 C700 748 786 690 786 580 C786 470 716 424 600 424 C484 424 414 470 414 580Z','#3E8E7E',x='fill-rule="evenodd"')
def sy_k(m,a,l,g=30,t=2): return muka(MUDA,m,a,l,g,t)+KRD
HLM=P('M372 560 C360 380 470 300 600 300 C730 300 840 380 828 560 L790 560 C780 480 720 440 600 440 C480 440 420 480 410 560Z','#F2B632')+P('M412 470 Q600 400 788 470',w=8)+P('M560 304 V410 M640 304 V410',w=9)
def mm_k(m,a,l,g=32,t=2): return muka(LANGSAT,m,a,l,g,t)+HLM
KEB=dict(santai=('biasa','datar','senyum'),tawa=('senang','naik','tawa'),kedips=('tutup','datar','senyum'),beku=('lebar','sedih','takut'),bekuk=('tutup','sedih','takut'),telan=('lebar','sedih','datar'),gigi=('lebar','sedih','gigi'),lega=('biasa','naik','senyum'))
for n,a in KEB.items():
    dep=n in('santai','tawa','kedips')
    ly('sp10_k_'+n,(lambda a=a,dep=dep,n=n:sp_k(*a,-30 if dep else 34,2,0 if dep or n=='lega' else 1))); a2=(a[0],'naik',a[2]) if a[1]=='sedih' else a
    ly('sy10_k_'+n,(lambda a=a2,dep=dep:sy_k(*a,-26 if dep else 30))); ly('mm10_k_'+n,(lambda a=a,dep=dep:mm_k(*a,26 if dep else 32)))
for n,f_ in(('sp',sp_k),('mm',mm_k)): ly(n+'10_k_toleh',(lambda f_=f_,n=n:f_('lebar','sedih','datar',-34 if n=='sp' else 34)))
ly('sy10_k_toleh',lambda:sy_k('lebar','naik','datar',-30))
ly('mm10_k_lirik',lambda:mm_k('biasa','sedih','datar',40,-10)); ly('mm10_k_gigit',lambda:mm_k('biasa','datar','gigi',18,6))
# ================================================================ BU TUM
KT_=(-150,-160,1700,1700)
ly('bt10_badan',lambda:bt_bad(),KT_); ly('bt10_al',lambda:_bd+tg(BTK,_bp,SAWO,92,1)[0],KT_)
_bt=lambda q,u:(lambda r:(_bd+r[0],r[1]))(tg(q,_bp,SAWO,92,1))
seri('bt10_ar',[(779,820),(890,700),(850,470)],[(779,820),(940,770),(1012,560)],6,_bt,KT_,tengah=((10,-10),(40,-20)))   # mengangkat centong lalu memukul
seri('bt10_bon',[(779,820),(930,900),(860,980)],[(779,820),(930,850),(1030,740)],6,_bt,KT_,tengah=((20,0),(40,20)))   # menyodorkan bon ke kanan
seri('bt10_pundak',[(421,820),(262,905),(388,1000)],[(421,825),(310,900),(275,760)],2,_bt,KT_)
BTU=dict(galak=('biasa','galak','cemberut',34,4),galak_kedip=('tutup','galak','cemberut',34,4),tagih=('biasa','galak','miring',30,4),tagih_kedip=('tutup','galak','miring',30,4),tagih_o=('biasa','galak','datar',30,4),teriak=('biasa','galak','teriak',32,2),depan=('biasa','galak','miring',0,2))
for n,a in BTU.items(): ly('bt10_k_'+n,(lambda a=a:SGL+bt_kep(*a)),KT_)
# ================================================================ TIGA KARTU: bayi, kecil, sekarang. Alisnya sama
KK=(-330,-400,660,880)
def bingkai_(warna): return P('M-280 -350 H280 V400 H-280Z','#FFFDF6',w=16)+f'<rect x="-240" y="-310" width="480" height="560" fill="{warna}" stroke="{INK}" stroke-width="10"/>'
def potong(s,i): return f'<defs><clipPath id="kk{i}"><rect x="-235" y="-305" width="470" height="550"/></clipPath></defs><g clip-path="url(#kk{i})">{s}</g>'
def label(t): return pp.TX(t,0,352,84)
def bayi():   # coretan bayi: kepala bulat, dibedong kain krem
    kn=P('M-150 330 C-210 150 -150 60 0 60 C150 60 210 150 150 330Z','#F1E6CF',w=17)+P('M-120 110 Q10 190 150 170 M-40 330 Q-10 240 120 180',w=10,st='#B9A98A')
    kp_=E(-172,-40,26,32,LANGSAT)+E(172,-40,26,32,LANGSAT)+E(0,-50,176,160,LANGSAT)+''.join(f'<ellipse cx="{g*112}" cy="24" rx="28" ry="18" fill="#F0607E" opacity=".42"/>' for g in(-1,1))+P('M-22 -200 q-14 -46 12 -70 q-4 34 24 40 q18 -20 40 -18 q-26 22 -24 50Z',HIT,w=13)
    kp_+=''.join(E(g*66,-14,23,29,INK,0)+E(g*66+6,-25,8,8,'#fff',0) for g in(-1,1))+P('M-30 58 H30',w=14); return kn+kp_
ALK=lambda g,x0,x1,y0,y1:P(f'M{g*x0} {y0} L{g*x1} {y1}',w=24)
ly('k10_bayi',lambda:bingkai_('#CFE4DC')+potong(bayi(),1)+label('LAHIR'),KK,1.15); ly('k10_bayi_alis',lambda:ALK(-1,112,30,-92,-60)+ALK(1,112,30,-92,-60),KK,1.15)
def sk_potong(): s=G(P('M480 980 V700 H720 V980Z',BJ,w=0)+baju(BJ,.86,1045)+silat()+muka(LANGSAT,'biasa','','datar',0,0)+E(716,640,20,12,ARANG,0)+rambut_depan(HIT,'jabrik'),'translate(-516 -482) scale(.86)'); return s
ly('k10_kecil',lambda:bingkai_('#F6DFA8')+potong(sk_potong(),2)+label('KECIL'),KK,1.15); ly('k10_kecil_alis',lambda:G(P('M480 496 L550 532 M720 496 L650 532',w=26),'translate(-516 -482) scale(.86)'),KK,1.15)
ly('k10_besar',lambda:bingkai_('#CDBBE4')+potong(G(dada()+jaket()+tanpa_alis(kp('biasa','galak','datar')),'translate(-444 -470) scale(.74)'),3)+label('SEKARANG'),KK,1.15); ly('k10_besar_alis',lambda:G(ALIS,'translate(-444 -470) scale(.74)'),KK,1.15)
ly('k10_tok',lambda:__import__('tulisan').tok(),(0,0,900,560),1.3)
