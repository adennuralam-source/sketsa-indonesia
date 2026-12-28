"""Semeru 19 tahun yang bisa digerakkan. Kepala, topi, pensil, sandal, dan motif selendang diambil dari desain final. Badan, lengan, dan kaki digambar mengikuti ukuran dan warna yang sama.
Satuan gambar sama dengan rig.py: 1 satuan = 1/0,6 piksel desain final, dagu di (600,760), telapak kaki di y=1418. Tinggi tampil memakai skala .869, diukur dari SEMUA-TOKOH.png (Semeru 100, Bu Tum 101)."""
import os,cv2
from pose import *; import properti as pp
D_=os.path.dirname(os.path.abspath(__file__)); L9=22; SK9=.869
def gb(n,x,y,s=.6,t=''): a=cv2.imread(f'{D_}/bahan/{n}.png',-1); return pp.img(n,x,y,a.shape[1]*s,a.shape[0]*s,t)
PX=lambda x,y:((x-1055)*.6+600,(y-1285)*.6+760)   # piksel npz -> satuan
HK,PT='#363537','#F4F1EA'; K1,K2,K3='#FFD33F','#FFC633','#FB9E17'; OR_='#FF8A17'; PINK='#FF9CC4'
_i=[0]
def _id(): _i[0]+=1; return f's{_i[0]}'
def tri(x,y,s=1.,r=0): return f'<path d="M0 -26 L28 24 L-28 24Z" fill="#FFFCF3" transform="translate({x} {y}) rotate({r}) scale({s})" stroke="#FFFCF3" stroke-width="5" stroke-linejoin="round"/>'
def ombak(x,y,s=1.,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})" fill="none" stroke="#FFE7A6" stroke-width="7" opacity=".85">'+''.join(f'<path d="M{-q} 0 A{q} {q*.72} 0 0 1 {q} 0"/>' for q in(18,36,54,72))+''.join(f'<path d="M{g*72-q} 34 A{q} {q*.72} 0 0 1 {g*72+q} 34"/>' for g in(-1,1) for q in(18,36,54))+'</g>'
def kain(d,g=(0,760,0,1300),isi='',w=L9):   # kain jaket: kuning ke jingga, segitiga putih, lengkung ombak
    a,b=_id(),_id(); return f'<defs><linearGradient id="{a}" gradientUnits="userSpaceOnUse" x1="{g[0]}" y1="{g[1]}" x2="{g[2]}" y2="{g[3]}"><stop offset="0" stop-color="{K1}"/><stop offset=".5" stop-color="{K2}"/><stop offset="1" stop-color="{K3}"/></linearGradient><clipPath id="{b}"><path d="{d}"/></clipPath></defs>'+P(d,f'url(#{a})',w=0)+f'<g clip-path="url(#{b})">{isi}</g>'+P(d,w=w)
def _bz(q,n=22):
    (a,b),(c,d),(e,f)=q; o=[]
    for i in range(n+1): t=i/n; x=(1-t)**2*a+2*t*(1-t)*c+t*t*e; y=(1-t)**2*b+2*t*(1-t)*d+t*t*f; dx=2*(1-t)*(c-a)+2*t*(e-c); dy=2*(1-t)*(d-b)+2*t*(f-d); r=math.hypot(dx,dy) or 1; o.append((x,y,dx/r,dy/r,t))
    return o
def pita(q,w0,w1,p=1.):   # jalur dengan lebar berubah, untuk lengan baju dan celana
    s=_bz(q); w=lambda t:w0+(w1-w0)*t**p; k=[(x-dy*w(t),y+dx*w(t)) for x,y,dx,dy,t in s]; r=[(x+dy*w(t),y-dx*w(t)) for x,y,dx,dy,t in s][::-1]; return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in k+r)+'Z',s
def lgn(q,w0=46,w1=96,tangan=1,manset=1,dalam=7):   # lengan jaket lebar. kembali: (lengan, tangan, titik tangan, arah)
    d,s=pita(q,w0,w1,1.1); x,y,dx,dy,_=s[-1]; a=math.degrees(math.atan2(dy,dx))-90; sg=1 if q[0][0]>600 else -1
    isi=''.join(tri(X-DY*o,Y+DX*o,.92,math.degrees(math.atan2(DY,DX))-90+r) for (X,Y,DX,DY,_),o,r in((s[5],-14*sg,8),(s[11],30*sg,-6),(s[16],-46*sg,4)))+ombak(s[20][0],s[20][1],.8,a)
    w_=lambda t:w0+(w1-w0)*t**1.1; A1=[(X-DY*w_(t),Y+DX*w_(t)) for X,Y,DX,DY,t in s]; A2=[(X+DY*w_(t),Y-DX*w_(t)) for X,Y,DX,DY,t in s]; lu,da=(A1,A2) if sg<0 else (A2,A1); gr=lambda p:'M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in p)
    k=kain(d,(q[0][0],q[0][1],q[2][0],q[2][1]),isi,0)+P(gr(lu)+' L'+' '.join(f'{v:.1f}' for v in da[-1]))+P(gr(da[dalam:])); k=k.replace(f'stroke-width="{LW}"',f'stroke-width="{L9}"'); hx,hy=x+dx*30,y+dy*30
    m=G(E(0,0,w1-13,22,PT,15),f'translate({x+dx*4:.1f} {y+dy*4:.1f}) rotate({a:.1f})') if manset else ''
    return k,m+(P(f'M{x+dx*4:.1f} {y+dy*4:.1f} L{hx+dx*6:.1f} {hy+dy*6:.1f}',w=88)+E(hx+dx*8,hy+dy*8,44,42,HK,L9)+P(f'M{x+dx*4:.1f} {y+dy*4:.1f} L{hx+dx*6:.1f} {hy+dy*6:.1f}',w=46,st=HK)+G(P('M-14 -6 q14 -16 32 -4',w=8,st='#67656A'),f'translate({hx+dx*10:.1f} {hy+dy*10:.1f}) rotate({a:.0f})') if tangan else ''),(hx+dx*8,hy+dy*8),a
