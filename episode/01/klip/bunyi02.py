"""Bunyi klip 2: ceria waktu kenalan, sepi di lukisan tahunan, gelap sesudah gunungnya merah"""
import sys,os,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0,str(_K/'kode')); os.makedirs(_K/'hasil',exist_ok=True); os.chdir(_K/'hasil')   # semua hasil masuk folder hasil/
from bunyi import *
P=Pita(33.0,7); t,r=P.t,P.r
def pluk(d=.09,f=520): x=u(d+.05); return np.sin(2*np.pi*(f*x+900*x**2))*np.exp(-x*34)*np.clip(x/.002,0,1)
def kertas(d,a=900,b=6500): x=u(d); return bp(r.normal(size=len(x)),a,b)*np.sin(np.pi*x/d)**.7*(.7+.3*np.sin(2*np.pi*23*x))
def goreskan(a,b,g=.10):                                                       # ujung pensil di kertas
    x=u(b-a); P.taruh(bp(r.normal(size=len(x)),1500,5200)*(.55+.45*np.abs(np.sin(2*np.pi*4.6*x)))*np.clip(x/.03,0,1)*np.clip((b-a-x)/.04,0,1),a,g,.15)
def kayu(g_f=210): x=u(.25); return np.sin(2*np.pi*g_f*x)*np.exp(-x*28)+bp(r.normal(size=len(x)),700,3000)*np.exp(-x*60)*.9
# 1-3. kenalan: marimba ringan, tempo tetap
for i,a in enumerate(np.arange(0,10.7,.36)):
    if 9.0<a<9.45: continue
    P.taruh(marimba((60,67,64,67,62,67,65,67)[i%8]-(0 if (i//8)%2==0 else 2)),a,.034 if i%2 else .046,(-.4,.4)[i%2])
    if i%4==0: P.taruh(marimba((48,46)[(i//8)%2],1.2),a,.075)
for a,m in((.05,72),(.17,76),(.29,79),(.42,84)): P.taruh(marimba(m),a,.075)
P.taruh(dentum(70,.6),.30,.30); P.taruh(kertas(.22),.40,.16,-.4); P.taruh(kayu(330),.62,.10,-.4); P.taruh(kayu(380),.82,.08,-.4)
P.taruh(kertas(.20),1.62,.14); P.taruh(kayu(170),1.98,.20,.2); x=u(.55); P.taruh(bp(r.normal(size=len(x)),300,2600)*np.sin(np.pi*x/.55)**2,3.45,.22)
for a,m in((4.12,72),(4.64,76),(5.20,69)): P.taruh(pluk(),a,.13); P.taruh(marimba(m),a+.03,.07)
P.taruh(marimba(63),5.42,.055); 
P.taruh(kertas(.28),6.20,.24); goreskan(6.30,8.02); P.taruh(pluk(.06,900),8.05,.05)
goreskan(9.42,10.0,.06); 
for m,g in((57,.05),(63,.045),(69,.03)): P.taruh(marimba(m,2.2),9.92,g*1.1)
P.taruh(gong(43,2.2),9.92,.028); P.taruh(kayu(300),10.10,.07); P.taruh(pluk(.05,1100),10.12,.05,.5); P.taruh(pluk(.05,1250),10.26,.05,.7)
# 4. lukisan tahunan: jatuh satu-satu, makin cepat, lalu sepi
P.taruh(kertas(.28),10.96,.20)
for i,a in enumerate((11.12,11.62,12.08,12.50,12.88,13.24,13.58,13.92)): P.taruh(kayu(150+9*i),a,.24,(-.3,.3)[i%2]); P.taruh(kertas(.12),a-.10,.10); P.taruh(marimba((60,62,64,65,67,69,71,72)[i]),a,.060)
P.taruh(suling(76,1.3,3),14.45,.030,-.2); P.taruh(suling(71,.9,4),15.25,.022,-.2); P.taruh(pluk(.07,430),14.88,.10)
for a,b,ch,g in((11.0,3.4,[60,64,67],.45),(14.3,1.6,[57,64,69],.7)): P.taruh(bantal(ch,b,.8,1.2),a,g)
# 5. gunungnya digambar
P.taruh(kertas(.28),15.98,.20); P.taruh(bantal([50,57,62],4.6,1.6,1.),16.1,.85)
for a in(17.35,17.75,18.12): x=u(.3); P.taruh(np.sin(2*np.pi*58*x)*np.exp(-x*15),a,.24); P.taruh(np.sin(2*np.pi*52*x)*np.exp(-x*17),a+.16,.16)
goreskan(18.55,20.05,.15); goreskan(20.05,20.22,.10); goreskan(20.2,20.36,.10); P.taruh(suling(74,.9,8),18.9,.022,.2); P.taruh(suling(77,.8,9),19.75,.024,.2)
# 6. merah
x=u(.5); P.taruh(bp(r.normal(size=len(x)),300,3000)*(x/.5)**3,20.48,.16)
P.taruh(dentum(58,1.6),20.98,.62); P.taruh(gong(33,5.),20.98,.115); P.taruh(gong(39,4.),20.99,.05)
for f in(34,34.09,46.5): x=u(12.); P.taruh(np.sin(2*np.pi*hz(f)*x)*np.clip(x/1.2,0,1)*np.clip((12-x)/2.5,0,1)*(1+.3*np.sin(2*np.pi*1.05*x)),21.0,.040)
P.taruh(dentum(84,.5),21.72,.32); P.taruh(marimba(87,1.2),21.74,.035)
# 7. garis naik ke makam
goreskan(22.72,24.95,.13)
for i,a in enumerate(np.linspace(22.75,24.7,9)): P.taruh(marimba((45,46,48,50,51,53,55,57,58)[i]),a,.055,(-.3,.3)[i%2])
P.taruh(dentum(50,1.4),24.82,.55); P.taruh(gong(31,4.),24.82,.10); P.taruh(kayu(120),24.84,.22); P.taruh(bantal([45,51,57],2.2,.5,1.),24.9,.7)
for a in(25.9,26.9): x=u(.35); P.taruh(np.sin(2*np.pi*50*x)*np.exp(-x*13),a,.26); P.taruh(np.sin(2*np.pi*46*x)*np.exp(-x*15),a+.2,.17)
goreskan(27.75,29.25,.12); x=u(2.2); P.taruh(bp(r.normal(size=len(x)),60,240)*np.sin(np.pi*x/2.2),27.7,.42); P.taruh(gong(34,3.),27.8,.05)
# 8. malam
for f,p,s in((4300,-.7,0),(4750,.7,.37)): e=np.convolve((np.sin(2*np.pi*(t+s)*1.35)>.25)*(.5+.5*np.sin(2*np.pi*t*31)),np.ones(300)/300,'same'); P.taruh(np.sin(2*np.pi*f*t)*e*.0065*P.lap(29.9,30.3),0,1,p)
for c in(0,1): P.L[:,c]+=bp(r.normal(size=P.n),200,1000)*.030*P.lap(29.8,30.3)*(.7+.3*np.sin(t*1.6+c))
P.taruh(bantal([45,52,57,60],2.4,.5,.7),29.92,.95); P.taruh(suling(69,1.0,6),30.95,.030,-.2); P.taruh(suling(72,.9,7),31.85,.034,-.2)
for a,g in((30.1,.22),(30.42,.20),(30.74,.18),(31.07,.16),(31.39,.145),(31.71,.13),(32.03,.115),(32.36,.10),(32.68,.09)): y=u(.22); P.taruh(bp(r.normal(size=len(y)),200,1500)*np.exp(-y*20)+.5*np.sin(2*np.pi*85*y)*np.exp(-y*26),a,g,-.2)
L=gaung(P.L)*(np.clip(t/.03,0,1)*np.clip((33-t)/.10,0,1))[:,None]; campur(L,str(_K/'episode/01/suara/klip-02.wav'),'suara2.wav',33.0,turun=.55)
