# Cetak pose/properti jadi PNG transparan: python3 cetakpose.py [modul:]nama ... (tanpa nama = semua)
import sys,os,importlib; from playwright.sync_api import sync_playwright
F=os.path.abspath('../font/londrina-solid-latin-900-normal.woff2'); os.makedirs('pose',exist_ok=True)
mod=importlib.import_module(sys.argv[1]); D=getattr(mod,sys.argv[2]); pil=sys.argv[3:] or list(D); Z=1300/1500
def flt(x,y,w,h): return f'<filter id="w" x="{x}" y="{y}" width="{w}" height="{h}" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="9" result="m"/><feDisplacementMap in="d" in2="m" scale="4.5"/></filter>'
# bagian yang diapit <!--polos--> ... <!--/polos--> adalah gambar desain final: dicetak apa adanya, tanpa filter garis goyang
def flc(x,y,w,h): return f'<filter id="w" x="{x}" y="{y}" width="{w}" height="{h}" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="8" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="9" result="m"/><feDisplacementMap in="d" in2="m" scale="7"/></filter>'   # garis Coret, sama dengan cetakcoret.py
def lapis(s): return ''.join((t.split('<!--/polos-->')[0]+(f'<g filter="url(#w)">{t.split("<!--/polos-->")[1]}</g>') if i else f'<g filter="url(#w)">{t}</g>') for i,t in enumerate(s.split('<!--polos-->')))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page()
    for n in pil:
        x,y,w,h=D[n]['kotak']; s=D[n]['fn'](); z=1 if w==1920 else Z; W,H=round(w*z),round(h*z);   # kartu layar penuh dicetak 1920x1080
        g.set_viewport_size(dict(width=W,height=H))
        open(f'_{n}.html','w').write(f'<!doctype html><meta charset=utf8><style>@font-face{{font-family:Londrina;src:url(file://{F})}}*{{margin:0}}body{{background:transparent;overflow:hidden}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="{x} {y} {w} {h}">{(flc if D[n].get('coret') else flt)(x,y,w,h)}{lapis(s)}</svg>')
        g.goto('file://'+os.path.abspath(f'_{n}.html')); g.evaluate('document.fonts.ready'); g.wait_for_timeout(80); g.screenshot(path=f'pose/{n}.png',omit_background=True); os.remove(f'_{n}.html')
    b.close()