def kepal(x,y,r=0): return G(E(0,0,42,39,HK,L9)+P('M-8 -20 q24 6 26 26',w=7,st='#5A585B'),f'translate({x:.1f} {y:.1f}) rotate({r})')
def telapak(alas,x,y,r=0,kaca=1):   # (x,y) = pergelangan kaki
    if alas=='sandal': return G(P('M0 -40 V30',w=66)+P('M0 -40 V40',w=30,st=LANGSAT)+gb('sm_sandal_ki',-86,4),f'translate({x} {y}) rotate({r}) scale({kaca} 1)')
    if alas=='bot': return G(G(pp._bottinggi('#6E7F4E',0),'scale(.6) translate(0 -2196)'),f'translate({x} {y}) rotate({r}) scale({kaca} 1)')
    return G(G(pp._telanjang(0),'scale(.6) translate(0 -2200)'),f'translate({x} {y}) rotate({r}) scale({kaca} 1)')
def kk(q,r=0,alas='sandal',w0=92,w1=104,kaca=1):   # satu kaki: celana hitam lebar, pergelangan, alas
    d,s=pita(q,w0,w1); x,y,dx,dy,_=s[-1]; f=telapak(alas,x+dx*26,y+dy*26,r,kaca); c=P(d,HK,w=L9)+P(f'M{s[9][0]:.0f} {s[9][1]:.0f} L{s[19][0]:.0f} {s[19][1]:.0f}',w=13,st='#242325'); return (c+f) if alas=='bot' else f+c
_BR="data:image/png;base64,"+base64.b64encode(open(f'{D_}/bahan/sm_selendang.png','rb').read()).decode()
def _batik(): a=_id(); return f'<defs><pattern id="{a}" width="55" height="204" patternUnits="userSpaceOnUse"><image href="{_BR}" width="55" height="204"/></pattern></defs>',f'url(#{a})'
def selendang(a=0,b=0,y=0):   # a,b = ayunan ujung kiri dan kanan
    d,p=_batik(); return d+P(f'M524 {978+y} Q600 {996+y} 690 {978+y} L696 {1050+y} Q600 {1068+y} 516 {1050+y}Z',p,w=L9)+P(f'M604 {990+y} L{640+b*.4} {1090+y} Q{690+b} {1160+y} {704+b} {1206+y} L{628+b} {1186+y} Q{622+b*.3} {1090+y} 592 {1010+y}Z',p,w=L9)+P(f'M574 {985+y} Q{566+a*.4} {1090+y} {546+a} {1226+y} Q{590+a} {1206+y} {620+a} {1172+y} Q{628+a*.3} {1090+y} 634 {992+y} Q604 {972+y} 574 {985+y}Z',p,w=L9)+P(f'M606 {1000+y} q24 22 10 46',w=14)
def dada(): return P('M528 742 L500 1060 H716 L690 742Z',HK,w=L9)+P('M570 770 Q600 780 646 768 M609 786 V968',w=13,st=PT)+''.join(P(f'M584 {y} H634',w=12,st=PT) for y in(800,850,902,950))+P('M592 772 L598 796 M626 772 L620 796',w=11,st=PT)
def jaket(kb=(0,0,0,0),pj=1.,tutup=0):   # dua sisi jaket. kb = geseran ujung bawah (x kiri, y kiri, x kanan, y kanan)
    a,b,c,d=kb; h=lambda y:760+(y-760)*pj
    ki=f'M536 748 C{470} 760 {424+a*.1} 880 {408+a*.25} {h(1040)} Q{360+a*.6} {h(1150)+b*.5} {298+a} {h(1242)+b} Q{380+a*.95} {h(1292)+b} {470+a*.7} {h(1304)+b*.7} Q{494+a*.35} {h(1100)+b*.3} 544 748Z'
    ka=f'M684 748 C{744} 760 {794+c*.1} 880 {806+c*.25} {h(1040)} Q{850+c*.6} {h(1150)+d*.5} {884+c} {h(1236)+d} Q{820+c*.95} {h(1288)+d} {758+c*.7} {h(1296)+d*.7} Q{722+c*.35} {h(1100)+d*.3} 676 748Z'
    return kain(ki,isi=tri(486,884,.95,4)+tri(452,1010,.95,-6)+tri(440+a*.4,h(1110)+b*.4,.95,-4)+ombak(420+a*.8,h(1200)+b*.85,1.1,-b*.05)+tri(360+a*.9,h(1222)+b*.9,1.,-6)+tri(446+a*.75,h(1262)+b*.8,1.,4))+kain(ka,isi=tri(716,858,.95,-4)+tri(742,962,.95,2)+tri(758+c*.4,h(1078)+d*.4,.95,0)+ombak(790+c*.8,h(1190)+d*.85,1.1,d*.05)+tri(840+c*.9,h(1234)+d*.9,1.,6)+tri(772+c*.7,h(1262)+d*.8,.9,-3))
def jaket_blk(kb=(0,0,0,0),pj=1.):   # punggung jaket
    a,b,c,d=kb; h=lambda y:760+(y-760)*pj; p=f'M520 744 C{456} 760 {420+a*.1} 880 {404+a*.25} {h(1040)} Q{356+a*.6} {h(1150)+b*.5} {298+a} {h(1242)+b} Q{450+(a+c)*.5} {h(1312)+(b+d)*.5} {592+(a+c)*.5} {h(1312)+(b+d)*.5} Q{740+(a+c)*.5} {h(1308)+(b+d)*.5} {886+c} {h(1240)+d} Q{850+c*.6} {h(1150)+d*.5} {800+c*.25} {h(1040)} C{790+c*.1} 880 {748} 760 690 744Z'
    return kain(p,isi=''.join(tri(x+(a if x<600 else c)*k,h(y)+(b if x<600 else d)*k,.98,r) for x,y,r,k in((500,850,-4,0),(640,830,4,0),(730,900,0,0),(450,960,5,0),(570,940,0,0),(690,1010,-3,.1),(500,1070,3,.3),(610,1100,0,.3),(770,1100,4,.4),(410,1160,-5,.7),(700,1190,0,.6),(530,1200,4,.6)))+ombak(400+a*.85,h(1262)+b*.85,1.2)+ombak(600+(a+c)*.45,h(1290)+(b+d)*.45,1.2)+ombak(800+c*.85,h(1258)+d*.85,1.2))+P(f'M596 {h(1130)} L{592+(a+c)*.5} {h(1308)+(b+d)*.5}',w=12)
