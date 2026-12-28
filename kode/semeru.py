"""Semeru desain baru, tampak belakang, per potongan: kaki kiri, kaki kanan, jubah, kepala, pensil.
belakang(t, langkah, angin) -> gambar RGBA float (warna sudah dikali alfa), titik kaki di (KX, KY)."""
from konteks import *
S=.62; LB,TG=1149,1487
def pra(im): a=np.asarray(im.convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; return a
def pensil_baru(pj,tb,potong=None):
    """pensil bergagang, rebah, penghapus di kiri. Ukurannya ikut tebal batang"""
    k=tb/75; L=Lembar(int((potong or pj)+60*k),int(tb+70*k),9); w=13*k; x=26*k; y0=35*k; y1=y0+tb; ym=(y0+y1)/2
    pk=.95*tb; g1=x+pk+1.55*tb; k0=g1+.34*tb; k1=x+pj*.875
    L.bentuk([(x+pk,y0+3*k),(x+pk*.45,y0+3*k),(x+pk*.12,y0+tb*.2),(x,ym),(x+pk*.12,y1-tb*.2),(x+pk*.45,y1-3*k),(x+pk,y1-3*k)],None,w,goyang=0,tutup=False)
    q=[(x+pk,y0+3*k),(x+pk*.45,y0+3*k),(x+pk*.12,y0+tb*.2),(x,ym),(x+pk*.12,y1-tb*.2),(x+pk*.45,y1-3*k),(x+pk,y1-3*k)]; warnai(L,q,'#EE7F8F',sudut=70,jarak=12*k,tebal=15*k,luber=0,dasar=.9); L.bentuk(q,None,w,goyang=0)
    if k>2: L.garis([(x+pk*.3,y0+tb*.2),(x+pk*.2,ym-tb*.1)],w*.7,(1,.78,.82),goyang=0)
    h=[(x+pk,y0+4*k),(g1,y0+4*k),(g1,y1-4*k),(x+pk,y1-4*k)]; L.bentuk(h,'#FBF6EA',w,lurus=True)
    n=4
    for i in range(n): a=x+pk+(i+.35)*(g1-x-pk)/n; L.garis([(a,y1-6*k),(a+.17*tb,ym),(a+.3*tb,y0+6*k)],8*k,goyang=0); L.garis([(a+.05*tb,y0+8*k),(a+.2*tb,ym-4*k)],6*k,goyang=0)
    warnai(L,[(k0,y0+3*k),(k1,y0+3*k),(k1,y1-3*k),(k0,y1-3*k)],'#CD8B50',sudut=2,jarak=11*k,tebal=14*k,luber=0,lurus=True,dasar=.88)
    for a,b,c_ in((0,.3,'#E0A468'),(.7,1,'#A9693A')): c=L._ctx(); c.rectangle(k0,y0+3*k+(tb-6*k)*a,k1-k0,(tb-6*k)*(b-a)); c.set_source_rgba(*hx(c_),.75); c.fill(); L.tindih(L._ambil())
    L.bentuk([(k0,y0+3*k),(k1,y0+3*k),(k1,y1-3*k),(k0,y1-3*k)],None,w,lurus=True); L.bentuk([(g1,y0-.2*tb),(k0,y0-.2*tb),(k0,y1+.2*tb),(g1,y1+.2*tb)],'#DFA93C',w,lurus=True)
    if not potong: L.bentuk([(k1,y0+3*k),(k1-.2*tb,y0+.25*tb),(k1+.03*tb,ym-.12*tb),(k1-.2*tb,ym+.08*tb),(k1+.02*tb,y1-.22*tb),(k1,y1-3*k),(x+pj*.962,ym+.14*tb),(x+pj*.962,ym-.14*tb)],'#F6CF93',w*.9,lurus=True); L.bentuk([(x+pj*.95,ym-.18*tb),(x+pj,ym),(x+pj*.95,ym+.18*tb)],'#2A2523',w*.8,lurus=True)
    return L.getar(.6,12).pil()
def _siap():
    f=Image.open(A+'tokoh/semeru-baru.png').convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT); F=lambda p:[(LB-1-x,y) for x,y in p]
    def ambil(p):
        m=Image.new('L',f.size,0); ImageDraw.Draw(m).polygon(F(p),fill=255); z=f.copy(); z.putalpha(Image.fromarray(np.minimum(np.array(m),np.array(f.getchannel('A'))))); return z
    jub=ambil([(424,716),(766,716),(830,770),(885,880),(935,1020),(948,1130),(936,1150),(860,1180),(780,1196),(600,1206),(430,1198),(330,1180),(250,1156),(240,1130),(275,985),(315,880),(375,775)])
    d=ImageDraw.Draw(jub); d.rectangle((LB-790,690,LB-420,790),fill=(0,0,0,0))                                    # leher tertutup rambut
    ker=Lembar(LB,TG,4); ker.bentuk(F([(452,560),(748,560),(742,752),(600,790),(458,752)]),'#C9660F',0,goyang=0); ker.bentuk(F([(430,735),(440,800),(520,842),(600,852),(690,842),(752,800),(762,735),(600,760)]),'#CB262C',20,goyang=0); jub.alpha_composite(ker.pil())
    def kaki(x0,x1,cx):
        L=Lembar(LB,TG,5); cx=LB-1-cx; L.bentuk([(cx-26,1350),(cx-24,1420),(cx+24,1420),(cx+26,1350)],'#F3C585',18,lurus=True); L.bentuk([(cx-62,1408),(cx-46,1386),(cx+46,1386),(cx+62,1408),(cx+58,1434),(cx-58,1434)],'#F3C585',18,goyang=0); L.bentuk([(cx-80,1428),(cx+80,1428),(cx+82,1464),(cx-82,1464)],'#FCA4C1',19,lurus=True)
        z=L.getar(.8,10).pil(); z.alpha_composite(ambil([(x0,1150),(x1,1150),(x1+(4 if x1>700 else 0),1388),(x0-(4 if x0<450 else 0),1388)])); return z
    kk,ka=kaki(596,822,718),kaki(372,597,476)
    kp=Image.open(A+'tokoh/semeru-kepala-belakang.png').convert('RGBA'); kp=kp.crop(kp.getbbox()); q=1122/kp.width; kp=kp.resize((1122,round(kp.height*q)),Image.LANCZOS); K=Image.new('RGBA',(LB+60,TG),(0,0,0,0)); K.alpha_composite(kp,(LB-1134+30,14))
    p=pensil_baru(1574,76).rotate(180+56,Image.BICUBIC,expand=True); P=Image.new('RGBA',(LB+60,TG+60),(0,0,0,0)); tempel(P,p,(988+108)/2+30-p.width/2,(60+1365)/2-p.height/2)
    o=[]
    for z,pad in((kk,1),(ka,1),(jub,1),(K,0),(P,0)):
        if pad: y=Image.new('RGBA',(LB+60,TG+60),(0,0,0,0)); y.alpha_composite(z,(30,0)); z=y
        elif z.height<TG+60: y=Image.new('RGBA',(LB+60,TG+60),(0,0,0,0)); y.alpha_composite(z); z=y
        o.append(pra(z.resize((round((LB+60)*S),round((TG+60)*S)),Image.LANCZOS)))
    return o
