"""Semeru bersepatu bot tinggi (pilihan B, disetujui Aden 26 Des 2026) untuk film.py. Hasil: ../adegan/semeru_bot.npz
Badan, muka, dan baju diambil utuh dari semeru.npz (desain final). Yang diganti cuma sandalnya."""
import numpy as np,cv2,os; from playwright.sync_api import sync_playwright
import properti as pp
z=np.load('../adegan/semeru.npz'); H,W=z['badan'].shape[:2]; OX,OY=183,74   # geseran potongan desain final di dalam npz
flt='<filter id="w" x="-200" y="-200" width="3200" height="2900" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".013" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="15" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".21" numOctaves="2" seed="9" result="m"/><feDisplacementMap in="d" in2="m" scale="7.5"/></filter>'
c='#6E7F4E'; s=f'<g transform="translate({OX} {OY-32})">{pp._bottinggi(c,pp.XK[0])}{pp._bottinggi(c,pp.XK[1])}</g>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport=dict(width=W,height=H)); g.set_content(f'<!doctype html><style>*{{margin:0}}body{{background:transparent;overflow:hidden}}svg{{display:block}}</style><svg width="{W}" height="{H}">{flt}<g filter="url(#w)">{s}</g></svg>'); g.wait_for_timeout(200); g.screenshot(path='_bot.png',omit_background=True); b.close()
t=cv2.imread('_bot.png',-1).astype(np.float32); os.remove('_bot.png'); t[...,:3]*=t[...,3:]/255; o={}
for k in('badan','kedip'):
    a=z[k].astype(np.float32).copy(); a[2262:]=0; o[k]=(a*(1-t[...,3:]/255)+t).clip(0,255).astype(np.uint8)
np.savez_compressed('../adegan/semeru_bot.npz',pensil=z['pensil'],bot=t[...,3].astype(np.uint8),**o)
y=np.where(t[...,3]>20)[0]; print(H,W,'bot y',y.min(),y.max()); d=np.abs(o['badan'].astype(int)-z['badan'].astype(int)).max(2); d[t[...,3]>0]=0; d[2262:]=0; print('piksel lain yang berubah:',int((d>0).sum()))
def lihat(k): a=o[k].astype(np.float32); pn=z['pensil'].astype(np.float32); a=pn*(1-a[...,3:]/255)+a; return a[...,:3]+(1-a[...,3:]/255)*np.array([200,160,190])
cv2.imwrite('/tmp/kerja/bot.jpg',cv2.resize(np.hstack([lihat('badan'),lihat('kedip')]),None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA))
