"""Siapkan tempat adegan 3: gabungkan langit, gunung, kabut, lalu belah jadi lapisan. Pakai: KODE=... python3 siapkan3.py [teras pintu lantai balai]
Butuh kode/tempat/a3/ (teras, pintu, lantai dari tempat3.py) dan kode/tempat/a2/ (balai dari adegan 2)"""
import os,sys; KODE=os.path.abspath(os.environ['KODE']); SINI=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[KODE+'/adegan',KODE+'/tempat']; os.makedirs(SINI+'/lapisan',exist_ok=True); os.chdir(SINI+'/lapisan')
import numpy as np,cv2,panggung as g; from susun import Bingkai,A
SORE=('#3B3F86','#7E5A9C','#D77A7C','#FF9A58','#FFD47E')
def simpan(n,b,batas,p,naik,geser,goyang=1.,warna=(1,1,1)):
    buruk=b.z<1.2; b.z=np.where(buruk,cv2.dilate(np.where(buruk,0,b.z).astype(np.float32),np.ones((5,5),np.uint8)),b.z).astype(np.float32); b.z=np.where(b.z<1.2,1e5,b.z).astype(np.float32)
    I=b.I*A(*warna); L=g.belah(np.clip(I,0,1),b.z,batas,goyang); np.savez(n+'.npz',n=len(L),p=np.array(p,float),naik=naik,geser=geser,**{f'{k}{i}':v for i,l in enumerate(L) for k,v in zip('cqg',l)}); cv2.imwrite('lihat_'+n+'.jpg',cv2.resize((np.clip(I,0,1)[...,::-1]*255).astype(np.uint8),None,fx=.5,fy=.5)); print(n,len(L),b.W,b.H,flush=True)
def buka(n,d): os.environ['SUMBER']=KODE+'/tempat/'+d; return Bingkai(n)
def teras(): simpan('teras',buka('teras','a3').langit(SORE,.62,(.95,.30),(.46,.26,.06),op=.5).kabut(24,170,(1.,.62,.42),.60).gabung(),(11.,4.0),(-.45,3.6,1.38),0,0)
def pintu(): simpan('pintu',buka('pintu','a3').langit(SORE,.62,None,op=0).gabung(),(4.95,),(-1.95,4.6,1.45),0,0,0.)
def balai(): simpan('balai',buka('balai','a2').langit(SORE,.5,None,op=0).kabut(13,110,(1.,.62,.42),.62).gabung(),(20,8.2,4.2),(4.35,4.1,1.62),-5,0)
def lantai(): b=buka('lantai','a3'); cv2.imwrite('lantai.png',(np.clip(b.rgb+(1-b.a)*.2,0,1)[...,::-1]*255+.5).astype(np.uint8)); print('lantai')
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['teras','pintu','balai','lantai'])]
