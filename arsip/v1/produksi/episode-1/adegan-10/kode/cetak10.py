"""Cetak potongan adegan 10 ke pose/, plus pose/seri10.json (titik tangan) dan pose/kotak10.json. Pakai: python3 cetak10.py [nama atau awalan ...]"""
import sys,os,json; from playwright.sync_api import sync_playwright; import pose10 as p
from importlib import util
F=os.path.abspath('../font/londrina-solid-latin-900-normal.woff2'); D=p.A10; pil=[n for n in D if not sys.argv[1:] or any(n.startswith(a) for a in sys.argv[1:])]; os.makedirs('pose',exist_ok=True)
def flt(x,y,w,h): return f'<filter id="w" x="{x}" y="{y}" width="{w}" height="{h}" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="9" result="m"/><feDisplacementMap in="d" in2="m" scale="4.5"/></filter>'
if __name__=='__main__':
    json.dump(p.TANGAN,open('pose/seri10.json','w')); json.dump({n:dict(kotak=v['kotak'],z=v['z']) for n,v in D.items()},open('pose/kotak10.json','w'))
    with sync_playwright() as q:
        b=q.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page()
        for n in pil:
            x,y,w,h=D[n]['kotak']; z=D[n]['z']; W,H=round(w*z),round(h*z); g.set_viewport_size(dict(width=W,height=H)); f=f'_{os.getpid()}.html'
            open(f,'w').write(f'<!doctype html><meta charset=utf8><style>@font-face{{font-family:Londrina;src:url(file://{F})}}*{{margin:0}}body{{background:transparent;overflow:hidden}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="{x} {y} {w} {h}">{flt(x,y,w,h)}<g filter="url(#w)">{D[n]["fn"]()}</g></svg>')
            g.goto('file://'+os.path.abspath(f)); g.evaluate('document.fonts.ready'); g.wait_for_timeout(50); g.screenshot(path=f'pose/{n}.png',omit_background=True); os.remove(f)
        b.close(); print(len(pil),'gambar')