def cahaya(a,sumber=(-1,-.7),kuat=.95,tint=((1.,.88,.80),(.84,.74,.86)),geser=9):
    """garis cahaya hangat di sisi yang menghadap matahari"""
    al=a[...,3]; h,w=al.shape; sh=cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,-sumber[0]*geser],[0,1,-sumber[1]*geser]]),(w,h)),(0,0),geser*.35); rim=np.clip(al*(1-sh),0,1)[...,None]
    gx=np.linspace(0,1,w,dtype=np.float32)[None,:,None]; T=np.float32(tint[0])*(1-gx)+np.float32(tint[1])*gx; gy=np.linspace(1.04,.86,h,dtype=np.float32)[:,None,None]
    return np.dstack([np.clip(a[...,:3]*T*gy+rim*np.float32([1.,.60,.22])*kuat,0,al[...,None]),al]).astype(np.float32)
B=None; KX,KY=(30+LB-1-597)*S,1462*S
def belakang(t,langkah=None,angin=1.):
    """langkah: fase jalan 0..1 per dua langkah, None = diam"""
    global B
    if B is None: B=[cahaya(b,kuat=.42 if i<4 else .3,geser=6) for i,b in enumerate(_siap())]
    h,w=B[0].shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); O=np.zeros((h,w,4),np.float32); ov=lambda b,c:b*(1-c[...,3:])+c; s2=2*np.pi
    li=(0,0) if langkah is None else (max(0,math.sin(langkah*s2)),max(0,-math.sin(langkah*s2))); naik=0 if langkah is None else -abs(math.sin(langkah*s2))*9
    for b,l in zip(B[:2],li): O=ov(O,cv2.warpAffine(b,np.float32([[1,0,0],[0,1,-l*26]]),(w,h)))
    goy=0 if langkah is None else math.sin(langkah*s2)*7; k=np.clip((yy-760*S)/(400*S),0,1)**1.4
    dx=k*(angin*(13+9*math.sin(t*2.3))+angin*8*np.sin(t*5.2-xx*.013-yy*.006)+goy*1.3); dy=k*(angin*5*np.sin(t*4.4+xx*.021)-(0 if langkah is None else 4*abs(math.cos(langkah*s2))))
    O=ov(O,cv2.remap(B[2],xx-dx,yy-dy-naik,cv2.INTER_LINEAR)); r=math.radians(.8*math.sin(t*1.3)+(0 if langkah is None else 1.8*math.sin(langkah*s2+.5))); px,py=KX,760*S
    M=lambda r,dx,dy:np.float32([[math.cos(r),-math.sin(r),px-px*math.cos(r)+py*math.sin(r)+dx],[math.sin(r),math.cos(r),py-px*math.sin(r)-py*math.cos(r)+dy]])
    q=np.clip((300*S-xx)/(300*S),0,1)*(yy<470*S)*np.clip((470*S-yy)/(60*S),0,1); wy=q*(9*np.sin(t*6.1+xx*.03)+4)*angin; wx=q*7*np.sin(t*5.0+xx*.02)*angin; f=np.clip((yy-560*S)/(240*S),0,1)*np.clip((800*S-yy)/(200*S),0,1)
    H_=cv2.remap(B[3],xx-wx-f*(6+4*math.sin(t*3.1))*angin,yy-wy,cv2.INTER_LINEAR); O=ov(O,cv2.warpAffine(H_,M(r,goy*.3,naik*1.1),(w,h))); O=ov(O,cv2.warpAffine(B[4],M(r*.5,goy*.5,naik),(w,h))); return O
