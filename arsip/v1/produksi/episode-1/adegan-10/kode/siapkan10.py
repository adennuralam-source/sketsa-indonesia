"""Siapkan tempat adegan 10: langit senja di jendela dan pintu, lalu belah jadi lapisan. Pakai: KODE=... [SUMBER=folder hasil tempat10.py] python3 siapkan10.py [lebar meja depan]"""
import os,sys; KODE=os.path.abspath(os.environ['KODE']); SINI=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('SUMBER',KODE+'/tempat/a10'); sys.path[:0]=[KODE+'/adegan',KODE+'/tempat']; os.makedirs(SINI+'/lapisan',exist_ok=True); os.chdir(SINI+'/lapisan')
import numpy as np,cv2,panggung as g; from susun import Bingkai,A,ss
SENJA=('#262C68','#5C4896','#BE6296','#F68668','#FFC878'); f32=np.float32
def belah(I,z,batas,p):   # sama dengan panggung.belah, tapi lantai ikut sampai ke lapisan di belakangnya, jadi nggak ada celah di batas lapisan
    h,w=z.shape; at=(h/2-np.arange(h,dtype=f32)[:,None])/g.FL*z; T=(p[2]+at<.05)&(z<60); z=cv2.erode(z,np.ones((3,3),np.uint8)); b=[1e9]+list(batas)+[0]; o=[]
    for i in range(len(b)-1):
        a_,bw=b[i],b[i+1]; dekat=T&(z>=bw*.60); sah=((z>=bw)|dekat).astype(f32); ada=(z<a_).astype(f32) if i else np.ones_like(z)
        if bw>0: sah=cv2.erode(sah,np.ones((3,3),np.uint8))
        c=np.dstack([I*ada[...,None],ada]); q=1/np.clip(z,.3,60)
        if bw>0: c=g.isi(c,sah)
        q=g.isi(q,(((z>=bw)|dekat)&(z<a_)).astype(f32))
        if i:
            a=cv2.GaussianBlur(c[...,3],(0,0),.6); a=np.clip((a-.12)/.80,0,1)*(c[...,3]>.02); lb=np.where(T,np.clip((a_/np.maximum(z,.3)-1)/.10,0,1),1).astype(f32); a=a*cv2.GaussianBlur(lb,(0,0),2); r=a/np.maximum(c[...,3],.02); c=np.dstack([c[...,:3]*r[...,None],a])
        o.append((np.clip(c*255+.5,0,255).astype(np.uint8),cv2.resize(q.squeeze().astype(f32),(w//2,h//2),interpolation=cv2.INTER_AREA),np.zeros((h//2,w//2),f32)))
    return o
def panci(b,p):   # pinggiran dan gagang dua penggorengan yang tergantung, supaya nggak kelihatan seperti bola
    for x,h,r in((-2.62,.34,.15),(-2.18,.26,.12)):
        d=6.2-p[1]; k=g.FL/d; u,v,R=b.W/2+k*(x-p[0]),b.H/2-k*(2.62-h-r-p[2]),r*k
        def cap(m,w,al): m=cv2.GaussianBlur(m,(0,0),.8)[...,None]*al; b.I=b.I*(1-m)+A(*w)*m
        M=lambda:np.zeros((b.H,b.W),f32); c=lambda q:tuple(int(round(z*16)) for z in q)
        m=M(); cv2.line(m,c((u,v-R)),c((u,v-R-h*k*.86)),1.,max(3,int(.040*k)),cv2.LINE_AA,4); cap(m,(.20,.11,.06),1.)   # gagang
        m=M(); cv2.circle(m,c((u,v)),int(R*.80*16),1.,-1,cv2.LINE_AA,4); cap(m,(.10,.09,.09),.38)
        m=M(); cv2.circle(m,c((u,v)),int(R*.80*16),1.,max(2,int(.012*k)),cv2.LINE_AA,4); cv2.circle(m,c((u,v)),int(R*.99*16),1.,max(2,int(.014*k)),cv2.LINE_AA,4); cap(m,(.08,.07,.07),.85)
        m=M(); cv2.ellipse(m,c((u,v)),(int(R*.60*16),)*2,0,200,262,1.,max(2,int(.014*k)),cv2.LINE_AA,4); cap(m,(1.,.90,.72),.55)
def rak(b):   # papan rak dan sudut kusen keluar hitam pekat dari Blender (dua muka menempel), jadi dicat: rak kayu cokelat, sudut kecil disalin dari sekitarnya
    m=((b.I.max(2)<.055)&(b.z>.3)&(b.z<60)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((5,5),np.uint8))); l=l*m
    for i in range(1,n):
        x,y,w,h,a=s[i]
        if a<300: continue
        x0,y0,x1,y1=max(0,x-6),max(0,y-6),min(b.W,x+w+6),min(b.H,y+h+6); q=(l[y0:y1,x0:x1]==i).astype(np.uint8)
        if w>6*h:
            q=q.astype(f32); t=np.cumsum(q,0)/np.maximum(q.sum(0,keepdims=True),1); X=np.arange(x0,x1,dtype=f32)[None]; k=(1.12-.55*t+.45*np.exp(-np.cumsum(q,0)/2.5))*(1+.05*np.sin(X*.021+np.sin(X*.006)*4)); c=A(.50,.27,.15)*k[...,None]; al=cv2.GaussianBlur(cv2.dilate(q,np.ones((3,3),np.uint8)).astype(f32),(0,0),.7)[...,None]; b.I[y0:y1,x0:x1]=b.I[y0:y1,x0:x1]*(1-al)+c*al
        elif max(w,h)<140: r=(np.clip(b.I[y0:y1,x0:x1],0,1)*255).astype(np.uint8).copy(); b.I[y0:y1,x0:x1]=cv2.inpaint(r,cv2.dilate(q,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA).astype(f32)/255
        print('  dicat',x,y,w,h)
def simpan(n,b,batas,p):
    rak(b); panci(b,p); b.z=np.where(b.z<.3,1e5,b.z).astype(f32); L=belah(np.clip(b.I,0,1),b.z,batas,p); np.savez(n+'.npz',n=len(L),p=np.array(p,float),naik=0,geser=0,**{f'{k}{i}':v for i,l in enumerate(L) for k,v in zip('cqg',l)}); cv2.imwrite('lihat_'+n+'.jpg',cv2.resize((np.clip(b.I,0,1)[...,::-1]*255).astype(np.uint8),None,fx=.5,fy=.5)); print(n,len(L),b.W,b.H,flush=True)
def lebar(): b=Bingkai('lebar').langit(SENJA,.70,(.955,.52),(.30,.18,.05),op=.42).gabung(); simpan('lebar',b,(8.2,6.68),(0,-2.2,1.55))
def meja(): b=Bingkai('meja').langit(SENJA,.62,(.30,.44),(.28,.16,.05),op=.42).gabung(); simpan('meja',b,(5.0,3.45),(-1.8,1.0,1.28))
def depan(): b=Bingkai('depan').langit(SENJA,.62,(.20,.44),(.28,.16,.05),op=.42).gabung(); simpan('depan',b,(5.45,3.92),(.75,.55,1.32))
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['lebar','meja','depan'])]
