import sys,os,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0,str(_K/'kode')); os.makedirs(_K/'hasil',exist_ok=True); os.chdir(_K/'hasil')   # semua hasil masuk folder hasil/
from bunyi import *
P=Pita(16.0); t,r=P.t,P.r; hdp=1-P.lap(7.8,10.9); mti=P.lap(10.9,11.6)
for c in(0,1):                                                                  # dunia hidup: air, angin halus, jangkrik. Dunia mati: angin saja
    P.L[:,c]+=bp(r.normal(size=P.n),180,700)*(.030+.016*np.sin(t*.7+c))*(1+.9*mti)+bp(r.normal(size=P.n),350,1100)*.012*(1+np.sin(t*2.1+c*2))*hdp+bp(r.normal(size=P.n),500,1500)*.030*mti*(.6+.4*np.sin(t*1.7+c))
for f,p,s in((4300,-.7,0),(4750,.7,.37)): e=np.convolve((np.sin(2*np.pi*(t+s)*1.35)>.25)*(.5+.5*np.sin(2*np.pi*t*31)),np.ones(300)/300,'same'); P.taruh(np.sin(2*np.pi*f*t)*e*.0045*hdp,0,1,p)
for a,b,ch in((0,3.7,[57,64,67,71]),(3.7,3.9,[53,60,64,69])): P.taruh(bantal(ch,b),a,.95)
for a,m,g in((.25,76,.8),(.7,79,.7),(1.15,83,.6),(2.3,81,.55),(3.3,76,.6),(3.75,72,.55),(4.6,79,.55),(5.1,76,.5),(5.6,72,.45)):
    for q,(dt,gg) in enumerate(((0,1),(.36,.28),(.72,.11))): P.taruh(marimba(m),a+dt,g*.060*gg,(-.6,.6,-.3)[q])
for a,m in((.9,76),(2.0,79)): P.taruh(suling(m,1.1,m),a,.018,.25)
x=u(2.3); P.taruh(np.sin(2*np.pi*(41*x+3*x**2))*np.clip(x/1.6,0,1)*np.clip((2.3-x)/.25,0,1),5.6,.13); P.taruh(bp(r.normal(size=len(x)),90,420)*np.clip(x/2,0,1)**2,5.5,.12)   # bayangan besar mendekat
JL=[7.80,7.93,8.05,8.17,8.29,8.41,8.52,8.62,8.71,8.80],[8.93,9.04,9.15,9.27,9.38,9.50,9.60,9.70],[9.98,10.10,10.23,10.36,10.49,10.62,10.74,10.86]
for k,S in enumerate(JL):
    P.taruh(dentum(66-6*k),S[0]-.10,.36); P.taruh(gong(40-2*k,2.4),S[0]-.06,.030)
    for i,(a,b) in enumerate(zip(S,S[1:])): P.taruh(gosok(b-a+.05,r,i%2),a,.17 if a>(8.56,9.49,10.83)[k] else .066,(-.5,.5)[i%2]*.7)      # pelan selama katanya diucapkan
P.L*=np.where((t>10.92)&(t<11.7),.35+.65*np.clip((t-11.3)/.4,0,1),1)[:,None]                                                # hening sesudah namanya hilang
for a,m,d,g in((11.35,64,1.5,.030),(12.75,60,1.0,.028),(13.75,67,.75,.034),(14.4,69,1.55,.036)): P.taruh(suling(m,d,m),a,g,-.2)
P.taruh(bantal([45,52,57],2.4),11.3,.8); P.taruh(bantal([53,60,64,69],1.4,.7,1.2),14.0,1.05)
x=u(2.0); P.taruh(bp(r.normal(size=len(x)),260,1400)*np.sin(np.pi*x/2.0)**1.5,13.3,.16,.3)
for a,g in((13.75,.20),(14.2,.17),(14.65,.14),(15.1,.12)): y=u(.22); P.taruh(bp(r.normal(size=len(y)),200,1500)*np.exp(-y*20)+.5*np.sin(2*np.pi*85*y)*np.exp(-y*26),a,g,.2)       # langkah di rumput
P.taruh(marimba(76),15.25,.045); P.taruh(marimba(69),15.55,.035)
L=gaung(P.L)*(np.clip(t/.3,0,1)*np.clip((16-t)/.12,0,1))[:,None]; campur(L,str(_K/'episode/01/suara/klip-01.wav'),'suara1.wav',16.0,turun=.6)