import math
_rm=cv2.remap
def remap32(a,x,y,m): return _rm(a,x.astype(np.float32),y.astype(np.float32),m)
if __name__=='__main__':
    S_=np.ones((960,2300,3),np.float32)*np.float32([.55,.62,.62])
    for i,l in enumerate((None,.25,.75)): b=belakang(1.3+i*.4,l); h,w=b.shape[:2]; S_[:h,i*760:i*760+w]=S_[:h,i*760:i*760+w]*(1-b[...,3:])+b[...,:3]
    cv2.imwrite('cek.jpg',(S_[...,::-1]*255).clip(0,255))
# ================================================================ tampak depan
def _siap_depan():
    f=Image.open(A+'tokoh/semeru-baru.png').convert('RGBA')
    def ambil(p,buang=None):
        m=Image.new('L',f.size,0); ImageDraw.Draw(m).polygon(p,fill=255)
        if buang: ImageDraw.Draw(m).polygon(buang,fill=0)
        z=f.copy(); z.putalpha(Image.fromarray(np.minimum(np.array(m),np.array(f.getchannel('A'))))); return z
    th=np.linspace(0,np.pi,26); dagu=[(597+236*np.cos(a),592+158*np.sin(a)) for a in th]                                     # tepi bawah wajah
    kep=ambil([(0,330),(0,0),(1149,0),(1149,480),(1000,470),(975,560),(930,630),(870,690),(800,720)]+[p for p in dagu if 380<p[0]<815]+[(395,700),(330,700),(262,640),(225,540),(90,520)],[(140,40),(262,40),(322,175),(318,268),(262,281),(222,286),(178,262),(140,130)])
    jub=ambil([(424,690),(776,690),(840,770),(890,880),(940,1020),(950,1130),(936,1150),(884,1165),(872,1212),(800,1214),(780,1196),(600,1206),(410,1206),(390,1218),(300,1216),(290,1168),(250,1156),(240,1130),(275,985),(315,880),(375,775)])
    ka=ambil([(372,1150),(597,1150),(585,1385),(572,1487),(380,1487),(368,1388)]); kk=ambil([(597,1150),(822,1150),(826,1388),(818,1487),(625,1487),(612,1385)])
    lt=Lembar(LB,TG,3); lt.bentuk([(452,640),(748,640),(752,760),(600,800),(448,760)],'#F3C585',0,goyang=0)                       # leher di balik wajah
    p=pensil_baru(1574,76).rotate(-56,Image.BICUBIC,expand=True); o=[]
    for z in (p,ka,kk,jub,kep):
        y=Image.new('RGBA',(LB+60,TG+60),(0,0,0,0)); tempel(y,z,(160+1040)/2+30-p.width/2 if z is p else 30,(60+1365)/2-p.height/2 if z is p else 0); o.append(y)
    d=np.array(o[4]); K={}
    def raut(nama):
        z=o[4].copy(); g=Lembar(LB+60,TG+60,4); X=30
        kulit=lambda x,y,a,b:g.elips(x+X,y,a,b,'#F1C283',0)
        if nama=='kedip':
            for x in(505,674): kulit(x,607,41,37); g.garis([(x+X-34,606),(x+X,616),(x+X+34,606)],17,goyang=0)
        if nama=='lebar':
            for q in(((432,520),(498,548),(560,574)),((750,520),(684,548),(622,574))): g.garis([(a+X,b) for a,b in q],42,'#F1C283',goyang=0)
            for x in(505,674): kulit(x,592,52,60); g.elips(x+X,598,45,52,(1,1,1),15); g.elips(x+X,600,15,17,HITAM)
            kulit(585,702,66,22); g.elips(585+X,702,20,20,'#7B2430',13)
            g.garis([(438+X,506),(556+X,520)],30,goyang=0); g.garis([(624+X,520),(744+X,506)],30,goyang=0)
        if nama in('sedih','meringis'):
            for q in(((432,520),(498,548),(560,574)),((750,520),(684,548),(622,574))): g.garis([(a+X,b) for a,b in q],42,'#F1C283',goyang=0)
            if nama=='meringis':
                for x in(505,674): kulit(x,607,41,37)
                g.garis([(470+X,588),(530+X,606),(472+X,624)],16,goyang=0,lurus=True); g.garis([(709+X,588),(649+X,606),(707+X,624)],16,goyang=0,lurus=True); kulit(585,702,66,22); g.garis([(540+X,704),(562+X,694),(585+X,706),(608+X,694),(630+X,704)],14,goyang=0)
            g.garis([(446+X,548),(552+X,512)],28,goyang=0); g.garis([(628+X,512),(734+X,548)],28,goyang=0)
        z.alpha_composite(g.pil()); return z
    kc=lambda z:pra(z.resize((round((LB+60)*S),round((TG+60)*S)),Image.LANCZOS)); L_=Image.new('RGBA',(LB+60,TG+60),(0,0,0,0)); L_.alpha_composite(lt.pil(),(30,0)); L_.alpha_composite(o[3])
    return [kc(o[0]),kc(o[1]),kc(o[2]),kc(L_)],{n:kc(raut(n)) for n in('biasa','kedip','lebar','sedih','meringis')}
