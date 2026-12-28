"""Cetak potongan adegan 6 ke pose/, plus pose/adegan6.json (letak, skala, dan jalur goresan)."""
import sys,os,json; from playwright.sync_api import sync_playwright; import pose06 as p6
F=os.path.abspath('../font/londrina-solid-latin-900-normal.woff2'); D=p6.A6; pil=sys.argv[1:] or list(D); J='pose/adegan6.json'
def flt(x,y,w,h): return f'<filter id="w" x="{x}" y="{y}" width="{w}" height="{h}" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="9" result="m"/><feDisplacementMap in="d" in2="m" scale="4.5"/></filter>'
JS="()=>[...document.querySelectorAll('svg path,svg ellipse')].map(e=>{const L=e.getTotalLength(),n=Math.max(2,Math.ceil(L/5)),m=e.getCTM(),o=[];for(let i=0;i<=n;i++){const p=e.getPointAtLength(L*i/n).matrixTransform(m);o.push([+p.x.toFixed(1),+p.y.toFixed(1)])}return o})"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(); R=json.load(open(J)) if os.path.exists(J) else {}
    for n in pil:
        x,y,w,h=D[n]['kotak']; z=D[n]['z']; W,H=round(w*z),round(h*z); g.set_viewport_size(dict(width=W,height=H)); f=f'_{os.getpid()}.html'
        open(f,'w').write(f'<!doctype html><meta charset=utf8><style>@font-face{{font-family:Londrina;src:url(file://{F})}}*{{margin:0}}body{{background:transparent;overflow:hidden}}svg{{display:block}}</style><svg width="{W}" height="{H}" viewBox="{x} {y} {w} {h}">{flt(x,y,w,h)}<g filter="url(#w)">{D[n]["fn"]()}</g></svg>')
        g.goto('file://'+os.path.abspath(f)); g.evaluate('document.fonts.ready'); g.wait_for_timeout(60); g.screenshot(path=f'pose/{n}.png',omit_background=True); os.remove(f); R[n]=dict(kotak=[x,y,w,h])
    if 's6_muka_garis' in pil: g.set_content('<style>*{margin:0}</style><svg width="2000" height="2000">'+''.join(p6.GARIS)+'</svg>'); R['goresan']=g.evaluate(JS)
    json.dump(R,open(J+f'.{os.getpid()}','w')) if os.environ.get('PISAH') else json.dump(R,open(J,'w')); b.close(); print(len(pil),'gambar')
