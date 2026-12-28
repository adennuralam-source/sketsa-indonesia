"""Coret, desain baru: gambar krayon anak yang digunting dari buku lalu hidup.
coret(raut, pose) -> gambar transparan 800x920.  jadi(benda, raut) -> Coret berubah bentuk.
Pakai: python3 kode/coret.py   (mencetak semua pose ke aset/pose/)"""
from goresan import *
KERTAS='#FFF7E2'; ARANG='#2A2523'; KUNING='#FFC928'; TOSKA='#1FA896'; KULIT='#F8C98C'; RONA='#F2757F'; SANDAL='#E8743B'
EKOR={'senang':'#FF8A1F','jahil':'#FF8A1F','kaget':'#F25FA0','sedih':'#3E8EDE','takut':'#8A5BD6','kedip':'#FF8A1F'}   # warna ekor ikut perasaannya. Merah nggak dipakai, itu warna rahasia
def topeng(L,p,lurus=False,goyang=0):
    c=L._ctx()
    if lurus: c.new_path(); [c.line_to(*q) for q in p]; c.close_path()
    else: L.jalur(c,p,True,goyang)
    c.set_source_rgba(1,1,1,1); c.fill(); return L._ambil()[...,3]
def warnai(L,p,warna,sudut=-24,jarak=15,tebal=20,kuat=.8,luber=7,lurus=False,dasar=.55,m=None):
    """krayon di dalam bentuk: ada celah, dan sedikit keluar garis"""
    m=topeng(L,p,lurus) if m is None else m; L.tindih(np.dstack([m*k for k in hx(KERTAS)]+[m]).astype(np.float32)); L.tindih(np.dstack([m*dasar*k for k in hx(warna)]+[m*dasar]).astype(np.float32))
    ys,xs=np.where(m>.5); n=Lembar(L.w,L.h,int(L.r.integers(1e6))); n.arsir((xs.min()-10,ys.min()-10,xs.max()+10,ys.max()+10),sudut=sudut,jarak=jarak,warna=warna,tebal=tebal,kuat=kuat)
    lb=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(luber*2+1,)*2)) if luber else m; L.tindih(n.a*(lb*np.clip(1.15+derau(L.h,L.w,16,n.n)*.35,0,1) if luber else lb)[...,None])
def tabung(L,p,warna,lebar=38,tepi=12):
    """lengan atau kaki: garis tebal berisi krayon"""
    L.garis(p,lebar,goyang=0); c=L._ctx(); L.jalur(c,p,False,0); c.set_source_rgba(1,1,1,1); c.set_line_width(lebar-2*tepi); c.stroke(); warnai(L,None,warna,m=L._ambil()[...,3],luber=0,jarak=9,tebal=11,dasar=.8)
def muka(L,x,y,raut,s=1.,spasi=66,rona=True):
    e=lambda dx:x+dx*s; m=lambda p:[(e(a),y+b*s) for a,b in p]
    def mata(dx,a=22,b=29): L.elips(e(dx),y,a*s,b*s,HITAM); L.elips(e(dx+7),y-11*s,8.5*s,9.5*s,(1,1,1)); L.elips(e(dx-7),y+12*s,4*s,4.5*s,(1,1,1))
    for d in(-spasi-26,spasi+22) if rona else (): n=Lembar(L.w,L.h,int(abs(d)*7)); n.arsir((e(d)-34*s,y+22*s,e(d)+34*s,y+66*s),sudut=-32,jarak=8*s,warna=RONA,tebal=9*s,kuat=.9); L.tindih(n.a*topeng(L,lingkar(e(d),y+44*s,28*s,18*s))[...,None])
    if raut in('senang','kedip'):
        if raut=='senang': mata(-spasi); mata(spasi,24,32)
        else: [L.garis(m([(d-27,8),(d,-12),(d+27,8)]),13*s,goyang=0) for d in(-spasi,spasi)]
        L.bentuk(m([(-40,34),(0,42),(42,32),(31,74),(0,90),(-29,75)]),'#8E1F2B',11*s); L.elips(e(4),y+76*s,17*s,9*s,'#F2788A'); L.bentuk(m([(-13,42),(9,42),(8,57),(-11,57)]),(1,1,1),0,lurus=True)
    if raut=='jahil': mata(-spasi); L.garis(m([(spasi-28,6),(spasi,-12),(spasi+28,6)]),13*s,goyang=0); L.garis(m([(-32,46),(4,64),(40,36)]),12*s,goyang=0)
    if raut=='kaget':
        for d,b in((-spasi,1),(spasi,1.1)): L.elips(e(d),y-4*s,33*s*b,38*s*b,(1,1,1),9*s); L.elips(e(d+2),y,12*s,14*s,HITAM)
        L.elips(e(0),y+68*s,17*s,23*s,'#8E1F2B',11*s)
    if raut=='sedih':
        for d,k in((-spasi,1),(spasi,-1)): mata(d,21,25); L.garis(m([(d-28,-42+k*10),(d+28,-42-k*10)]),11*s,goyang=0)
        L.garis(m([(-27,72),(0,56),(27,72)]),12*s,goyang=0); L.bentuk(m([(-spasi-16,34),(-spasi-28,62),(-spasi-16,74),(-spasi-4,62)]),'#6FC3EE',7*s)
    if raut=='takut':
        for d in(-spasi,spasi): L.elips(e(d),y,31*s,34*s,(1,1,1),9*s); L.elips(e(d),y+3*s,7*s,8*s,HITAM)
        L.garis(m([(-40,66),(-26,54),(-11,67),(5,54),(20,67),(37,55)]),11*s,goyang=0)
    for k in(0,1): L.garis(m([(spasi+36,20+k*17),(spasi+66,12+k*17)]),7.5*s,ARANG,goyang=0)            # dua garis pipi, jangan dibahas
