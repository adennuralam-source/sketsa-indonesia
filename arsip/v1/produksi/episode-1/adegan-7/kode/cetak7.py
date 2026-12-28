"""Cetak potongan adegan 7 ke pose/, plus pose/adegan7.json (letak potongan). Pakai: python3 cetak7.py [bagian jumlah] ; 4 proses: for i in 0 1 2 3; do python3 cetak7.py $i 4 & done; wait"""
import sys,os,json; from playwright.sync_api import sync_playwright; import pose7 as p7
F=os.path.abspath('../font/londrina-solid-latin-900-normal.woff2'); D=p7.A7; J='pose/adegan7.json'; i0,m=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,1); saring=sys.argv[3:]; json.dump({n:dict(kotak=list(v['kotak'])) for n,v in D.items()},open(J+f'.{i0}','w')); os.replace(J+f'.{i0}',J)
pil=[n for n in D if not saring or any(n.startswith(s) for s in saring)][i0::m]
def flt(x,y,w,h): return f'<filter id="w" x="{x}" y="{y}" width="{w}" height="{h}" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="9" result="m"/><feDisplacementMap in="d" in2="m" scale="4.5"/></filter>'
def lapis(s): return ''.join((t.split('<!--/polos-->')[0]+(f'<g filter="url(#w)">{t.split("<!--/polos-->")[1]}</g>') if i else f'<g filter="url(#w)">{t}</g>') for i,t in enumerate(s.split('<!--polos-->')))   # sama dengan cetakpose.py
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page()
    for n in pil:
        x,y,w,h=D[n]['kotak']; z=D[n]['z']; W,H=round(w*z),round(h*z); g.set_viewport_size(dict(width=W,height=H)); f=f'_{os.getpid()}.html'
        open(f,'w').write(f'<!doctype html><meta charset=utf8><style>@font-face{{font-family:Londrina;src:url(file://{F})}}*{{margin:0}}body{{background:transparent;overflow:hidden}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="{x} {y} {w} {h}">{flt(x,y,w,h)}{lapis(D[n]["fn"]())}</svg>')
        g.goto('file://'+os.path.abspath(f)); g.evaluate('document.fonts.ready'); g.wait_for_timeout(60); g.screenshot(path=f'pose/{n}.png',omit_background=True); os.remove(f)
    b.close(); print(len(pil),'gambar')
