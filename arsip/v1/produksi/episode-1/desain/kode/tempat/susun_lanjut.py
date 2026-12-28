"""Susun tempat adegan 14, 17, 18, 19 dengan langit, kabut, dan tokoh. Pakai: python3 susun_lanjut.py <nama> ..."""
import susun as S; from susun import *
MLM=('#0A0F22','#161F38','#2A3350','#4A5068')
def debu_naik(b,x0,lb,warna,ku,seed=9,y1=.9):   # debu mengepul dari celah
    n=fbm(b.H,b.W,.16*b.W,.20*b.H,6,seed); k=np.exp(-((b.X-x0-(b.Y-.5)*.02)/lb)**2)*ss(.02,.35,b.Y)*(1-ss(y1-.25,y1,b.Y))*ss(.36,.80,n)*ku; b.I=b.I*(1-k[...,None])+A(*warna)*k[...,None]; return b
def lereng_belah(kosong=0):
    b=Bingkai('lereng_belah').langit(MLM,.30,None,op=.7,gel=(.07,.08,.13),trg=(.26,.27,.34),bintang=.6).kabut(15,62,(.34,.34,.40),.88,.30).gabung().kam((-.35,0,4.3),-13,56,0)
    debu_naik(b,.50,.17,(.62,.55,.50),.62)
    if not kosong: b.tokoh('md_tusuk',4.3,14.2,1.75,2.55,-1,(1.,.86,.60),(.92,.88,.90),.7,bayang=.45,tutup=3); b.tokoh('sm_pental',.15,9.6,-.15,2.35,1,(1.,.86,.60),(.90,.88,.95),.7,bayang=0,depan=1,putar=-14)
    b.titik(110,(.80,.72,.62),6,(1.,3.2)); b.akhir('lereng_belah'+'_kosong'*kosong,vg=.38,cerah=1.12)
def dinding_akar(kosong=0):
    b=Bingkai('dinding_akar').langit(('#000000','#000000'),1.,None,op=0).kabut(9,30,(.08,.10,.18),.4).gabung().kam((0,-1.3,1.55),2,54,0)
    b.sinar(.02,.42,.05,(.55,.68,1.),.16,.30,4)
    if not kosong: b.tokoh('sm_raba',-.80,2.7,.36,1.52,-1,(1.,.72,.42),(.80,.80,.92),.5,bayang=.5,depan=1)
    b.titik(80,(.62,.70,.88),7,(1.,2.6)); b.akhir('dinding_akar'+'_kosong'*kosong,vg=.44,cerah=1.32)
def hutan_tumbuh(kosong=0):
    b=Bingkai('hutan_tumbuh').langit(('#35508F','#7F86B8','#F0A58E','#FFD08A'),.30,(.80,.24),(.45,.28,.08),op=.7,gel=(.52,.46,.62),trg=(1.10,.74,.58)).kabut(70,330,(1.,.74,.62),.70,.34).gabung().kam((0,-6,33),-13.5,58,0)
    b.sinar(.35,1.1,.05,(1.,.74,.42),.20,-.45,5)
    if not kosong: b.tokoh('sm_lompat',-4.6,30,28.6,5.4,-1,(1.,.66,.30),(1.,.93,.88),.8,bayang=0,depan=1); b.tokoh('md_udara',5.2,31,28.8,6.1,-1,(1.,.66,.30),(1.,.92,.86),.8,bayang=0,depan=1)
    b.titik(120,(1.,.82,.36),5,(1.2,3.6)); b.akhir('hutan_tumbuh'+'_kosong'*kosong,vg=.26,cerah=1.05)
if __name__=='__main__':
    for n in(sys.argv[1:] or 'lereng_belah dinding_akar hutan_tumbuh'.split()): globals()[n](0); globals()[n](1)
