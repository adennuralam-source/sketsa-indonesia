"""Adegan 7, "Tujuh tangan": kejutan pertama."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from tokoh import *
DUR=36.0; T=waktu(7); L=Layar(); K=semua(); B={}
def tanah(L,y=930): L.garis([(-900,y),(300,y-8),(960,y+4),(1700,y-6),(2900,y),(2900,2400),(-900,2400)],14,HITAM,tutup=True,isi='#C9A66B',halus=False)
def s_a(t):
    """Semeru melukis Pak Mitro di depan sawahnya"""
    L.isi('#FBE3B0'); u=t; a=t*10
    with L.kamera(1.0+.05*u,960+20*u,540):
        L.tempel(SAWAH2(),960,560); K['mt'].gambar(L,430,960,.50,t,'biasa',(-215,1050),(230,1000),pegang=lambda L,A_,B_:None); [karung(L,x,950,.42,b=b) for x,b in((180,31),(640,44))]
        K['sm'].gambar(L,1520,1050,.58,t,'biasa',pensil=False,kiri=(-330+16*sin(a),900+20*cos(a*1.3)),pegang=lambda L,A_,B_:L.tempel(PENSIL_T(),A_[0],A_[1],.62,pi-.30+.05*sin(a)),kepala=(-12,0,-.02)); kanvas(L,960,850,.70,None,1.,belakang=True)
# ---- di dalam kanvas
KT_=[((150,1150),(425,905),.10,-.2),((1500,1180),(1180,640),-.10,pi+.3),((1850,1160),(1585,585),.34,2.75),((520,1180),(745,560),-.08,-.35),((1230,1200),(1010,880),.06,-2.6),((330,1180),(640,985),.10,-.1),((960,1220),(965,470),.02,-pi/2)]   # dasar, tujuan, lengkung, arah
def rumahk(L,x,y,k=1.): L.garis([(x-110*k,y),(x-110*k,y-130*k),(x+110*k,y-130*k),(x+110*k,y)],13,HITAM,tutup=True,isi='#E6CFA0',halus=False); L.garis([(x-150*k,y-120*k),(x-60*k,y-220*k),(x+60*k,y-220*k),(x+150*k,y-120*k)],13,HITAM,tutup=True,isi='#B5653A',halus=False); L.garis([(x-26*k,y),(x-26*k,y-78*k),(x+26*k,y-78*k),(x+26*k,y)],10,HITAM,isi='#7E5430',halus=False)
def s_b(t):
    T0=(T[1][0]+.75,T[2][0]+.55,T[2][0]+3.0,T[3][0]+.05,T[3][0]+.75,T[3][0]+1.42,T[3][0]+2.15)
    z=antara(t,(4.,1.25),(4.4,1.25),(5.6,1.45),(8.6,1.45),(9.4,1.3),(12.6,1.12),(13.4,1.),(18.4,1.),(22.9,.92)); fx=antara(t,(4.,700),(5.6,520),(8.6,520),(9.6,1050),(11.2,1050),(12.4,1380),(12.9,1380),(13.6,960)); fy=antara(t,(4.,600),(5.6,760),(8.6,760),(9.6,680),(12.4,640),(13.6,560)); gg=[goncang(t,q+.12,7,.25) for q in T0]; L.isi('#FFF9E8')
    with L.kamera(z,fx,fy,sum(q[0] for q in gg),sum(q[1] for q in gg)):
        L.tempel(KERTAS('#FFF9E8','kertas_kanvas'),960,560,1.35); dk=ss(12.8,17.,t); L.garis([(-400,905),(300,898),(960,908),(1700,900),(2500,906)],13); [L.garis([(x,905+(x*7)%60+20),(x+50,905+(x*7)%60+20)],6,'#8C7B5C') for x in range(-200,2300,130)]
        for i in range(24): x=60+i*80; L.garis([(x,900),(x+6,850),(x+26,835)],7,'#C09A3A'); L.bulat(x+30,838,8,16,'#EBC25A',4,rot=.5)
        L.tempel(KABUT(128,'#D8281F'),960,1080,10,0,.22*dk*(1+.2*sin(t*5)),sy=.5)
        rumahk(L,1560,890,1.25); karung(L,360,985,.60)
        def psg(n,al=1.):
            u=(t-T0[n])/.34; Bs,Tj,lk,ar=KT_[n]; tangan_merah(L,Bs,Tj,min(1,lewat(u,.7)) if u>0 else 0,1.12,lk,ss(.24,.46,t-T0[n]),t,'#7A1712',al,ar)
            if 0<t-T0[n]<.8: debu(L,Bs[0]+(Tj[0]-Bs[0])*.3,960,t-T0[n],.5,6,n,'#CDB48A',200,.7)
        psg(6); psg(2); psg(3)
        def cangkul(L,A_,B_): L.garis([(B_[0]+10,B_[1]-330),(B_[0]-6,B_[1]+330)],32,HITAM,halus=False); L.garis([(B_[0]+10,B_[1]-330),(B_[0]-6,B_[1]+330)],14,'#9A6238',halus=False); L.garis([(B_[0]-10,B_[1]-330),(B_[0]+130,B_[1]-320),(B_[0]+150,B_[1]-250),(B_[0]-6,B_[1]-286)],13,HITAM,tutup=True,isi='#9AA3A8',halus=False)
        K['mt'].gambar(L,900,1000,.62,t,'biasa',(-215,1050),(330,960),pegang=cangkul,bayang=False)
        for n in(0,1,4,5): psg(n)
    if t>16.:
        L.tempel(teks('7',300,'#D8281F'),1650,230,lewat((t-T0[6]-.35)/.3) if t>T0[6]+.35 else 0,.05,byg=(12,16,.3))
# ---- seluruh desa dari atas
RM=[(300,330),(560,250),(830,200),(1130,215),(1420,270),(1650,360),(250,560),(1700,600),(420,800),(1500,820),(690,900),(1230,905)]; PU=(960,610)
def _jalur(i): x,y=RM[i]; d=np.array(PU)-np.array((x,y)); n=np.array([-d[1],d[0]]); m=(-1)**i; return [(x,y+20),tuple(np.array((x,y))+d*.35+n*.13*m),tuple(np.array((x,y))+d*.7-n*.06*m),PU]
JL=Nyala([[_jalur(i),15,'#D8281F',T[7][0]+.05+i*.10,T[7][0]+1.45+i*.05] for i in range(12)])
def s_c(t):
    """Semeru mundur, melukis seluruh desa"""
    L.isi('#FFF9E8'); z=antara(t,(22.9,1.75),(25.6,1.02),(28.4,1.0),(31.2,1.04),(32.3,2.6),(36.,2.85)); fy=antara(t,(22.9,560),(31.2,540),(32.3,625)); g=goncang(t,33.25,20,.5)
    with L.kamera(z,960,fy,*g):
        L.tempel(KERTAS('#FFF9E8','kertas_kanvas'),960,560,1.15); 
        for i in range(5): L.garis([(q,150+i*190+36*sin(q/260.+i*1.7)) for q in range(-100,2100,150)],5,'#D9C48E')
        a=T[6][0]-.1
        L.c.save(); L.tempel(GUDANG(False),960,740,.21*lewat((t-24.0)/.5) if t>24.0 else 0,byg=(14,20,.3)); L.c.restore()
        for i,(x,y) in enumerate(RM):
            u=t-23.2-i*.17
            if u>0:
                rumahk(L,x,y+60,.62*lewat(u/.35)); v=t-a-i*.10
                if v>0: s_=-1 if x<960 else 1; L.bulat(x+s_*118,y+188,44*min(1,v*6),14*min(1,v*6),'#3A0E0B'); tangan_merah(L,(x+s_*120,y+190),(x+s_*46,y-10),min(1,lewat(v/.3,.7)),.50,-.12*s_,ss(.2,.4,v),t,'#7A1712',1.,-pi/2-.5*s_)
        JL.gambar(L,t)
        if t>28.7: L.tempel(GUDANG(False),960,740,.21); L.tempel(KABUT(128,'#D8281F'),960,650,2.6,0,.35*ss(29.4,30.4,t)*(1+.25*sin(t*6)))
        cap_jatuh(L,960,594,t-33.25,.150,-.06,'#F2F5F7')
    if 23.<t<26.: x,y=(1500+130*sin(t*7),520+190*cos(t*4.4)); from_=lambda:0; pegang_(L,x,y)
def pegang_(L,x,y,k=.62,rot=-.9):
    L.tempel(PENSIL(),x,y,k,rot+pi,byg=(16,24,.32)); c,s=cos(rot),sin(rot); px,py=x+c*640*k,y+s*640*k; p=[(px,py),(px+230*k,py+300*k),(px+640*k,py+980*k),(px+900*k,py+1500*k)]; L.garis(p,150*k+30,HITAM); L.garis(p,150*k-2,'#F3C585'); L.bulat(px,py,118*k,108*k,'#F3C585',17); [L.garis([(px-52*k+i*44*k,py-62*k),(px-22*k+i*44*k,py-8*k)],11*k+4) for i in(-1,0,1)]
def s_wajah(t):
    """Pak Mitro nggak melihat, Semeru melihat"""
    u=t-18.55; L.isi('#5A2A30')
    with L.kamera(1.+.03*u,960,540): L.tempel(KABUT(128,'#D8281F'),350,900,9,0,.55); K['sm'].gambar(L,960,1900+18*(1-lewat(u/.25)),1.36,t,'lebar',pensil=False,bayang=False,angin=.7)
BAB=[(0,s_a),(3.5,s_b),(18.55 if 0 else 99,s_wajah),(20.6,s_c)]; BAB=[(0,s_a),(4.0,s_b),(22.9,s_c)]
def gambar(t):
    i=max(k for k,(a,_) in enumerate(BAB) if t>=a); BAB[i][1](t)
    if i and t-BAB[i][0]<.28:
        if i not in B: BAB[i-1][1](BAB[i][0]-.001); L.s.flush(); B[i]=didih(L.a.copy(),t); BAB[i][1](t)
        sobek(L,B[i],(t-BAB[i][0]+.02)/.28)
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a07'); lembar_foto('a07',X)
    else: rekam(gambar,'a07',DUR,int(sys.argv[2]),int(sys.argv[3]))
