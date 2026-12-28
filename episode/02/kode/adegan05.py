"""Adegan 5, "Utang yang tumbuh"."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from tokoh import *
DUR=40.6; T=waktu(5); L=Layar(); K=semua(); B={}
TRUK=lru_cache(None)(lambda:Gbr(A+'benda/truk.png',j=(832,930)))
def s_truk(t):
    x=antara(t,(0,-560),(2.4,900),(8.6,985)); v=ss(0,.3,t)*(1-ss(1.7,2.5,t)); gy=6*sin(t*31)*v; z=antara(t,(0,1.),(4.4,1.03),(5.5,1.95),(8.5,2.05)); fx=antara(t,(4.4,960),(5.5,x+250)); fy=antara(t,(4.4,540),(5.5,285)); L.isi('#BFE3EA')
    with L.kamera(z,fx,fy):
        L.tempel(SAWAH2(),960,560); L.c.save(); L.garis([(-200,905),(960,896),(2200,906),(2200,1300),(-200,1300)],14,HITAM,tutup=True,isi='#C9A66B',halus=False); L.c.restore(); [L.garis([(q,950+(q*7)%90),(q+60,950+(q*7)%90)],7,'#A88450') for q in range(-150,2100,170)]
        L.bulat(x,1010,640,34,'#1A1008',al=.28); L.tempel(TRUK(),x,1020+gy,.94,.006*sin(t*27)*v); r_='teriak' if 2.6<t<3.6 else 'biasa'
        L.c.save(); L.c.rectangle(x+318,532+gy,196,122); L.c.clip(); L.tempel(K['bt'].p('k_'+('kedip' if (t+.5)%2.9<.12 else r_)),x+418,606+866*.30+gy+3*sin(t*9),.30); L.c.restore()
        K['sm'].gambar(L,x+372,478+gy+272*.29,.29,t,'biasa',angin=1+2*v,bayang=False,kaki=False,pensil=True); kret(L,x+366,478+gy-1158*.29-abs(sin(t*6))*9,.135,t,'senang' if t<6.6 else 'kedip','lambai' if t<6.6 else 'sorak',lompat=-1)
        for i in range(5):
            u=(t*2.2+i*.2)%1
            if v>.05: L.tempel(PUFF(i),x-700-u*260,985-u*60,.4+.7*u,al=v*(1-u))
    if t<4.8: kartu(L,'BU TUM','sopir warung',1590,330,min(t-2.55,(4.7-t)*3),1.05,.03)
    if t>5.2: kartu(L,'CORET','coretan hidup',560,330,min(t-5.35,(8.55-t)*3),1.2,.04)
def panen(L,k,x,y,s,t,rt,f=0,benih=0):
    """memotong padi: badan membungkuk berulang"""
    a=.5+.5*sin(t*3.1+f); def_=lambda L,A_,B_:(L.garis([(B_[0]-20,B_[1]+30),(B_[0]+30,B_[1]-60),(B_[0]-40,B_[1]-110)],16,'#8D959C'),[L.garis([(A_[0]+j*7,A_[1]+40),(A_[0]+j*9,A_[1]-120),(A_[0]+j*20,A_[1]-200)],10,'#E3B54A' if j%2 else '#B8862B') for j in range(-3,4)])
    K[k].gambar(L,x,y,s,t,rt,(-190,1010+40*a),(170-60*a,1050+60*a),pegang=def_,miring=.06*a-.02,bayang=False,kepala=(0,10*a,.05*a))
def s_panen(t):
    L.isi('#FBE3B0'); z=antara(t,(8.6,1.),(11.2,1.05),(11.9,1.55),(13.8,1.62)); fx=antara(t,(11.2,960),(11.9,900)); fy=antara(t,(11.2,540),(11.9,480))
    with L.kamera(z,fx,fy):
        L.tempel(SAWAH2(),960,560); q='biasa' if t<11.6 else 'sedih'
        panen(L,'t1',420,1010,.50,t,q,0); panen(L,'t2',900,985,.48,t,q,1.4); panen(L,'t3',1370,1015,.52,t,'biasa' if t<11.6 else 'sedih',2.7)
        for i in range(-6,46): x=i*46; h=130+30*sin(i*2.3); L.garis([(x,1190),(x+5*sin(t*2+i),1190-h),(x+30+6*sin(t*2+i),1190-h-40)],10,'#8A6A1E' if i%2 else '#C08F2C'); L.bulat(x+34+6*sin(t*2+i),1190-h-38,10,22,'#F2C860',5,rot=.5)
def tanaman(L,x,y,h,t,k=1.):
    """utang yang tumbuh: batang abu-abu berduri"""
    n=max(3,int(h/60)); p=[(x+34*k*sin(i*1.25+t*.8)*(i/n)**.6,y-h*i/n) for i in range(n+1)]; w=max(16,(20+h*.05))*k; L.garis(p,w+20,HITAM); L.garis(p,w,'#5E666E')
    for i in range(1,n): g=1 if i%2 else -1; X,Y=p[i]; L.garis([(X+g*w*.4,Y+12),(X+g*(w*.5+34*k),Y-14),(X+g*w*.4,Y-16)],8,HITAM,tutup=True,isi='#7D868E',halus=False); 
    for i in range(2,n,2): g=1 if i%4 else -1; X,Y=p[i]; L.garis([(X,Y),(X+g*70*k,Y-46*k),(X+g*150*k,Y-26*k),(X+g*90*k,Y+18*k)],10,HITAM,tutup=True,isi='#8B949B')
    return p[-1]
def s_utang(t):
    L.isi('#F7EDD3'); h=antara(t,(14.9,0),(15.6,150),(19.6,150),(20.2,230),(21.9,230),(22.5,320),(23.05,320),(23.35,360),(24.05,360),(24.4,640),(25.05,640),(25.5,1150),(26.6,1180)); z=antara(t,(13.8,1.12),(16.,1.05),(22.9,1.),(24.2,.86),(25.5,.66),(29.8,.64)); fy=antara(t,(22.9,560),(24.2,470),(25.5,330)); g=goncang(t,25.45,10,.3)
    with L.kamera(z,960,fy,*g):
        L.tempel(KERTAS(),960,420,2.); L.garis([(-900,930),(200,922),(960,934),(1700,924),(2900,930),(2900,2000),(-900,2000)],14,HITAM,tutup=True,isi='#B98A52'); 
        if t>25.2: L.garis([(1250,930),(560,936),(-300,1010),(800,1060),(1420,960)],0,isi='#3A3F45',al=.35*ss(25.2,25.8,t),tutup=True)
        x,y=tanaman(L,1230,936,h,t,1.15) if h>20 else (1230,900); q=1+.25*math.exp(-min([t-v for v in(23.1,24.1,25.1) if t>=v]+[9])*7)
        lb='2 JUTA' if t<24.08 else '5 JUTA' if t<25.08 else '11 JUTA'
        if t>15.4: L.tempel(teks(lb,(96 if t<24.08 else 150 if t<25.08 else 260),'#F4F1E8','#3C444B'),x,y-(60 if t<24.08 else 90 if t<25.08 else 150),lewat((t-15.4)/.3)*q,-.03+.03*sin(t*2),byg=(12,18,.35))
        rt='senang' if t<18 else 'biasa' if t<20.7 else 'sedih' if t<24.1 else 'takut'; bg=ss(24.0,25.8,t)
        def bawa(L,a,b):
            u=[(t-t0)/.55 for t0 in(18.75,20.95)]; 
            for w_ in u:
                if w_<0 or w_>1: continue
                karung(L,-150-w_*700,-520-260*sin(pi*w_),.5,-w_*2,byg=False)
            if t<16.4: [L.bulat((a[0]+b[0])/2+j*26,a[1]-22-abs(j)*-5,14,20,'#E3B54A',7,rot=j*.4) for j in(-1,0,1)]
        ki,kn=((-60,1000),(60,1000)) if t<16.4 else ((-230,900-80*sin(pi*lin(18.55,19.1,t))),(210,900)) if t<23 else ((-215,1050),(215,1050))
        K['mt'].gambar(L,640,985,.60,t,rt,ki,kn,pegang=bawa,miring=-.05*bg,kepala=(0,0,-.08*bg))
def s_kurang(t):
    L.isi('#F7EDD3'); u=t-26.45; a=.24*lewat((u-.55)/.5)*1.+.012*sin(t*3)
    with L.kamera(1.0+.03*u,960,560): L.tempel(KERTAS('#E6E4DC','kertas_abu'),960,540,1.1); L.garis([(-200,960),(2200,956)],13); timbangan(L,960,960,1.12,a,lambda L:karung(L,0,12,.40+0*u),lambda L:L.tempel(BATU('10'),0,8,1.25))
    if t>28.35: q=lin(28.3,28.47,t); L.tempel(teks('KURANG',170,'#F4F1E8','#3C444B'),960,120,.86+1.1*(1-q)**2,-.05,q,byg=(12,18,.4))
def s_lumbung(t):
    u=t-29.85; hl=ss(35.5,36.9,t); g_=ss(36.8,37.8,t); L.isi('#FBE9C4'); z=antara(t,(29.8,1.),(35.4,1.06),(36.2,1.06),(37.7,.84),(38.3,.84),(40.2,1.9)); fx=antara(t,(35.6,960),(37.7,900),(38.3,900),(40.2,825)); fy=antara(t,(35.6,560),(37.7,500),(38.3,500),(40.2,800))
    with L.kamera(z,fx,fy):
        L.tempel(KERTAS('#FBE3B4','kertas_hangat'),960,540,1.5); L.garis([(-700,960),(300,950),(960,962),(2700,952),(2700,2000),(-700,2000)],14,HITAM,tutup=True,isi='#B7A25A')
        L.tempel(LUMBUNG(),900,985,.74,0,(1-hl)*min(1,u/.4)); L.tempel(TIANG(300),900-110*.74,985,.80,0,1)
        for n,(k,x0,x1,t0,dr) in enumerate((('t1',-260,430,30.0,0),('t3',2200,1400,31.0,1),('t2',1500,2300,33.2,2))):
            if dr==2 and t<33.2: continue
            q=lin(t0,t0+2.2,t); x=lerp(x0,x1,ss(0,1,q)); jl=(t*1.7)%1 if 0<q<1 else None; K[k].gambar(L,x,1010,.44,t,'biasa' if dr<2 else 'senang',(-120,560),(120,560),langkah=jl,pegang=(lambda L,a,b:karung(L,0,-1010,.62,byg=False)) if not(dr<2 and t>t0+2.5) or dr==2 else None,al=1) if hl<.6 else None
        if g_>0:                                                                       # gudang orang berdiri mengelilingi tiangnya
            L.c.save(); L.c.rectangle(-900,960-1200*g_,3600,1400); L.c.clip(); L.tempel(GUDANG(False),900,1010,1.02); L.c.restore(); L.c.save(); L.c.rectangle(500,1010-560*g_,816,560*g_); L.c.clip(); L.garis([(500,450),(1316,450),(1316,1010),(500,1010)],0,isi='#22282D',tutup=True,halus=False); [karung(L,540+i*96,1000-(i%2)*4,.30,b=(31,44)[i%2],byg=False) for i in range(9) if abs(540+i*96-820)>70]; L.tempel(KABUT(128,'#FFE9A8'),820,840,3.2,0,.55); L.tempel(TIANG(300),819,990,1.12); L.garis([(500,1010),(500,450),(1316,450),(1316,1010)],36,HITAM,halus=False); L.c.restore()
    if 30.4<t<35.4: L.tempel(teks('LUMBUNG DESA',104),960,130,min(lewat((t-30.4)/.3),lin(35.4,35.2,t)*1.),-.02,byg=(10,14,.3))
BAB=[(0,s_truk),(8.62,s_panen),(13.8,s_utang),(26.45,s_kurang),(29.8,s_lumbung)]
def gambar(t):
    i=max(k for k,(a,_) in enumerate(BAB) if t>=a); BAB[i][1](t)
    if i and t-BAB[i][0]<.28:
        if i not in B: BAB[i-1][1](BAB[i][0]-.001); L.s.flush(); B.clear(); B[i]=didih(L.a.copy(),t); BAB[i][1](t)
        sobek(L,B[i],(t-BAB[i][0]+.02)/.28)
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a05'); lembar_foto('a05',X)
    else: rekam(gambar,'a05',DUR,int(sys.argv[2]),int(sys.argv[3]))
