"""Keluarga Semeru berdiri di tepi danau, klip 1 episode 1."""
import pose; from pose import *
K1={}
def k1(f): K1[f.__name__]=dict(kotak=(-250,-160,1650,1650) if 'belakang' in f.__name__ else (-150,40,1500,1500),fn=f); return f
def _boy(mata,alis,ml,geser=0,turun=0,tangan=0):
    k=LANGSAT; q=[[(480,815),(392,900),(400,1000)],[(720,815),(808,900),(800,1000)]]
    if tangan: q=[[(480,815),(404,920),(520,985)],[(720,815),(796,920),(680,985)]]
    l,h=tg(q[0],BJ,k,74,1); r,h2=tg(q[1],BJ,k,74,1); b=buku(600,945,-4,.9,1) if tangan else ''
    return kaki(k,SD,.85,1230)+sk_badan()+b+l+r+sk_kepala(mata,alis,ml,geser,turun)
@k1
def bo_senang(): return _boy('biasa','galak','senyum',0,0,1)
@k1
def bo_kaget(): return _boy('lebar','naik','takut',-20,0,1)
@k1
def bo_sedih(): return _boy('biasa','sedih','datar',0,16,1)
@k1
def bo_merem(): return _boy('rapat','sedih','datar',0,16,1)
def _adik(a,mata='biasa'):
    k=LANGSAT; l,h=tg([(486,830),(380,790),(330+a,680)],KN,k,70,1); r,h2=tg([(714,830),(800,910),(790,1010)],KN,k,70,1)
    s=lintang(); return s,l,r
@k1
def ad_diam(): return lintang()
@k1
def ib_diam(): return ibu()
@k1
def bp_diam(): return bapak()
@k1
def kr_diam(): return karso() if 'karso' in globals() else ''
import semeru19 as S19
@k1
def sm_kepala_belakang(): return S19.kp_blk()
@k1
def bo_tutup(): return _boy('tutup','sedih','datar',0,16,1)
@k1
def bo_kedip(): return _boy('tutup','galak','senyum',0,0,1)
def _ibu(m):
    k=LANGSAT; d,p=pola('kawung','#8A5A34','#F0D9A8'); o=d+E(600,360,120,96,HIT)+kaki(k,'#C98A4B')+rok(p,.98,1000,1330,.9)+badan('#3FA66A',.95,1090,.92)+bukaan('#F6EAD2',.95,1085,30)+lipat('M500 900 Q486 1000 492 1070','M700 900 Q714 1000 708 1070')
    l,_=lengan(-1,'depan','#3FA66A',k); r,_=lengan(1,'depan','#3FA66A',k); return o+l+r+ib_kepala(m,'senyum')
@k1
def ib_kedip(): return _ibu('tutup')
@k1
def ad_tawa(): return lt_tawa()
