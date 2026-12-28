"""Kartu judul, kartu nama jurus, tulisan bunyi, dan efek episode 1. Cetak: python3 cetakpose.py tulisan TUL [nama ...]"""
from properti import *
import random
TUL={}
def tl(judul,adegan,kotak,kel='bunyi'):
    def d(f): TUL[f.__name__]=dict(judul=judul,adegan=adegan,kotak=kotak,kel=kel,skala=1,fn=f); return f
    return d
KR='#FFF6DC'
def huruf(t,x,y,s,f,tebal=.16,jarak=.02,geser=.05,seed=1,naik=.0,bayang=INK,goyang=6):   # huruf satu per satu, miring sedikit, berbayang tebal
    r=random.Random(seed); lb={'I':.30,' ':.26,'J':.42,'L':.41,'E':.42,'F':.42,'T':.44,'M':.62,'W':.68,'1':.30,'!':.28}; w=[lb.get(c,.50)*s for c in t]; W=sum(w)+jarak*s*(len(t)-1); X=x-W/2; a=b=''
    for i,c in enumerate(t):
        cx=X+w[i]/2; cy=y-naik*s*(i-(len(t)-1)/2)+r.uniform(-.03,.03)*s*(goyang/6); q=r.uniform(-goyang,goyang)
        k=lambda dx,dy,fl,st,sw_: f'<text transform="translate({cx+dx:.0f} {cy+dy:.0f}) rotate({q:.1f})" text-anchor="middle" font-family="Londrina" font-size="{s}" fill="{fl}" stroke="{st}" stroke-width="{sw_:.0f}" stroke-linejoin="round">{c}</text>'
        if c!=' ': a+=k(geser*s,geser*s,bayang,bayang,tebal*s)+k(0,0,INK,INK,tebal*s); b+=k(0,0,f,f,0)
        X+=w[i]+jarak*s
    return a+b
def ledak(x,y,r1,r2,n,f,seed=1,w=22,lx=1.35):
    r=random.Random(seed); p=[]
    for i in range(2*n):
        a=math.pi*i/n+r.uniform(-.06,.06); q=(r2 if i%2==0 else r1)*r.uniform(.84,1.12); p.append(f'{x+q*lx*math.cos(a):.0f} {y+q*math.sin(a):.0f}')
    return P('M'+' L'.join(p)+'Z',f,w=w)
@tl('Pensil ketemu linggis','14',(-40,-60,1400,900))
def trang(): return ledak(650,380,250,400,15,'#FFE27A',3)+ledak(650,380,190,290,13,'#FFFDF0',5,14)+huruf('TRANG!',650,480,300,'#8FD8E6',seed=2,naik=.05)
@tl('Tanah terbelah','14',(-40,-60,1400,900))
def brak(): return ledak(650,390,240,410,12,'#7A5236',7)+P('M110 660 L330 560 L420 640 L620 560 L760 660 L960 570 L1190 670',w=26)+huruf('BRAK!',650,500,380,'#F2B632',seed=4,naik=-.03,goyang=9)
@tl('Hutan tumbuh','18',(-40,-60,1400,900))
def duar(): return ledak(650,380,260,420,17,'#F08A24',9)+ledak(650,380,200,320,15,'#FFE27A',2,14)+huruf('DUAR!',650,490,360,KR,seed=6,goyang=8)
@tl('Tebasan pensil','14, 19',(-40,-60,1400,900))
def sreet(): return P('M40 620 C400 560 860 420 1260 120 C960 460 520 660 60 690Z','#3A3533',w=18)+P('M120 640 C460 590 860 470 1160 250',w=12,st='#8F8A85')+huruf('SREEET',640,430,270,'#FFFDF0',seed=8,naik=.16,goyang=4)
@tl('Perut lapar','8',(0,0,1300,620))
def kruyuk(): return P('M150 400 q60 -90 130 -10 t130 -10 t130 -10 t130 -10 t130 -10 t130 -10 t130 -10',w=30)+P('M150 400 q60 -90 130 -10 t130 -10 t130 -10 t130 -10 t130 -10 t130 -10 t130 -10',w=12,st='#8FD8E6')+huruf('KRUYUUUK',650,380,210,'#7FBF7A',seed=3,goyang=11)
@tl('Centong mendarat','10',(0,0,900,560))
def tok(): return ledak(450,280,170,260,11,'#FFE27A',4)+huruf('TOK!',450,370,250,KR,seed=5,goyang=8)
def sinar(cx,cy,n,r0,seed,f,lo=.004,hi=.022,R=1500,op=1):
    r=random.Random(seed); o=''
    for i in range(n):
        a=2*math.pi*(i+r.uniform(-.4,.4))/n; q=r0*r.uniform(.85,1.7); d=r.uniform(lo,hi); o+=f'M{cx+q*math.cos(a):.0f} {cy+q*.62*math.sin(a):.0f} L{cx+R*math.cos(a-d):.0f} {cy+R*math.sin(a-d):.0f} L{cx+R*math.cos(a+d):.0f} {cy+R*math.sin(a+d):.0f}Z'
    return f'<path d="{o}" fill="{f}" opacity="{op}"/>'
