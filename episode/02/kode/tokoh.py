"""Semua tokoh Episode 2 dengan setelan lengan dan warnanya."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from latar import *
def semua(grade=None,k3d=False):
    g=grade; return dict(sm=Semeru(grade=g),sb=Semeru(grade=g,belakang=True),mt=Tokoh('mt','#7FA3BC','#8F5B3A',.9,grade=g),jr=Tokoh('jr','#7C848C','#DDA56B',1.62,L=120,grade=g,benih=2),bt=Tokoh('bt','#6B3FA0','#C08552',1.28,L=92,ubin='ubin_bunga',grade=g,benih=1),t1=Tokoh('t1','#C96F4A','#C08552',.95,grade=g,benih=3),t2=Tokoh('t2','#F0C04A','#DDA56B',.95,grade=g,benih=4),t3=Tokoh('t3','#5E8C61','#8F5B3A',1.02,grade=g,benih=5))
CENTONG=lru_cache(None)(lambda:Gbr(TOK+'centong.png',j=(80*Q,280*Q),skala=1/Q))
def panggul(L,a,b): karung(L,(a[0]+b[0])/2,(a[1]+b[1])/2+30,.62,.12,byg=False)                       # karung dipanggul