D_=None; DX,DY=(30+597)*S,1462*S
def depan(t,raut='biasa',langkah=None,angin=.5,pensil=True,miring=0.):
    global D_
    if D_ is None: D_=_siap_depan()
    Q,K=D_; h,w=Q[0].shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); O=np.zeros((h,w,4),np.float32); ov=lambda b,c:b*(1-c[...,3:])+c; s2=2*np.pi; nf=math.sin(t*2.2)*2.2
    li=(0,0) if langkah is None else (max(0,math.sin(langkah*s2)),max(0,-math.sin(langkah*s2))); naik=0 if langkah is None else -abs(math.sin(langkah*s2))*9
    G=lambda b,x,y:cv2.warpAffine(b,np.float32([[1,0,x],[0,1,y]]),(w,h))
    if pensil: O=ov(O,G(Q[0],0,naik-nf*.4))
    for b,l in zip(Q[1:3],li): O=ov(O,G(b,0,-l*26))
    k=np.clip((yy-760*S)/(400*S),0,1)**1.4; dx=k*(angin*(9*math.sin(t*2.3))+angin*7*np.sin(t*5.2-xx*.013-yy*.006)); dy=k*angin*4*np.sin(t*4.4+xx*.021)+np.clip((1000*S-yy)/(260*S),0,1)*(-nf*.5)
    O=ov(O,remap32(Q[3],xx-dx,yy-dy-naik,cv2.INTER_LINEAR)); q=np.clip((xx-(870+30)*S)/(260*S),0,1)*(yy<390*S)*np.clip((390*S-yy)/(50*S),0,1)*(yy>100*S); wy=q*8*np.sin(t*6.1+xx*.03)*angin*1.4; H_=remap32(K[raut],xx-q*6*np.sin(t*5.)*angin,yy-wy,cv2.INTER_LINEAR)
    r=math.radians(miring+1.0*math.sin(t*1.3)); px,py=DX,740*S; O=ov(O,cv2.warpAffine(H_,np.float32([[math.cos(r),-math.sin(r),px-px*math.cos(r)+py*math.sin(r)],[math.sin(r),math.cos(r),py-px*math.sin(r)-py*math.cos(r)+naik*1.1-nf]]),(w,h))); return O
