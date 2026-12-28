"""Siapkan tempat adegan 5: langit, gunung, kabut, lalu belah jadi lapisan. Pakai: KODE=... python3 siapkan5.py [lebar dekat tanah meja bakar]"""
import os,sys; KODE=os.path.abspath(os.environ['KODE']); SINI=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('SUMBER',KODE+'/tempat/a5'); sys.path[:0]=[KODE+'/adegan',KODE+'/tempat']; os.makedirs(SINI+'/lapisan',exist_ok=True); os.chdir(SINI+'/lapisan')
import numpy as np,cv2,panggung as g; from susun import Bingkai,A,fbm,ss
FAJAR=('#8395B4','#B4B4C6','#E3C8BC','#F8DCC0')
def simpan(n,b,batas,p,naik,geser,goyang=1.):
    buruk=b.z<1.; b.z=np.where(b.z<1.,1e5,b.z).astype(np.float32); L=belah(np.clip(b.I,0,1),b.z,batas,goyang,p,naik,geser); np.savez(n+'.npz',n=len(L),p=np.array(p,float),naik=naik,geser=geser,**{f'{k}{i}':v for i,l in enumerate(L) for k,v in zip('cqg',l)}); cv2.imwrite('lihat_'+n+'.jpg',cv2.resize((np.clip(b.I,0,1)[...,::-1]*255).astype(np.uint8),None,fx=.5,fy=.5)); print(n,len(L),b.W,b.H,int(buruk.sum()),flush=True)