# ---------------- KEPALA
IK=INK
def wj(mata='biasa',alis='galak',ml='datar',g=0,t=0,x=''):   # isi wajah. Setelan ('biasa','galak','datar') = persis desain final
    c=_id(); o=f'<defs><clipPath id="{c}"><ellipse cx="600" cy="600" rx="196" ry="156"/></clipPath></defs><g clip-path="url(#{c})">'
    o+=f'<ellipse cx="{740+g*.9}" cy="{690+t}" rx="35" ry="23" fill="#F36FA8" opacity=".62" transform="rotate(-8 {740+g*.9} {690+t})"/>'+''.join(P(f'M{a+g*.9} {b+t} L{c_+g*.9} {d+t}',w=11,st='#3C3937') for a,b,c_,d in((412,674,458,659),(428,695,469,682),(446,711,470,703)))
    ex=(520+g,672+g); ey=634+t
    for i,X in enumerate(ex):
        s=-1 if i==0 else 1
        if mata=='biasa': o+=E(X,ey,28,32,IK,0)+E(X+8.4,ey-15.6,8.6,8.6,'#fff',0)
        if mata=='bawah': o+=E(X,ey+8,27,27,IK,0)+P(f'M{X-31} {ey-10} Q{X} {ey-22} {X+31} {ey-10}',w=13)+E(X+7,ey+4,6,6,'#fff',0)
        if mata=='lebar': o+=E(X,ey,38,42,'#fff',12)+E(X,ey+2,13,16,IK,0)
        if mata=='tutup': o+=P(f'M{X-31} {ey+4} Q{X} {ey+22} {X+31} {ey+4}',w=13)
        if mata=='senang': o+=P(f'M{X-31} {ey+12} Q{X} {ey-28} {X+31} {ey+12}',w=14)
        if mata=='rapat': o+=P(f'M{X+s*30} {ey-22} L{X-s*22} {ey+2} L{X+s*30} {ey+24}',w=14)
        if mata=='kosong': o+=E(X,ey,28,32,'#5A5552',9)
        if mata=='basah': o+=E(X,ey,29,34,IK,0)+E(X+8.4,ey-15,10,10,'#fff',0)+E(X-9,ey+14,7,6,'#fff',0)+f'<path d="M{X-28} {ey+22} Q{X} {ey+42} {X+28} {ey+22} L{X+24} {ey+34} Q{X} {ey+48} {X-24} {ey+34}Z" fill="#A9DDF2"/>'
        if mata=='tajam': o+=E(X,ey+4,27,28,IK,0)+f'<path d="M{X+s*44} {ey-44} L{X-s*40} {ey-12} L{X-s*40} {ey-50}Z" fill="{LANGSAT}"/>'+P(f'M{X+s*36} {ey-26} L{X-s*30} {ey-4}',w=12)+E(X+7,ey+2,7,7,'#fff',0)
        if mata=='putih': o+=E(X,ey,30,34,'#FFFDF4',12)
    ay=t; A_={'galak':((458,565),(558.6,607),(637.8,607),(738.6,565)),'marah':((456,566),(564,622),(632,622),(740,566)),'sedih':((462,606),(552,574),(644,574),(734,606)),'naik':((456,560),(554,578),(642,578),(740,560)),'datar':((458,584),(556,590),(640,590),(738,584))}[alis]
    (a,b),(c_,d),(e,f),(h,i)=A_; o+=P(f'M{a+g} {b+ay} L{c_+g} {d+ay} M{e+g} {f+ay} L{h+g} {i+ay}',w=26); mx,my=584+g,723+t
    o+={'datar':P(f'M{mx-42} {my} H{mx+42}',w=18),'miring':P(f'M{mx-36} {my+4} Q{mx+8} {my+8} {mx+40} {my-10}',w=15),'senyum':P(f'M{mx-38} {my-6} Q{mx} {my+20} {mx+38} {my-6}',w=15),'cemberut':P(f'M{mx-36} {my+8} Q{mx} {my-14} {mx+36} {my+8}',w=15),'takut':P(f'M{mx-46} {my} q12 -14 23 0 t23 0 t23 0 t23 0',w=13),
     'teriak':P(f'M{mx-54} {my-30} Q{mx} {my-44} {mx+54} {my-30} Q{mx+48} {my+30} {mx} {my+30} Q{mx-48} {my+30} {mx-54} {my-30}Z','#7B2430',w=14)+P(f'M{mx-44} {my-28} Q{mx} {my-38} {mx+44} {my-28} L{mx+40} {my-14} Q{mx} {my-22} {mx-40} {my-14}Z','#fff',w=6)+P(f'M{mx-24} {my+22} Q{mx} {my+4} {mx+24} {my+22}','#F28A90',w=0),
     'gigit':P(f'M{mx-50} {my-20} H{mx+50} Q{mx+48} {my+18} {mx} {my+18} Q{mx-48} {my+18} {mx-50} {my-20}Z','#fff',w=13)+P(f'M{mx-46} {my-1} H{mx+46} M{mx-20} {my-18} V{my+15} M{mx+20} {my-18} V{my+15}',w=6),'o':E(mx,my-4,16,19,'#7B2430',12),'kecil':P(f'M{mx-16} {my} H{mx+16}',w=15),
     'kunyah':E(mx-70,my-18,34,30,LANGSAT,0)+P(f'M{mx-98} {my-26} q-10 26 16 36 M{mx+98} {my-26} q10 26 -16 36',w=10)+P(f'M{mx-22} {my-6} q11 12 22 0 t22 0',w=13)+E(mx+34,my-16,6,5,'#fff',5)}[ml]
    return o+x+'</g>'
