"""Titik-titik jalur tiap goresan arang (satuan gambar), dipakai adegan2.py supaya coretan muncul mengikuti tangan. Hasil: pose/goresan.json"""
import json; from playwright.sync_api import sync_playwright; from pose2 import GORES
JS="()=>[...document.querySelectorAll('svg path,svg ellipse')].map(e=>{const L=e.getTotalLength(),n=Math.max(2,Math.ceil(L/5)),m=e.getCTM(),o=[];for(let i=0;i<=n;i++){const p=e.getPointAtLength(L*i/n).matrixTransform(m);o.push([+p.x.toFixed(1),+p.y.toFixed(1)])}return o})"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(); R={}
    for n,s in GORES.items(): g.set_content('<style>*{margin:0}</style><svg width="2000" height="2000">'+''.join(s)+'</svg>'); R[n]=g.evaluate(JS); print(n,len(R[n]),sum(map(len,R[n])))
    json.dump(R,open('pose/goresan.json','w')); b.close()
