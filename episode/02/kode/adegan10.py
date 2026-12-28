"""Adegan 10, "Empat puluh tiga ribu": Semeru yakin nggak punya utang."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from gudang3d import *
DUR=23.6; T=waktu(10); L=Layar(); K=semua(SEN)
def mitro(L,t): retak(L,790,985,1,1.25,11,4,gepeng=.25); rebah(L,K['mt'],500,985,.54,t,'nangis',1.,1); L.tempel(teks('11.000.000',190,'#F4F1E8','#3C444B'),690,850,.66,-.02,byg=(14,20,.45))
def bukukecil(L,x,y,k,buka,t):
    c=L.c; c.save(); c.translate(x,y); c.scale(k,k); L.garis([(-160,-110),(160,-110),(160,110),(-160,110)],14,HITAM,tutup=True,isi='#6E2A22',halus=False)
    if buka>0: L.garis([(-150,-100),(0,-108),(0,104),(-150,100)],9,HITAM,tutup=True,isi='#FFF7E2',halus=False); L.garis([(0,-108),(150,-100),(150,100),(0,104)],9,HITAM,tutup=True,isi='#FFF7E2',halus=False); [L.garis([(s_*30+(0 if s_>0 else -90),-60+i*34),(s_*30+90+(0 if s_>0 else -90),-60+i*34)],6,'#8A7A60') for s_ in(-1,1) for i in range(4)]
    else: L.tempel(CAPT('#E9C96A'),0,0,.36)
    c.restore()
def gambar(t):
    jt=t-13.25; g=[goncang(t,13.25,36,.55),goncang(t,17.0,7,.3)]; dx,dy=sum(q[0] for q in g),sum(q[1] for q in g)
    z=antara(t,(0,1.05),(2.6,1.25),(5.6,1.32),(6.2,1.0),(7.2,1.36),(11.2,1.42),(11.6,1.0),(12.2,1.42),(13.0,1.45),(13.2,1.08),(15.2,1.22),(17.4,1.30),(18.0,1.42),(20.2,1.5),(20.9,1.0),(23.6,1.05))
    fx=antara(t,(0,900),(2.6,560),(5.6,560),(6.2,960),(7.2,1420),(11.2,1420),(11.6,960),(12.2,470),(13.0,470),(13.2,760),(15.2,560),(17.4,540),(18.0,1420),(20.2,1430),(20.9,960)); fy=antara(t,(0,560),(2.6,640),(5.6,640),(6.2,540),(7.2,560),(11.2,560),(11.6,540),(12.2,560),(13.0,540),(13.2,560),(15.2,690),(17.4,700),(18.0,520),(20.2,500),(20.9,540))
    p=Pentas(L,z,fx,fy,dx,dy)
    with p.latar(): gudang_depan(L,t,.12,karung_isi(6),batu_isi(3))
    with p.depan():
        if not .9<t<6.: mitro(L,t)
        elif t<6.: L.c.save(); mitro(L,t); L.c.restore()
        # Juragan
        bk=ss(7.3,7.8,t)*(1-ss(18.,18.4,t)); js=ss(11.45,11.75,t)*(1-ss(13.6,14.2,t)); jk=11.95; rt='biasa' if t<6.4 else 'gigi' if t<8.6 else 'biasa' if t<11.4 else 'gigi' if t<13.2 else 'tawa' if t<17.8 else ('gigi' if int(t*5)%2 and t<22.4 else 'biasa')
        def peg(L,a,b): 
            if bk>.3: bukukecil(L,a[0]-20,a[1]-60,1.15*bk,1 if t>8.3 else 0,t)
        K['jr'].gambar(L,1470,1030,.62,t,rt,(lerp(-330,-250,bk),lerp(1000,870,bk)),(lerp(300,330,js),lerp(1000,560,js)+24*math.exp(-max(0,t-jk)*9)*(t>jk)),pegang=None,depan=peg,tekuk=(70,70),kepala=(-10*bk,8*bk,-.04*bk)); u=t-jk
        if 0<u<.5: X,Y=1470+330*.62,1030-(1426-560)*.62; [L.garis([(X+cos(a)*(50+160*u),Y-20+sin(a)*(50+160*u)),(X+cos(a)*(90+260*u),Y-20+sin(a)*(90+260*u))],10,'#FFE9A8',1-u*2) for a in np.linspace(0,2*pi,10,endpoint=False)]
        # Semeru
        xs=antara(t,(0,270),(1.4,400)); lk=(t*1.7)%1 if t<1.4 else None; sb=ss(2.4,2.9,t)*(1-ss(6.,6.6,t))
        if jt<0:
            tg=ss(2.6,3.2,t)*(1-ss(6.,6.6,t)); K['sm'].gambar(L,xs,1035,.52,t,'biasa' if t<11.95 else 'lebar',langkah=lk,angin=.7+1.6*sb,jubah=sb,kiri=(lerp(-250,-395,tg),lerp(1020,520,tg)) if tg>.02 else None,kepala=(0,0,-.05*ss(12.0,12.4,t)))
        else:
            tr=2.2*sin(t*46)*math.exp(-max(0,jt-3.4)*1.2)*(jt>.3); a=ss(0,.12,jt); retak(L,xs+10,1012,jt,1.15,12,8,gepeng=.26); K['sm'].gambar(L,xs+tr,1035+(1462-1196)*.52*a,.52,t,'lebar' if jt<.5 else 'biasa',kaki=a<.5,gepeng=1-.12*a+.05*math.exp(-jt*8)*sin(jt*40),pensil=True,angin=.4,bayang=False,kepala=(0,26*a,.05*a),kiri=(-330,1130),kanan=(330,1140),tekuk=(30,30))
            keringat(L,xs,700,t,14.3,.8,2,230); L.tempel(teks('43.000',210,'#F4F1E8','#3C444B'),xs+tr*.6,lerp(-700,362,1),.92,-.02+.004*sin(t*46),byg=(14,20,.45)) if jt>=0 else None; debu(L,xs,1020,jt,.8,10,7,'#C9A982',620,1.)
        if -.24<jt<0: angka(L,'43.000',xs,362,jt,.92,-700,uk=210)
        if 4.0<t<11.3: q=min(lewat((t-4.1)/.3) if t>4.1 else 0,1.3 if t<6.0 else lin(6.3,6.1,t)); L.tempel(teks('UTANG: 0',92),xs+375,400,q,-.03+.01*sin(t*2),byg=(8,12,.35)) if q>.01 else None
    if 9.0<t<11.35: q=min(lewat((t-9.55)/.3) if t>9.55 else 0,lin(11.35,11.15,t)); L.tempel(teks('SEMERU  43.000',150,kertas='#FFF7E2'),560,330,q,-.04,byg=(14,18,.4))
    bunyi_(L,'brak',1330,215,jt,1.0,.06,1.0)
    if 0<jt<.09: L.tabir('#FFFFFF',.55)
    L.tabir('#0B0A14',.18*ss(20.4,23.4,t)); L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a10',False); lembar_foto('a10',X)
    else: rekam(gambar,'a10',DUR,int(sys.argv[2]),int(sys.argv[3]),boil=False)