def jambul(L,x,y,layu=False,s=1.):
    H=[[(-16,10),(-52,-34),(-50,-72),(-18,-40),(-6,-118),(22,-44),(56,-76),(50,-28),(18,10)],[(-18,10),(-62,-8),(-104,28),(-58,-34),(-8,-40),(46,-44),(104,14),(58,-6),(18,10)]][layu]
    p=[(x+a*s,y+b*s) for a,b in H]; L.bentuk(p,ARANG,9*s,goyang=0)
def ekor(L,raut,x,y,s=1.,w=None):
    """sisa garis krayon yang belum putus"""
    p=[(x+a*s,y+b*s) for a,b in((0,0),(78,50),(160,58),(222,26),(206,-26),(160,-8),(172,58),(262,72))]; L.garis(p,24*s,goyang=0); L.krayon([p],w or EKOR[raut],10*s,.95)
def gunting(L,lebar=13):
    """pinggiran kertas, seperti digunting dari buku"""
    m=(L.a[...,3]>.35).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); d=cv2.distanceTransform(1-m,cv2.DIST_L2,5)+derau(L.h,L.w,30,3)*1.6; k=np.clip(lebar-d+.5,0,1)
    b=np.dstack([k*v for v in hx('#FFFDF4')]+[k]).astype(np.float32); L.a=L.a+b*(1-L.a[...,3:]); return L
JINGGA='#FF8F2B'; MERAH_MUDA='#F56FA1'; BIRU='#3D8FE0'; UNGU='#8C62D9'
PITA={'sketsa':[(0,1,KERTAS)],'toska':[(0,.30,KUNING),(.30,.74,TOSKA),(.74,1,BIRU)],'jingga':[(0,.28,KUNING),(.28,.72,JINGGA),(.72,1,MERAH_MUDA)],'biru':[(0,.30,TOSKA),(.30,.72,BIRU),(.72,1,UNGU)]}
ANGGOTA={'sketsa':(KERTAS,KERTAS),'toska':(JINGGA,MERAH_MUDA),'jingga':(TOSKA,BIRU),'biru':(KUNING,JINGGA)}                    # warna lengan, warna kaki
BADAN=[(380,196),(500,218),(590,300),(622,420),(598,548),(500,632),(378,650),(254,634),(158,552),(134,424),(164,300),(258,220)]   # telur miring, lebar di bawah
def berpita(L,p,warna,lurus=False):
    """krayonnya habis di tengah jalan, jadi ganti warna"""
    m=topeng(L,p,lurus); ys=np.where(m>.5)[0]; y0,y1=ys.min(),ys.max(); gy=np.mgrid[0:L.h,0:L.w][0]+derau(L.h,L.w,60,8)*13
    for a,b,w in PITA[warna]:
        k=((gy>=y0+(y1-y0)*a-(60 if a==0 else 6))&(gy<y0+(y1-y0)*b+(60 if b==1 else 6))).astype(np.float32); warnai(L,None,w,m=m*k,sudut={0:-16}.get(a,-30 if b<1 else 12),jarak=17,tebal=21,kuat=.72,luber=0,dasar=.62)
POSE={'lambai':([(156,470),(92,440),(74,342)],[(604,486),(656,528),(622,586)]),'tunjuk':([(156,486),(100,540),(126,606)],[(604,470),(664,436),(722,392)]),'takut':([(156,500),(96,556),(126,626)],[(604,500),(656,546),(622,600)]),
      'lemas':([(156,506),(104,570),(98,644)],[(604,506),(650,556),(640,620)]),'sorak':([(156,456),(96,400),(74,304)],[(604,456),(664,400),(686,304)])}
