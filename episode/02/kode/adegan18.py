"""Sisipan adegan 15: pukulan Juragan sudah nggak berat, tapi satu orang nggak cukup."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from adegan15 import *
T18=waktu(18); DUR=20.3; TP=(2.55,6.35,7.05,7.75)
def jr_(k,rt,t): return jr_piring(k,rt,0,t)
def s_tangkis(t):
    i=max([j for j,q in enumerate(TP) if t>=q-.45] or [0]); u=t-TP[i]; g=goncang(t,TP[i],14,.25); z=antara(t,(0,1.0),(1.6,1.16),(5.5,1.16),(6.2,1.22),(8.9,1.28)); p=Pentas(L,z,antara(t,(0,1040),(1.6,960)),antara(t,(0,560),(1.6,560)),*g,par=.9)
    sd=.27+.01*sin(t*4); ds=(1,-1,1,-1)[i]; q=1-abs(lin(-.42,0,u)-0) if u<0 else 0
    with p.latar(): gudang_depan(L,t,sd,isi_padi(12,1.),jr_piring(.50,'gigi' if t<8. else 'kaget',0,t),al=.3,emas=1.,orang=True)
    with p.depan():
        a=ss(1.6,2.35,t); sr=ds*ss(-.25,-.02,u) if t>2.1 else 0; kn=(lerp(260,300,a),lerp(1020,330,a)); goy=9*math.exp(-max(0,u)*10)*sin(u*70)*(u>0)
        kx=(1700,220,1700,220)[i]; hx_=960+ds*300; pj=lin(-.45,0,u) if u<0 else 1-.55*ss(.12,.42,u); fx_,fy_=lerp(960+ds*1500,hx_,pj),lerp(-300,560,pj)
        if t>TP[0]-.45: tinju(L,fx_,fy_,.92,-.5 if ds>0 else pi+.5,2200)
        KE['sm'].gambar(L,960+goy*.4,1050,.56,t,'biasa',angin=1.6,pensil=a<.3,kanan=(300,560) if a>=.3 and ds>0 else None,kiri=(-300,560) if a>=.3 and ds<0 else None,pegang=(lambda L,A_,B_:L.tempel(PENSIL(EMAS),*(B_ if B_ else A_),.86,(-pi/2+.16*ds)+pi*0,j=(1574*.40,75))) if a>=.3 else None)
        for j,b in enumerate(TP):
            v=t-b
            if 0<v<.5: X=960+(1,-1,1,-1)[j]*235; bintang(L,X,560,v,.26); L.bulat(X,560,60+620*v,None,None,14*(1-v*2),'#FFF3D0',1-v*2)
    for j,b in enumerate(TP): bunyi_(L,'trang',(1500,420,1500,420)[j],(300,300,820,820)[j],t-b,.72,(-.08,.08,.06,-.06)[j],.62)
    cepat(L,t,960,520,34,560,.35*(5.8<t<8.3 or 1.9<t<3.0),'#FFF3D0')
    for j,s_ in enumerate(('SEKALI','DUA KALI','TIGA KALI')):
        v=t-TP[j+1]
        if 0<v<.62: L.tempel(teks(s_,110,'#FFF7E2',None,18),960,92,lewat(v/.16)*(1-ss(.45,.62,v)),-.04)
def s_ringan(t):
    """43.000 sudah hilang: nggak ada yang bisa ditimbang"""
    u=t-9.1; p=Pentas(L,1.24+.02*u,960,600,par=.9); 
    with p.latar(): gudang_depan(L,t,.27,isi_padi(12,1.),jr_piring(.50,'kaget',0,t),al=.3,emas=1.,orang=True)
    with p.depan():
        KE['sm'].gambar(L,960,1060,.58,t,'biasa' if t<12.9 else 'biasa',angin=1.2,pensil=True); kret(L,640,1060,.26,t,'senang','sorak',lompat=70*abs(sin(t*6.4)))
        if t>11.9: L.tempel(teks('UTANG: 0',120,kertas='#FFC928'),545,340,lewat((t-12.2)/.3) if t>12.2 else 0,.04+.01*sin(t*3),byg=(10,14,.4))
def s_dorong(t):
    """satu orang nggak cukup"""
    t-=1.85; a=ss(13.4,13.9,t); gt=2.4*sin(t*47)*(t>13.9); sd=.27-.035*ss(13.9,14.6,t)*(1-ss(15.6,16.0,t)); p=Pentas(L,antara(t,(12.75,1.05),(14.2,1.30),(15.6,1.34),(16.4,1.0)),antara(t,(12.75,900),(14.2,640),(15.6,640),(16.4,960)),antara(t,(12.75,560),(14.2,600),(16.4,540)),par=.95)
    with p.latar(): gudang_depan(L,t,sd,isi_padi(12,1.),jr_piring(.50,'tawa' if t>15.7 else 'gigi',0,t),al=.3,emas=1.,orang=True)
    with p.depan():
        x=antara(t,(12.75,900),(13.5,560)); lk=(t*2.2)%1 if t<13.5 else None; KE['sm'].gambar(L,x+gt,1050-20*a*0,.50,t,'biasa' if t<13.8 else 'meringis' if t<15.8 else 'sedih',langkah=lk,angin=.8,kiri=(lerp(-250,-215,a),lerp(1000,-30,a)) if a>.05 and t<15.9 else None,kanan=(lerp(250,330,a),lerp(1000,-30,a)) if a>.05 and t<15.9 else None,kepala=(0,0,.03*a)); keringat(L,x,700,t,14.1,.8,2,230) if t<16 else None
def gambar(t):
    (s_tangkis if t<9.1 else s_ringan if t<14.6 else s_dorong)(t); L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a18',False); lembar_foto('a18',X)
    else: rekam(gambar,'a18',DUR,int(sys.argv[2]),int(sys.argv[3]),boil=False)