def kp(mata='biasa',alis='galak',ml='datar',g=0,t=0,r=0,dx=0,dy=0,x='',atas=''): X,Y=PX(150,150); return G(gb('sm_kepala',X,Y)+wj(mata,alis,ml,g,t,x)+atas,f'translate({dx} {dy}) rotate({r} 600 750)')
def kp_blk(r=0,dx=0,dy=0):   # kepala dari belakang
    a=cv2.imread(f'{D_}/bahan/sm_topi_belakang.png',-1); X,Y=PX(160,180); X=1200-X-a.shape[1]*.6
    rb=P('M392 470 L362 560 L322 604 L372 606 L346 676 L404 650 L412 724 L462 690 L488 772 L540 712 L590 790 L636 716 L690 774 L716 694 L770 726 L782 652 L842 678 L818 606 L870 600 L832 560 L806 470Z',OR_,w=L9)+P('M470 600 L486 690 M556 590 L566 700 M648 590 L640 700 M738 600 L722 690',w=13,st='#D96A08')
    return G(rb+pp.img('sm_topi_belakang',X,Y,a.shape[1]*.6,a.shape[0]*.6),f'translate({dx} {dy}) rotate({r} 600 750)')
def pz(x,y,r=0,s=1.,balik=0): return G(pp.img('pensil',-761,-61,1523,122),f'translate({x} {y}) rotate({r+90+(180 if balik else 0)}) scale({s})')   # r=0 ujung di atas
PUNGGUNG=pz(596,670,-32.4)
NB=((520,1060),(508,1200),(506,1330)); NA=((694,1060),(706,1200),(712,1330))   # kaki berdiri
def berdiri(alas='sandal'): return kk(NB,0,alas)+kk(NA,0,alas,kaca=-1)
AKI=((512,800),(330,880),(392,1000)); AKA=((702,800),(828,880),(842,1060))   # lengan seperti desain final
S6={}
def sm(judul,adegan,kotak=(-150,40,1500,1500),skala=SK9,tokoh='Semeru'):
    def d(f): S6[f.__name__]=dict(tokoh=tokoh,judul=judul,adegan=adegan,skala=skala,kotak=kotak,fn=f); return f
    return d
def kk2(a,b,c,r=0,alas='sandal',w=(96,88,100),kaca=1):   # kaki dengan lutut tertekuk
    m=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2); d1,_=pita((a,m(a,b),b),w[0],w[1]); d2,s=pita((b,m(b,c),c),w[1],w[2]); x,y,dx,dy,_=s[-1]; f=telapak(alas,x+dx*26,y+dy*26,r,kaca); e=lambda q:E(b[0],b[1],w[1],w[1],HK,q)
    c_=P(d1,HK,w=L9)+P(d2,HK,w=L9)+e(L9)+P(d1,HK,w=0)+P(d2,HK,w=0)+e(0); u=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t); k=u(b,c,.35),u(b,c,.85); c_+=P(f'M{k[0][0]:.0f} {k[0][1]:.0f} L{k[1][0]:.0f} {k[1][1]:.0f}',w=13,st='#242325'); return c_+f if alas=='bot' else f+c_
def sila(alas='sandal',y=1230):   # duduk bersila
    t=lambda x,r,k:telapak(alas,x,y+92,r,k); return t(430,-24,-1)+t(770,24,1)+P(f'M500 {y-70} C360 {y-60} 236 {y+20} 262 {y+104} C286 {y+168} 470 {y+150} 600 {y+132} C730 {y+150} 914 {y+168} 938 {y+104} C964 {y+20} 840 {y-60} 700 {y-70}Z',HK,w=L9)+P(f'M600 {y+132} Q560 {y+60} 470 {y+36} M600 {y+132} Q640 {y+60} 730 {y+36} M330 {y+90} Q380 {y+20} 460 {y}  M870 {y+90} Q820 {y+20} 740 {y}',w=12,st='#1E1D1F')
def sosok(kaki_,q1,q2,kep=None,lean=0,kb=(0,0,0,0),sb=(0,0),z=(1,1),blk='',pegang='',depan='',bl0='',pv=(600,1060),d=(0,0),pj=1.,kd=0,w1=(96,96),blkg=0,atasb=''):
    """Susun satu pose. z: 0 lengan di belakang badan, 1 di depan badan, 2 di depan kepala. pegang: benda di antara lengan dan jari. kd=1 kepala di depan benda. blkg=1 tampak belakang"""
    kep=kep if kep is not None else kp(); A_=[lgn(q,w1=w) if q else ('','',0,0) for q,w in((q1,w1[0]),(q2,w1[1]))]; pil=lambda n,j:''.join(A_[i][j] for i in(0,1) if z[i]==n)
    o=blk+pil(0,1)*(blkg)+pil(0,0)+pil(0,1)*(1-blkg)+((jaket_blk(kb,pj)) if blkg else dada()+selendang(*sb)+jaket(kb,pj))+atasb+pil(1,0)+(kep if not kd else '')+pegang+pil(1,1)+(kep if kd else '')+pil(2,0)+depan+pil(2,1)
    return G(bl0,f'translate({d[0]} {d[1]}) rotate({lean} {pv[0]} {pv[1]})')+kaki_+G(o,f'translate({d[0]} {d[1]}) rotate({lean} {pv[0]} {pv[1]})')