def tapak(L,x,y,warna,t):
    """tangan matahari: bulat dengan tiga jari pendek"""
    for d in(-.85,0,.85): L.garis([(x,y),(x+38*np.cos(t+d),y+38*np.sin(t+d))],26,goyang=0)
    L.elips(x,y,29,29,HITAM); c=L._ctx(); c.set_source_rgba(1,1,1,1); c.set_line_width(9)
    for d in(-.85,0,.85): c.new_path(); c.move_to(x,y); c.line_to(x+37*np.cos(t+d),y+37*np.sin(t+d)); c.stroke()
    c.arc(x,y,18,0,7); c.fill(); warnai(L,None,warna,m=L._ambil()[...,3],luber=0,jarak=9,tebal=11,dasar=.8)
def coret(raut='senang',pose='lambai',warna='toska'):
    L=Lembar(800,920,11); lg,kk=ANGGOTA[warna]; layu=raut in('sedih','takut'); ekor(L,raut,506,652,.98,KERTAS if warna=='sketsa' else None)
    for x,k in((300,-1),(460,1)):
        tabung(L,[(x,630),(x+k*5,690),(x+k*4,752)],kk,46); q=[(x-k*22,746),(x+k*14,734),(x+k*60,754),(x+k*62,786),(x-k*22,788)]; warnai(L,q,kk,luber=0); L.bentuk(q,None,13,goyang=0)
    for i,t in enumerate(POSE[pose]): tabung(L,t,lg,46); d=np.subtract(t[-1],t[-2]); tapak(L,*t[-1],lg,np.arctan2(d[1],d[0]))
    berpita(L,BADAN,warna); L.bentuk(np.array(BADAN)[[*range(12),0,1]]+np.array([[0,0]]*12+[[4,-9],[10,-12]]),None,15,tutup=False,goyang=1)
    jambul(L,376,204,layu,1.3); muka(L,378,404,raut,1.5,64,warna!='sketsa'); return gunting(L.getar(.7,13),14).pil()
def jadi(benda='panah',raut='senang',warna='toska'):
    """Coret berubah bentuk. Jambul, pita warna, dan dua garis pipinya selalu ikut."""
    L=Lembar(800,920,19)
    if benda=='panah':
        p=[(110,420),(400,410),(396,276),(706,520),(396,764),(400,630),(110,620)]; berpita(L,p,warna,True); L.bentuk(p,None,15,lurus=True); jambul(L,300,424,False,1.1); muka(L,372,498,raut,1.12,62)
    if benda=='payung':
        g=[(400,440),(400,770),(440,826),(496,796)]; L.garis(g,46,goyang=0); L.krayon([g],ANGGOTA[warna][0],22,.95); p=[(76,476),(116,306),(250,190),(400,156),(550,190),(684,306),(724,476),(644,440),(564,480),(482,440),(400,480),(318,440),(236,480),(156,440)]; berpita(L,p,warna); L.bentuk(p,None,15,goyang=0); jambul(L,398,170,False,1.15); muka(L,398,320,raut,1.12,62)
    if benda=='tanya':
        p=[(204,330),(250,196),(400,136),(556,196),(604,330),(540,452),(456,524),(448,612),(330,612),(334,494),(404,414),(470,340),(444,268),(386,256),(336,296),(322,346)]; berpita(L,p,warna); L.bentuk(p,None,15,goyang=0); t=lingkar(390,744,88,82); warnai(L,t,ANGGOTA[warna][0],luber=0); L.bentuk(t,None,15,goyang=0); jambul(L,404,146,False,1.1); muka(L,390,724,raut,.66,64)
    return gunting(L.getar(.7,13),14).pil()
BANK={'cr_senang':('senang','lambai'),'cr_kedip':('kedip','sorak'),'cr_jahil':('jahil','tunjuk'),'cr_kaget':('kaget','sorak'),'cr_sedih':('sedih','lemas'),'cr_takut':('takut','takut'),'cr_tunjuk':('senang','tunjuk')}
if __name__=='__main__':
    import pathlib; D=pathlib.Path(__file__).resolve().parents[1]/'aset/pose'
    for n,k in BANK.items(): coret(*k).save(D/f'{n}.png')
    for b in('panah','payung','tanya'): jadi(b).save(D/f'cr_{b}.png')
    coret('kedip','lemas','sketsa').save(D/'cr_sketsa_merem.png'); coret('senang','lemas','sketsa').save(D/'cr_sketsa.png')          # waktu masih di halaman buku, belum berwarna