def jati(x,y,h,c,s=1,seed=1):   # siluet pohon jati
    r=random.Random(seed); w=h*.035; o=f'M{x-w} {y} L{x-w*.5} {y-h*.8} H{x+w*.5} L{x+w} {y}Z'; g=f'<path d="{o}" fill="{c}"/>'
    for i in range(9): a=r.uniform(-1,1); b=r.uniform(.52,1.0); g+=f'<ellipse cx="{x+a*h*.17*(1.25-abs(b-.75)*2.2):.0f}" cy="{y-h*b:.0f}" rx="{h*r.uniform(.08,.13):.0f}" ry="{h*r.uniform(.055,.085):.0f}" fill="{c}"/>'
    return g
@tl('Kartu nama jurus','18',(0,0,1920,1080),'kartu')
def kartu_jurus():
    o='<defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262C68"/><stop offset=".45" stop-color="#5C4896"/><stop offset=".72" stop-color="#F68668"/><stop offset="1" stop-color="#FFD682"/></linearGradient></defs><rect x="-40" y="-40" width="2000" height="1160" fill="url(#lg)"/>'
    o+=sinar(960,560,110,560,3,'#FFF6DC',.003,.016,op=.55)
    r=random.Random(5)
    for k,(c,h0,yy) in enumerate((('#7A4A78',560,1010),('#4A3558',700,1050),('#1F2A2A',900,1120))):
        for i in range(17-3*k): 
            x=-40+i*2000/(16-3*k)+r.uniform(-30,30); m=abs(x-960)/960; o+=jati(x,yy,h0*(.42+.62*m)*r.uniform(.85,1.1),c,1,i+40*k)
    o+=P('M120 900 C520 860 1300 860 1800 780 C1860 770 1880 800 1820 812 C1300 910 560 930 130 930Z',INK,w=0)
    return o+huruf('JURUS GAMBAR ULANG',960,390,140,'#FFD682',seed=3,goyang=2.5,tebal=.2)+huruf('HUTAN JATI',960,740,345,KR,seed=7,goyang=4,tebal=.15,geser=.045)
@tl('Garis kecepatan','14, 18, 19',(0,0,1920,1080),'kartu')
def kecepatan(): return sinar(960,540,150,620,11,INK,.002,.012)+sinar(960,540,60,700,4,'#FFFDF0',.002,.008)
@tl('Percikan tebasan','14, 19',(0,0,900,600),'bunyi')
def percikan():
    r=random.Random(4); o=ledak(450,300,84,230,8,'#FFFDF0',2,15,1.2)+ledak(450,300,40,110,8,'#FFE27A',6,9,1.2)
    for i in range(22): a=r.uniform(0,6.28); q=r.uniform(190,300); l=r.uniform(20,60); x,y=450+q*1.3*math.cos(a),300+q*.85*math.sin(a); d=f'M{x:.0f} {y:.0f} l{l*math.cos(a):.0f} {l*math.sin(a):.0f}'; o+=P(d,w=20)+P(d,w=8,st='#F2B632')
    return o
@tl('Jejak penghapus','16',(0,0,900,480),'bunyi')
def hapus():
    r=random.Random(9); o=P('M40 330 C120 150 260 380 360 200 C440 70 540 380 640 220 C720 110 800 250 860 170',w=150,st='#FFFDF6')+P('M40 330 C120 150 260 380 360 200 C440 70 540 380 640 220 C720 110 800 250 860 170',w=8,st='#D9CFC0',x='stroke-dasharray="60 40"')
    return o+''.join(G(P('M-16 -5 Q0 -14 16 -3 Q8 10 -10 8Z','#ED7785',w=8),f'translate({r.uniform(80,840):.0f} {r.uniform(330,460):.0f}) rotate({r.uniform(0,180):.0f})') for _ in range(16))
def judulseri(x,y,s): return huruf('SKETSA INDONESIA',x,y,s,'#FFD682',seed=5,goyang=3,tebal=.2)
@tl('Kartu judul','1',(0,0,1920,1080),'kartu')
def kartu_judul():
    s=.36; pn=f'<g transform="translate(500 818) rotate(-1.5)">{img("pensil",0,0,2538*s,204*s)}</g>'
    return judulseri(960,270,120)+huruf('DANAU YANG NGGAK PERNAH',960,510,140,KR,seed=2,goyang=2.5,tebal=.17)+huruf('JERNIH LAGI',960,750,250,KR,seed=9,goyang=3,tebal=.15)+pn+TX('EPISODE 1',960,980,76,KR,f'stroke="{INK}" stroke-width="18" paint-order="stroke" stroke-linejoin="round" letter-spacing="10"')
@tl('Kartu akhir','20B',(0,0,1920,1080),'kartu')
def kartu_akhir(): return huruf('BERSAMBUNG',960,560,300,KR,seed=4,goyang=3,tebal=.15)+huruf('EPISODE 2: TUJUH TANGAN',960,760,120,'#FFD682',seed=6,goyang=2,tebal=.2)