def tapakm(x,y,w=300,h=60,c='#7A5236'): return P(f'M{x-w/2} {y} Q{x-w*.4} {y-h} {x} {y-h*.8} Q{x+w*.42} {y-h*1.05} {x+w/2} {y} Q{x+w*.3} {y+h*.6} {x} {y+h*.5} Q{x-w*.35} {y+h*.6} {x-w/2} {y}Z',c)
# ================================================================ ADEGAN 6 SAMPAI 11
@sm('Melukis di tepi danau',7,(-100,-60,1700,1500))
def sm_lukis():
    q1,q2=((512,800),(470,930),(620,985)),((702,800),(800,900),(872,820)); return sosok(berdiri('bot'),q1,q2,kp('biasa','galak','datar',30,2,3),2,(-10,0,14,-6),pegang=pz(800,870,58),kd=0)
@sm('Kaget melihat garis merah',7,(-250,-160,1650,1650))
def sm_kaget():
    q1,q2=((512,800),(360,900),(250,850)),((702,800),(850,900),(960,850)); return sosok(kk(((520,1060),(490,1200),(470,1330)),0,'bot')+kk(((694,1060),(716,1200),(740,1330)),0,'bot',kaca=-1),q1,q2,kp('lebar','naik','o',22,-10,-5,-6,0),-4,(-30,-16,24,-14),blk=PUNGGUNG)
@sm('Melangkah gagah',8,(-250,-160,1650,1650))
def sm_jalan():
    k=kk2((560,1070),(470,1180),(330,1270),38,'bot')+kk2((660,1070),(800,1130),(810,1310),-8,'bot'); q1,q2=((512,800),(400,900),(520,1010)),((702,800),(850,890),(960,800))
    return sosok(k,q1,q2,kp('tutup','galak','miring',34,-12,-4),4,(-60,-40,-10,10),(-40,-30),blk=PUNGGUNG,z=(1,1))
@sm('Sepatu tertelan lumpur',8,(-250,-160,1650,1720))
def sm_lumpur():
    k=kk(((520,1060),(506,1190),(500,1290)),0,'bot')+tapakm(500,1440,420,70)+kk2((670,1070),(810,1120),(890,1230),-24,'telanjang'); q1,q2=((512,800),(360,860),(250,760)),((702,800),(860,850),(970,740))
    bt=pp._botlepas('#6E7F4E',860,1420,10,.62)+tapakm(880,1500,330,60); return bt+sosok(k,q1,q2,kp('lebar','naik','takut',30,14,4),-5,(-10,-10,40,-40),blk=PUNGGUNG)
@sm('Perut lapar, tanpa alas kaki',8,(-250,-160,1650,1650))
def sm_lapar():
    q1,q2=((512,800),(330,920),(500,1010)),((702,800),(880,920),(716,1010)); g=P('M470 1090 q-40 20 -20 46 q30 24 60 -4 M730 1090 q40 20 20 46 q-30 24 -60 -4',w=12,st='#6F9E4C')
    return sosok(berdiri('telanjang'),q1,q2,kp('bawah','sedih','takut',0,16,0,0,16),0,blk=PUNGGUNG)
@sm('Pensil menyangkut di pintu',9,(-250,-60,1700,1650))
def sm_sangkut():
    k=kk2((540,1080),(450,1180),(360,1310),16,'telanjang')+kk2((670,1080),(760,1190),(730,1320),0,'telanjang',kaca=-1); q1,q2=((512,800),(380,930),(450,1040)),((702,800),(840,930),(760,1040))
    return sosok(k,q1,q2,kp('rapat','galak','gigit',10,8,4,0,14),8,(-40,-30,0,0),(-30,-24),blk=pz(610,800,-86),d=(0,8))
@sm('Coba miring',9,(-300,-160,2100,1750))
def sm_miring():
    q1,q2=((512,800),(380,900),(350,1020)),((702,800),(820,900),(840,1020)); return G(sosok(kk(NB,0,'telanjang')+kk2((690,1070),(800,1140),(850,1270),-20,'telanjang'),q1,q2,kp('bawah','galak','datar',20,6,-8),0,(0,0,40,-30),blk=pz(596,700,-32.4)),'rotate(31 520 1400)')
@sm('Coba jongkok',9,(-250,-60,1700,1600))
def sm_jongkok():
    k=kk2((540,1270),(400,1220),(420,1330),0,'telanjang',(80,84,84))+kk2((680,1270),(810,1220),(790,1330),0,'telanjang',(80,84,84),-1); q1,q2=((512,800),(360,900),(420,1010)),((702,800),(850,900),(790,1010))
    return sosok('',q1,q2,kp('biasa','galak','cemberut',0,4),0,blk=pz(600,700,-44),d=(0,190),pj=.72)+k
PINTU=pp.besar(pp.pintu_(610,690,3,2.02),2.02,1.25)+pz(596,670,-32.4)
@sm('Pintu copot menempel di punggung',9,(-250,-160,1700,1650))
def sm_pintu():
    q1,q2=((512,800),(380,880),(372,1050)),((702,800),(830,880),(838,1050)); return sosok(berdiri('telanjang'),q1,q2,kp('biasa','galak','datar'),0,bl0=PINTU)
@sm('Mau pesan nasi',10,(-250,-160,1700,1650))
def sm_pesan():
    q1,q2=((512,800),(380,880),(372,1050)),((702,800),(860,860),(890,720)); j=P('M890 640 V570',w=54)+P('M890 640 V570',w=20,st=HK); return sosok(berdiri('telanjang'),q1,q2,kp('biasa','galak','kecil',8,0),0,bl0=PINTU,depan=j,z=(1,2))
@sm('Kena centong',10,(-250,-360,1700,1850))
def sm_ketok():
    q1,q2=((512,800),(380,890),(330,1010)),((702,800),(830,890),(880,1010)); ct=G(pp.centong_(0,0,0,1.5),'translate(900 -10) rotate(-68)'); st=''.join(P(f'M{x} {y} l{a} {b}',w=15,st='#F2B632') for x,y,a,b in((560,40,-20,-70),(470,80,-60,-44),(690,30,16,-76),(800,190,70,20)))
    return sosok(berdiri('telanjang'),q1,q2,kp('rapat','sedih','gigit',0,12,-5,0,22),0,bl0=PINTU)+st+ct