def belah(I,z,batas,goyang,p,naik,geser):   # sama dengan panggung.belah, tapi tanah datar ikut sampai ke lapisan di belakangnya, jadi nggak ada celah di batas lapisan
    f32=np.float32; h,w=z.shape; n=np.radians(naik); at=(h/2+geser*w-np.arange(h,dtype=f32)[:,None])/g.FL*z; T=(p[2]+z*np.sin(n)+at*np.cos(n)<.40)&(z<60); z=cv2.erode(z,np.ones((3,3),np.uint8)); b=[1e9]+list(batas)+[0]; o=[]; G=((I[...,1]>I[...,0]*.93)&(I[...,1]>I[...,2]*1.12)).astype(f32)
    for i in range(len(b)-1):
        at_,bw=b[i],b[i+1]; dekat=T&(z>=bw*.55); sah=((z>=bw)|dekat).astype(f32); ada=(z<at_).astype(f32) if i else np.ones_like(z)
        if bw>0: sah=cv2.erode(sah,np.ones((3,3),np.uint8))
        c=np.dstack([I*ada[...,None],ada]); q=1/np.clip(z,.3,1e5)
        if bw>0: c=g.isi(c,sah)
        q=g.isi(q,(((z>=bw)|dekat)&(z<at_)).astype(f32))
        if i:
            a=cv2.GaussianBlur(c[...,3],(0,0),.6); a=np.clip((a-.12)/.80,0,1)*(c[...,3]>.02); lb=np.where(T,np.clip((at_/np.maximum(z,.3)-1)/.10,0,1),1).astype(f32); a=a*cv2.GaussianBlur(lb,(0,0),2)   # pinggir tanah dibuat memudar
            r=a/np.maximum(c[...,3],.02); c=np.dstack([c[...,:3]*r[...,None],a])
        d=cv2.GaussianBlur(G*(z>=bw)*ada,(0,0),3); o.append((np.clip(c*255+.5,0,255).astype(np.uint8),cv2.resize(q.squeeze().astype(f32),(w//2,h//2),interpolation=cv2.INTER_AREA),cv2.resize(d.astype(f32),(w//2,h//2),interpolation=cv2.INTER_AREA)*goyang))
    return o
def gunung(s,x,y,sk,warna,tebal):   # sama dengan Bingkai.gunung, tapi lerengnya diteruskan ke luar gambar
    m=cv2.imread(KODE+'/adegan/gunung.webp',-1).astype(np.float32)/255; k=sk*s.W/m.shape[1]; h=m.shape[0]; X=(s.X*s.W-x*s.W)/k; Y=(s.Y*s.H-y*s.H)/k; q=np.dstack([m[...,2::-1]*m[...,3:],m[...,3:]]); q=cv2.GaussianBlur(q,(0,0),max(.01,.35/k)) if k<.9 else q; q=cv2.remap(q,X,np.clip(Y,0,h-1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*(Y>=0)[...,None]; a=q[...,3:]; k=np.clip(tebal+.25*(s.Y[...,None]-y),0,.97); s.L=s.L*(1-a)+(q[...,:3]*(1-k)+A(*warna)*a*k); return s
def cakrawala(b,y,ku=.8):   # kabut tipis menutup garis pertemuan tanah dan langit
    k=np.exp(-((b.Y-y)/.030)**2)*ku*(b.z>26); b.I=b.I*(1-k[...,None])+A(.94,.86,.82)*k[...,None]; return b
def lebar():
    b=Bingkai('satu_pohon_lebar').langit(FAJAR,.742,(.321,.608),(.22,.14,.06),op=.50,gel=(.62,.62,.72),trg=(1.,.90,.84)); b=gunung(b,.104,.295,.734,(.86,.80,.81),.74).kabut(9,75,(.93,.84,.80),.92,.40).gabung(); simpan('lebar',cakrawala(b,.742),(30,12.4,8.2),(0,0,1.7),4,.09)
def dekat():
    b=Bingkai('satu_pohon_dekat').langit(FAJAR,.662,(.285,.50),(.22,.14,.06),op=.50,gel=(.62,.62,.72),trg=(1.,.90,.84)); b=gunung(b,.025,.126,.88,(.86,.80,.81),.74).kabut(5.5,70,(.93,.84,.80),.92,.40).gabung(); simpan('dekat',cakrawala(b,.662),(24,7.4,3.6),(-.65,6.3,1.12),3,.05)
def tanah():
    b=Bingkai('tanah_atas'); cv2.imwrite('tanah.png',(np.clip(b.rgb*A(1.02,.98,.96),0,1)[...,::-1]*255+.5).astype(np.uint8)); print('tanah',b.W,b.H)
def meja():
    a=cv2.imread(os.environ['SUMBER']+'/meja.png')[...,:3]; c=cv2.imread(os.environ['SUMBER']+'/meja_cahaya.png')[...,:3]; c=cv2.GaussianBlur(cv2.resize(c,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),2); print('meja',a.shape,'cahaya',c.reshape(-1,3).min(0),c.reshape(-1,3).max(0)); cv2.imwrite('meja.png',a); cv2.imwrite('cahaya.png',c)
def bakar():   # malam kebakaran, dipakai sebagai latar kabur di belakang Semeru
    import susun; os.environ['SUMBER']=os.environ['SUMBER']+'/bakar'
    b=Bingkai('hutan_bakar').langit(('#160F1E','#3B1420','#A8361A','#FF8A2A'),.70,(.5,.56),(.55,.22,.04),op=.8,gel=(.14,.06,.07),trg=(.62,.22,.08)).kabut(12,60,(.78,.27,.07),.78,.35).gabung().kam((0,0,1.6),4,54,.04)
    b.api([(-9,24,.6,5,6.5),(6,30,.8,6,9),(-2.5,40,1.2,8,10),(13,26,.6,5,7.5),(-15,30,.8,6,9),(-4.6,13,.2,1.8,2.6),(6.8,15,.2,2.2,3.4),(2.0,46,1.4,7,8),(20,42,1.4,9,11),(-24,44,1.4,9,11),(1.8,24,.6,2.2,2.6)])
    I=cv2.resize(np.clip(b.I,0,1.4),(1920,1080),interpolation=cv2.INTER_CUBIC); I=cv2.GaussianBlur(I,(0,0),7); np.save('bakar.npy',(np.clip(I,0,1.4)/1.4*255).astype(np.uint8)); cv2.imwrite('lihat_bakar.jpg',(np.clip(I,0,1)[...,::-1]*255).astype(np.uint8)[::2,::2])
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['lebar','dekat','tanah','meja','bakar'])]
