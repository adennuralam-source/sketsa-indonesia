"""Adegan 9, "Ilmu Timbang": gudang Juragan, dan sebelas juta yang jatuh."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from gudang3d import *
DUR=31.2; T=waktu(9); L=Layar(); K=semua(SEN); TR=Gbr(A+'benda/truk.png',j=(832,930)).warnai((.62,.52,.60),(1.,.6,.3),.4)
def s_luar(t):
    z=1.02+.030*t; L.isi('#30303F')
    with L.kamera(z,max(940-6*t,W/2/z+1),min(560,H-H/2/z-1)):
        L.tempel(BG('luar','l',terang=1.02,mekar=.25),W/2,H/2); x=lerp(-160,700,ss(0,4.4,t)); L.bulat(x,1012,190,10,'#120A08',al=.35); L.tempel(TR,x,1016+2*sin(t*31)*(t<4.2),.27); K['sm'].gambar(L,x+107,860+76+2*sin(t*31)*(t<4.2),.083,t,bayang=False,kaki=False,angin=1.5)
    motes(L,t,30,.4)
    if t>.5: L.tempel(teks('16.50',150),1640,190,lewat((t-.6)/.3) if t>.6 else 0,.04,byg=(10,14,.4))
def s_dalam(t):
    sd=antara(t,(17.6,.17),(18.1,.10),(18.6,.12)); tr=antara(t,(8.2,-900),(9.5,0)) if t<9.6 else 0; g=[goncang(t,q,k_,.45) for q,k_ in((9.45,12),(26.25,34),(22.42,5))]; dx,dy=sum(q[0] for q in g),sum(q[1] for q in g)
    z=antara(t,(6.1,1.18),(8.2,1.02),(8.9,1.),(9.9,1.42),(12.2,1.48),(12.7,1.05),(15.2,1.05),(16.,1.12),(19.9,1.12),(20.7,1.34),(22.6,1.4),(23.3,1.02),(28.0,1.05),(28.6,1.55),(31.2,1.66))
    fx=antara(t,(6.1,960),(8.9,960),(9.9,1330),(12.2,1330),(12.7,960),(15.2,960),(16.,800),(19.9,820),(20.7,1360),(22.6,1360),(23.3,960),(28.,940),(28.6,660),(31.2,640)); fy=antara(t,(8.9,540),(9.9,560),(12.2,560),(12.7,540),(19.9,540),(20.7,520),(22.6,520),(23.3,540),(28.,560),(28.6,800),(31.2,810))
    p=Pentas(L,z,fx,fy,dx,dy)
    lempar=lin(16.6,17.6,t)
    with p.latar(): gudang_depan(L,t,sd,karung_isi(5 if t<17.6 else 6),batu_isi(3),tr,t>8.2)
    with p.depan():
        jt=t-26.22; rb=ss(0,.13,jt)
        K['sm'].gambar(L,300,1035,.46,t,'biasa' if t<26.2 else 'lebar',angin=.6)
        xm=antara(t,(6.1,640),(15.2,640),(16.2,560),(18.2,560),(19.4,660))
        lk=(t*1.8)%1 if 15.2<t<16.2 or 18.2<t<19.4 else None
        if rb<=0:
            an=ss(16.0,16.5,t)*(1-ss(16.65,16.8,t)); K['mt'].gambar(L,xm,1030,.46,t,'sedih' if t<19. else 'takut' if t>19. else 'sedih',(lerp(-215,-130,an),lerp(1050,560,an)),(lerp(215,130,an),lerp(1050,560,an)),langkah=lk,pegang=(lambda L,a,b:L.tempel(KRS(),0,-1010+(1-an)*560,.62)) if 15.0<t<16.65 else None)
            if 16.65<=t<17.62: u=lin(16.65,17.62,t); L.tempel(KRS(),lerp(xm,590,u),lerp(620,640,u)-330*sin(pi*u),lerp(.30,.22,u),u*5)
        else: retak(L,xm+230,985,jt-.02,1.25,11,4,gepeng=.25); rebah(L,K['mt'],xm-60,985,.54,t,'nangis',rb,1)
        if t>8.8:
            x=antara(t,(8.8,2300),(10.0,1470)); lk=(t*1.5)%1 if t<10. else None; js=ss(20.6,21.3,t); jk=22.36; kn=(lerp(300,330,js),lerp(1000,560,js)+26*math.exp(-max(0,t-jk)*9)*(t>jk)); rt='biasa' if t<18.5 else 'tawa' if t<20.2 else 'biasa' if t<22.4 else 'gigi' if t<26.2 else 'tawa'
            if 12.7<t<15.: rt='gigi'
            K['jr'].gambar(L,x,1030,.62,t,rt,(-330,1000),kn,langkah=lk,tekuk=(70,70)); u=t-jk
            if 0<u<.5: X,Y=x+330*.62,1030-(1426-560)*.62; [L.garis([(X+cos(a)*(50+160*u),Y-20+sin(a)*(50+160*u)),(X+cos(a)*(90+260*u),Y-20+sin(a)*(90+260*u))],10,'#FFE9A8',1-u*2) for a in np.linspace(0,2*pi,10,endpoint=False)]
        if jt>-.3: angka(L,'11.000.000',xm+130,850,jt,.66,-700,uk=190); debu(L,xm+230,1010,jt,.85,10,5,'#C9A982',760,1.0)
    if t>9.9: kartu(L,'JURAGAN TIMBANG','ilmu timbang',560,300,min(t-10.0,(12.35-t)*3),1.1) if t<12.4 else None
    if 12.6<t<15.35:                                                                        # aturan ilmunya, satu gambar
        q=min(lewat((t-12.75)/.3),lin(15.35,15.15,t)) if t>12.75 else 0; L.tabir('#0E0B10',.42*lin(0,.3,t-12.6)*lin(15.35,15.1,t)); L.tempel(teks('UTANG',190,kertas='#FFC928'),520,470,q,-.04,byg=(14,18,.4)); q2=min(lewat((t-13.55)/.3),lin(15.35,15.15,t)) if t>13.55 else 0; L.tempel(teks('=',260,'#FFF7E2',None,16),960,470,q2); L.tempel(teks('BEBAN',190,'#F4F1E8','#3C444B'),1400,470+(10*math.exp(-(t-13.75)*8)*sin(t*60) if t>13.75 else 0),q2,.04,byg=(14,18,.4)); L.tempel(BATU('10'),1400,330,1.9*q2)
    if 18.75<t<20.4: q=lin(18.68,18.85,t); L.tempel(teks('KURANG',170,'#F4F1E8','#3C444B'),620,230,(1+1.1*(1-q)**2)*lin(20.4,20.2,t),-.05,q,byg=(12,18,.4))
    bunyi_(L,'brak',900,250,jt,1.1,-.08,1.0)
    if 0<jt<.09: L.tabir('#FFFFFF',.55)
def gambar(t):
    s_luar(t) if t<6.1 else s_dalam(t)
    if t<.14: L.tabir('#FFFFFF',.5*(1-t/.14))
    if 6.1<=t<6.22: L.tabir('#FFFFFF',.45*(1-(t-6.1)/.12))
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a09',False); lembar_foto('a09',X)
    else: rekam(gambar,'a09',DUR,int(sys.argv[2]),int(sys.argv[3]),boil=False)