def bangku(x=600,y=1130): return P(f'M{x-22} {y} V1400 M{x+22} {y} V1400',w=30)+P(f'M{x-90} 1408 H{x+90}',w=40)+P(f'M{x-90} 1408 H{x+90}',w=16,st='#8C959B')+P(f'M{x-130} {y-20} H{x+130} V{y+34} H{x-130}Z','#C8486A',w=L9)
def piring_(x,y,s=1.,nasi=1): return G(P('M-150 0 H150 Q120 62 60 62 H-60 Q-120 62 -150 0Z','#F4F7F8')+P('M-126 20 H126',w=9,st='#2F6FA8')+(P('M-112 0 C-104 -84 -40 -112 0 -108 C44 -112 104 -84 112 0Z','#FFFDF6')+E(-40,-50,7,4,'#CFC9BC',0)+E(20,-70,7,4,'#CFC9BC',0)+E(50,-30,7,4,'#CFC9BC',0) if nasi else ''),f'translate({x} {y}) scale({s})')
@sm('Makan tiga piring',11,(-150,-60,1700,1600))
def sm_makan():
    k=kk2((540,1080),(440,1140),(450,1290),0,'telanjang',(90,86,90))+kk2((670,1080),(770,1140),(760,1290),0,'telanjang',(90,86,90),-1); q1,q2=((512,800),(360,900),(470,970)),((702,800),(870,900),(790,850))
    sd=P('M770 806 L700 760',w=34)+P('M770 806 L700 760',w=13,st='#C9CDD0')+G(E(0,0,38,24,'#DDE2E5',14)+P('M-22 -8 Q0 -34 24 -8Z','#FFFDF6',w=8),'translate(690 748) rotate(24)'); pr=piring_(1080,1380,.9,0)+piring_(1080,1330,.9,0)+piring_(1080,1280,.9,0)
    return pr+bangku()+sosok(k,q1,q2,kp('senang','galak','kunyah',0,0),0,blk='',pegang=piring_(560,960,.9),depan=sd,z=(1,2),pj=.8)
@sm('Tampak belakang, pamit',11,(-250,-160,1650,1650))
def sm_belakang():
    return sosok(berdiri('sandal'),((512,800),(400,880),(392,1040)),((702,800),(828,880),(842,1040)),kp_blk(),0,blkg=1,z=(1,1),depan=pz(600,820,-32.4))
# ================================================================ ADEGAN 12 SAMPAI 20
def pgg(q1,q2,ges=0,balik=0,s=1.):   # pensil digenggam dua tangan: ujung ke arah tangan kedua
    a,b=lgn(q1)[2],lgn(q2)[2]; dx,dy=b[0]-a[0],b[1]-a[1]; r=math.hypot(dx,dy) or 1; dx/=r; dy/=r; return pz((a[0]+b[0])/2+dx*ges,(a[1]+b[1])/2+dy*ges,math.degrees(math.atan2(dx,-dy))+(180 if balik else 0),s)
def lengkung(cx,cy,r1,r2,a0,a1,c='#FFF3C4',op=.92,w=0,st=INK):   # jejak tebasan berbentuk sabit
    n=30; T=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; k=[(cx+r1*math.cos(t),cy+r1*math.sin(t)) for t in T]; d=[(cx+(r1-(r1-r2)*math.sin(math.pi*(i/n)**.7))*math.cos(t),cy+(r1-(r1-r2)*math.sin(math.pi*(i/n)**.7))*math.sin(t)) for i,t in enumerate(T)][::-1]
    return f'<g opacity="{op}">'+P('M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in k+d)+'Z',c,w=w,st=st)+'</g>'
def percik(x,y,s=1.,n=9,c='#FFD23F',sd=1):   # percikan benturan
    g=random.Random(sd); p=[]; 
    for i in range(2*n): a=i/(2*n)*6.283+.2; r=(g.uniform(120,190) if i%2==0 else 58)*s; p.append((x+math.cos(a)*r,y+math.sin(a)*r))
    return P('M'+' L'.join(f'{a:.0f} {b:.0f}' for a,b in p)+'Z',c,w=L9)+E(x,y,44*s,44*s,'#FFFDF0',0)
def cepat(L,c='#8F8A85',w=14): return ''.join(P(f'M{x} {y} l{a} {b}',w=w,st=c) for x,y,a,b in L)
@sm('Menunduk di depan nisan',12,(-250,-160,1650,1650))
def sm_tunduk(): return sosok(berdiri('sandal'),((512,800),(400,900),(420,1050)),((702,800),(820,900),(800,1050)),kp('bawah','sedih','datar',-8,20,-4,0,18),0,blk=PUNGGUNG)
@sm('Merapikan kancing baju',13,(-250,-160,1650,1650))
def sm_kancing(): return sosok(berdiri('sandal'),((512,800),(350,930),(520,930)),((702,800),(870,930),(690,890)),kp('tajam','galak','datar',0,8,0,0,8),0,(-14,-6,30,-14),blk=PUNGGUNG)
@sm('Mencabut pensil',13,(-300,-260,1750,2000))
def sm_cabut():
    k=kk2((540,1070),(440,1170),(380,1300),12)+kk2((670,1070),(780,1180),(820,1310),-10,kaca=-1); q1,q2=((512,800),(330,860),(300,700)),((702,800),(850,900),(890,1000)); h=lgn(q1)[2]
    return sosok(k,q1,q2,kp('tajam','galak','datar',-14,4,4),3,(-50,-40,60,-50),(-40,-36),blk=pz(h[0]+190,h[1]+250,-37),z=(2,1))
@sm('Menebas',14,(-600,-260,2650,1800))
def sm_tebas():
    k=kk2((540,1070),(390,1150),(270,1290),22)+kk2((670,1070),(830,1130),(900,1290),-20,kaca=-1); q1,q2=((512,800),(620,960),(800,900)),((702,800),(850,850),(960,780))
    return lengkung(600,980,1130,860,-165,-24,'#FFE27A',.95,L9)+lengkung(600,980,1090,940,-150,-30,'#FFFBE6',1.)+sosok(k,q1,q2,kp('tajam','marah','teriak',30,2,8,14),10,(-150,-90,-60,-30),(-120,-90),pegang=pgg(q1,q2,360),z=(1,1))
@sm('Menahan linggis',14,(-500,-420,2200,1950))
def sm_tahan():
    k=kk2((540,1080),(410,1160),(370,1300),8)+kk2((670,1080),(800,1160),(840,1300),-8,kaca=-1); q1,q2=((512,790),(320,760),(270,560)),((702,790),(900,740),(960,520))
    return sosok(k,q1,q2,kp('rapat','marah','gigit',0,6,-3,0,34),-3,(-60,-30,70,-40),blk='',pegang=pgg(q1,q2,40),z=(2,2),d=(0,14))+percik(1160,470,1.15,9)+cepat([(1060,230,-30,-100),(1260,240,60,-90),(1390,400,110,-30),(1380,600,100,40)],'#FFB000')
@sm('Terpental',14,(-850,-300,2500,1850))
def sm_pental():
    k=kk2((540,1070),(420,1110),(250,1050),70)+kk2((670,1070),(700,1210),(560,1300),40,kaca=-1); q1,q2=((512,800),(360,740),(230,620)),((702,800),(860,730),(1000,620))
    return cepat([(1090,420,150,-76),(1120,640,170,-40),(1110,860,160,-6),(1040,1080,150,30)])+G(sosok(k,q1,q2,kp('rapat','sedih','teriak',-14,0,-12,0,0),0,(60,-130,150,-150),(80,60),z=(1,1)),'rotate(-28 600 950)')+pz(70,1010,-68,.86)
@sm('Menahan atap gua, lutut masuk ke batu',15,(-500,-420,2200,1950))
def sm_atap():
    k=kk2((540,1130),(420,1230),(440,1330),0,w=(94,92,96))+kk2((670,1130),(800,1220),(780,1330),0,kaca=-1,w=(94,92,96)); q1,q2=((512,790),(330,740),(300,540)),((702,790),(890,740),(910,540))
    rt=P('M120 1500 L170 1392 L300 1362 L380 1300 L470 1340 L600 1312 L720 1344 L820 1300 L900 1360 L1050 1386 L1110 1500Z','#5A5452',w=L9)+P('M300 1362 L340 1430 M600 1312 L570 1400 L610 1450 M900 1360 L870 1430',w=12)
    bt=P('M-120 330 L20 180 L-20 20 L190 -120 L420 -60 L640 -170 L860 -80 L1090 -130 L1270 30 L1240 200 L1340 330 L1060 390 L840 350 L620 400 L380 352 L160 396Z','#6B6462',w=L9)+P('M190 -120 L240 60 L160 190 M640 -170 L600 20 L720 150 M1090 -130 L1040 60 L1120 210 M240 60 L420 110 M600 20 L460 -10',w=13,st='#3B3634')
    return bt+sosok(k,q1,q2,kp('rapat','marah','gigit',0,8,0,0,40),0,(-26,-20,26,-20),pegang=pz(606,444,90),z=(2,2),d=(0,60),pj=.92)+rt
@sm('Memakai penghapus',16,(-300,-460,2050,1950))
def sm_hapus():
    q1,q2=((512,800),(440,990),(700,990)),((702,800),(1010,850),(980,650)); h=lgn(q2)[2]
    d=''.join(P(f'M{x} {y} q{a} {b} {2*a} 0',w=18,st='#F6A6B8') for x,y,a,b in((560,-300,60,-46),(640,-390,70,-40),(1010,-330,60,-40),(1090,-220,56,-30)))+''.join(E(x,y,r,r*.7,'#F27B94',8) for x,y,r in((620,-170,17),(700,-250,12),(1130,-110,15),(1060,-20,11),(560,-90,10)))
    return sosok(kk2((540,1070),(440,1180),(400,1310),10)+kk2((670,1070),(780,1180),(810,1310),-10,kaca=-1),q1,q2,kp('tajam','marah','gigit',18,-6,6),4,(-60,-50,60,-60),(-50,-40),pegang=pgg(q1,q2,270,1),z=(1,2))+G(d,'translate(170 40)')
@sm('Satu kenangan hilang',16,(-250,-160,1650,1650))
def sm_hampa(): return sosok(berdiri('sandal'),((512,800),(410,900),(412,1070)),((702,800),(810,900),(808,1070)),kp('kosong','sedih','kecil',0,8,6,0,14),0,blk='')
@sm('Meraba dinding',17,(-250,-160,1850,1650))
def sm_raba():
    q1,q2=((512,800),(400,910),(420,1050)),((702,800),(900,830),(1080,700)); h=lgn(q2)[2]; j=''.join(P(f'M{h[0]} {h[1]} L{h[0]+a} {h[1]+b}',w=48) for a,b in((26,-66),(58,-44),(70,-8),(-14,-64)))+''.join(P(f'M{h[0]} {h[1]} L{h[0]+a} {h[1]+b}',w=20,st=HK) for a,b in((26,-66),(58,-44),(70,-8),(-14,-64)))
    return sosok(berdiri('sandal'),q1,q2,kp('biasa','sedih','datar',42,-8,3),2,(0,0,26,-14),depan=j,z=(1,1),blk=PUNGGUNG)
@sm('Ingat semuanya',17,(-250,-160,1650,1650))
def sm_ingat(): return sosok(berdiri('sandal'),((512,800),(360,900),(440,1000)),((702,800),(860,900),(780,1000)),kp('basah','marah','gigit',0,4,0,0,6),0,(-40,-46,50,-50),(-30,-30),blk=PUNGGUNG)
@sm('Jurus Gambar Ulang',18,(-500,-760,2200,2250))
def sm_jurus():
    k=kk2((540,1080),(400,1180),(330,1320),14)+kk2((670,1080),(810,1180),(880,1320),-14,kaca=-1); q1,q2=((512,800),(440,990),(700,980)),((702,800),(1000,800),(930,580))
    T_=lambda s:G(s,'translate(150 0)'); gr=P('M930 1420 C980 1100 1130 900 1080 560 C1040 260 1190 60 1130 -260 L1100 -640',w=74,st='#FFB000')+P('M930 1420 C980 1100 1130 900 1080 560 C1040 260 1190 60 1130 -260 L1100 -640',w=36,st='#FFF3B0')
    dn=daunjati(1180,300,60,.62)+daunjati(1010,60,-50,.54,'#7DB356')+daunjati(1210,-190,64,.58)+daunjati(1040,-330,-46,.5,'#7DB356')+daunjati(1130,620,58,.5)
    return T_(gr+dn)+sosok(k,q1,q2,kp('tajam','marah','teriak',24,-8,6,0,-6),4,(-150,-130,150,-150),(-110,-100),pegang=pgg(q1,q2,330),z=(1,2))
@sm('Di pucuk tertinggi, melihat ke bawah',18,(-350,-260,1900,1800))
def sm_pucuk():
    q1,q2=((512,800),(350,890),(420,1020)),((702,800),(890,890),(780,1010)); return sosok(kk(((548,1060),(520,1190),(500,1310)),6)+kk2((670,1060),(760,1130),(740,1290),-6,kaca=-1),q1,q2,kp('bawah','galak','senyum',18,18,6,6,10),3,(-190,-110,-90,-60),(-150,-110),blk=PUNGGUNG,z=(1,1))
@sm('Melompat menyerang',19,(-650,-500,2200,2050))
def sm_lompat():
    k=kk2((540,1070),(400,1100),(300,1230),50)+kk2((670,1070),(830,1050),(800,1210),14,kaca=-1); q1,q2=((512,790),(300,850),(230,650)),((702,790),(640,990),(400,880))
    return cepat([(60,1330,-80,130),(230,1420,-70,130),(1020,1380,40,140),(820,1430,20,130)])+G(sosok(k,q1,q2,kp('tajam','marah','teriak',26,10,8,8,26),0,(-190,-60,-70,40),(-160,-60),pegang=pgg(q2,q1,330),z=(2,1)),'rotate(12 600 950)')
@sm('Tebasan terakhir',19,(-700,-360,2700,2400))
def sm_akhir():
    k=kk2((540,1080),(380,1130),(210,1250),30)+kk2((670,1080),(840,1160),(800,1310),0,kaca=-1); q1,q2=((512,800),(500,980),(690,1040)),((702,800),(860,930),(900,1080))
    return lengkung(560,820,1130,820,-172,34,'#FFE27A',.95,L9)+lengkung(560,820,1090,900,-150,26,'#FFFBE6',1.)+sosok(k,q1,q2,kp('tajam','galak','datar',26,10,10,16,6),14,(-200,-130,-130,-70),(-170,-130),pegang=pgg(((512,800),(500,980),(690,1010)),q2,380),z=(1,1))
def kertas(x,y,r=0,s=1.): return G(P('M-150 -104 L-60 -112 L-44 -96 L60 -110 L148 -100 L156 -20 L140 0 L150 104 L40 112 L20 98 L-90 110 L-156 100 L-146 20 L-158 0Z','#E9D9B4')+P('M-150 -104 L-60 -112 L-44 -96 L60 -110 L148 -100 L156 -20',w=20,st='#4A3A2C')+''.join(P(f'M-110 {-60+i*30} H{70-i*22}',w=8,st='#8C7A58') for i in range(3))+P('M20 60 H120',w=8,st='#8C7A58'),f'translate({x} {y}) rotate({r}) scale({s})')
PENA=lambda tx,ty,r=214:pz(tx-761*math.sin(math.radians(r)),ty+761*math.cos(math.radians(r)),r)   # pensil besar dengan ujung di (tx,ty)
@sm('Mengarsir kertas hangus',20,(-250,-60,1950,1650))
def sm_arsir():
    q1,q2=((512,990),(340,1130),(430,1240)),((702,990),(930,1050),(850,1150)); at=P('M640 1320 l24 -30 l16 30 l22 -28 l18 26 l20 -24',w=12,st=ARANG); a,b=lgn(q1),lgn(q2)
    return sosok('',None,None,kp('bawah','galak','datar',14,20,3,0,10),0,(-20,0,20,0),d=(0,190),pj=.70)+sila()+kertas(600,1330,-3,1.12)+at+a[0]+a[1]+b[0]+PENA(752,1318)+b[1]
@sm('Menulis di Buku Nama',20,(-250,-60,1950,1650))
def sm_tulis():
    q1,q2=((512,990),(330,1130),(400,1250)),((702,990),(930,1050),(850,1150)); a,b=lgn(q1),lgn(q2); isi=''.join(P(f'M-170 {-36+i*26} h{110-i*18}',w=8,st='#8C7A58') for i in range(3))+P('M44 -10 q26 -16 52 0 t44 0',w=9,st=ARANG)
    return sosok('',None,None,kp('bawah','galak','senyum',14,20,3,0,10),0,(-20,0,20,0),d=(0,190),pj=.70)+sila()+bukubuka(600,1320,1.12,isi)+a[0]+a[1]+b[0]+PENA(752,1318)+b[1]
@sm('Kepala: berkedip',20,(-150,40,1500,1500))
def sm_kedip(): return kp('tutup','galak','datar')
