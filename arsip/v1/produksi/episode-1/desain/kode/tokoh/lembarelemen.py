"""Susun lembar desain episode 1. Pakai: python3 lembarelemen.py [pose|properti|tulisan|tempat]. Gambar tempat diambil dari ../tempat/jadi"""
import os,sys,cv2,base64,html; from playwright.sync_api import sync_playwright
import pose,properti,tulisan
S=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(S,'../font/'); os.makedirs('potong',exist_ok=True); os.makedirs('lembar',exist_ok=True)
css=f'''@font-face{{font-family:L;src:url(file://{F}londrina-solid-latin-900-normal.woff2);font-weight:900}}@font-face{{font-family:L;src:url(file://{F}londrina-solid-latin-400-normal.woff2);font-weight:400}}
*{{margin:0;box-sizing:border-box}}body{{font-family:L;color:#1A1817;background:#FFF8E8;display:inline-block;padding:44px}}h1{{font-weight:900;font-size:84px;letter-spacing:2px;line-height:1}}p{{font-weight:400;font-size:36px;color:#3B3633;margin:8px 0 26px}}h2{{font-weight:900;font-size:58px;margin:38px 0 16px;line-height:1}}
.k{{display:flex;flex-wrap:wrap;gap:22px}}.c{{border:6px solid #1A1817;border-radius:26px;overflow:hidden;background:#fff}}.g{{display:flex;align-items:flex-end;justify-content:center;padding:18px}}.g.t{{align-items:center}}.n{{border-top:6px solid #1A1817;padding:10px 14px 14px;text-align:center}}.n b{{font-weight:900;font-size:38px;line-height:1.05;display:block}}.n span{{font-weight:400;font-size:27px;line-height:1.15;display:block;color:#3B3633}}img{{display:block}}'''
def pot(n):
    a=cv2.imread(f'pose/{n}.png',-1); m=a[...,3]>20; y=m.any(1).nonzero()[0]; x=m.any(0).nonzero()[0]; a=a[y[0]:y[-1]+1,x[0]:x[-1]+1]; cv2.imwrite(f'potong/{n}.png',a); return a.shape[0],a.shape[1]
def kartu(n,j,k,w,h,bg,lb=None,tengah=0,tanda=0,pad=36):
    H,W=pot(n); s=min((w-12-pad)/W,(h-pad)/H,lb or 9) if pad else max((w-12)/W,h/H); return f'<div class=c style="width:{w}px;{"border-color:#149C90;box-shadow:0 0 0 8px #149C90;" if tanda else ""}"><div class="g{" t" if tengah else ""}" style="height:{h}px;background:{bg};{"" if pad else "padding:0"}"><img src="potong/{n}.png" width="{W*s:.0f}"></div><div class=n><b>{html.escape(j)}</b><span>{html.escape(k)}</span></div></div>'
def lpose():
    P=pose.POSE; o='<h1>POSE EPISODE 1, ADEGAN 1 SAMPAI 5</h1><p>Wajah, baju, dan warna memakai kode tokoh yang sama dengan SEMUA-TOKOH. Perbandingan tingginya juga sama.</p>'
    Z=.375*1500/1300   # skala lembar tokoh: .375 px per satuan gambar
    BS=1.0
    for j,bg,ns in(('ADEGAN 2: ANAK YANG MENGGAMBAR SEMUANYA','#FFE9B8',('sk_gambar','sk_lari','bw_tidur','kr_pohon')),('ADEGAN 3: TOPI YANG KEBESARAN','#D8F1E6',('ib_anyam','bw_jahit','sk_topi','lt_coret','lt_tawa','ib_panggil')),('ADEGAN 4 DAN 5: TIGA MALAM, SATU POHON','#E3E5E8',('sk_takut','kr_angkat','sk_dahan','sk_arang'))):
        # skala semua pose dikunci sama (Z x skala tokoh), jadi lebar kartu yang menyesuaikan
        px={n:pot(n) for n in ns}; q={n:Z*P[n]['skala']*BS for n in ns}; sisa=(1970-22*(len(ns)-1)-sum(px[n][1]*q[n]+48 for n in ns))/len(ns); assert sisa>=0,(j,sisa); h=round(max(px[n][0]*q[n] for n in ns))+44
        o+=f'<h2>{j}</h2><div class=k>'+''.join(kartu(n,P[n]['tokoh'],P[n]['judul']+(f" (adegan\u00a0{P[n]['adegan']})" if 'DAN 5' in j else ''),int(px[n][1]*q[n]+48+sisa),h,bg,q[n]) for n in ns)+'</div>'
    return o+'<p style="margin:26px 0 0">Adegan 1 memakai pose Semeru dan Coret yang sudah final.</p>',2058
def lprop():
    P=properti.PROP; kr=lambda n,w,h,bg,**k:kartu(n,P[n]['judul'],f"Adegan {P[n]['adegan']}",w,h,bg,tengah=1,**k); o='<h1>PROPERTI EPISODE 1</h1><p>Semua digambar 2D bergaris tebal, sama seperti tokohnya.</p>'
    o+='<h2>SEPATU SEMERU</h2><div class=k>'+kr('bot_a',478,620,'#E9E4DC')+kr('bot_b',478,620,'#FFE9B8',tanda=1).replace('Adegan 1, 6, 7, 8','Adegan 1, 6, 7, 8 (usulan)')+kr('kaki_telanjang',478,620,'#E9E4DC')+kr('bot_lumpur',478,620,'#E9E4DC')+'</div>'
    o+='<h2>TRUK</h2><div class=k>'+''.join(kr(n,646,440,b) for n,b in(('truk','#FFE9B8'),('truk_copot','#D8F1E6'),('truk_tambang','#E3E5E8')))+'</div>'
    def baris(j,bg,ns,kol,h): w=(1978-22*(kol-1))//kol; return f'<h2>{j}</h2><div class=k>'+''.join(kr(n,w,h,bg) for n in ns)+'</div>'
    o+=baris('RUMAH DAN DESA','#FFDFCB','topi_setengah tambalan buku_gambar buku_coretan arang_ karung dinding peta'.split(),4,300)
    o+='<h2>PENSIL DAN WARUNG</h2><div class=k>'+kr('pensil',778,300,'#D8F1E6')+''.join(kr(n,378,300,'#D8F1E6') for n in 'centong dompet jam gorengan pintu piring sandal bon'.split())+'</div>'
    o+=baris('LERENG DAN TAMBANG','#E3E5E8','papan nisan lampu linggis linggis_patah batu akar surat buku_nama'.split(),3,360)
    return o,2078
def ltul():
    P=tulisan.TUL; kr=lambda n,w,h,bg,**k:kartu(n,P[n]['judul'],f"Adegan {P[n]['adegan']}",w,h,bg,tengah=1,**k); o='<h1>TULISAN DAN EFEK EPISODE 1</h1><p>Tulisan bunyi cuma muncul di layar, tidak dibacakan narator.</p>'
    o+='<h2>KARTU LAYAR PENUH</h2><div class=k>'+kr('kartu_judul',646,390,'linear-gradient(#262C68,#5C4896,#BE6296,#F68668)')+kr('kartu_jurus',646,390,'#262C68',pad=0)+kr('kartu_akhir',646,390,'linear-gradient(#0B1024,#262C68)')+'</div>'
    o+='<h2>TULISAN BUNYI</h2><div class=k>'+''.join(kr(n,646,360,b) for n,b in(('trang','#5C4896'),('brak','#C9C2B8'),('duar','#5C4896'),('sreet','#F6B07A'),('kruyuk','#FFE9B8'),('tok','#D8F1E6')))+'</div>'
    return o+'<h2>EFEK</h2><div class=k>'+kr('percikan',646,360,'#5C4896')+kr('kecepatan',646,360,'#F6B07A',pad=0)+kr('hapus',646,360,'#6E6A78',pad=0)+'</div>',2078
NT=[('halaman','Halaman rumah Semeru','2, 3'),('hutan','Hutan jati, masih utuh','2'),('hutan_bakar','Tiga malam: api','4'),('hutan_hujan','Tiga malam: hujan','4'),('hutan_longsor','Tiga malam: tanah bergerak','4'),('satu_pohon','Satu pohon yang tersisa','5'),('jalan','Jalan berlumpur ke lereng','7, 8, 9'),('dalam_truk','Dalam truk warung','9, 10, 11'),('tambang','Mulut tambang, malam','12, 13, 14, 19'),('gua','Perut gunung','15 sampai 18'),('fajar','Di atas lembah, fajar','19'),('tambang_tertimbun','Tambang sudah tertimbun','20A')]
def ltem():
    o='<h1>TEMPAT EPISODE 1</h1><p>Alamnya 3D dari Blender, tokohnya 2D. Telaga Bening dulu dan sekarang memakai tempat yang sudah ada.</p><div class=k>'
    return o+''.join(f'<div class=c style="width:978px"><img src="../tempat/jadi/{n}.png" width=966><div class=n><b>{j}</b><span>Adegan {a}</span></div></div>' for n,j,a in NT)+'</div>',2066
L=dict(pose=('Lembar-1-Pose-Adegan-1-5',lpose),properti=('Lembar-2-Properti',lprop),tulisan=('Lembar-3-Tulisan-dan-Efek',ltul),tempat=('Lembar-4-Tempat',ltem))
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport=dict(width=2300,height=1500))
        for k in(sys.argv[1:] or L):
            f,fn=L[k]; h,w=fn(); open(f'_{k}.html','w').write(f'<!doctype html><meta charset=utf8><style>{css}</style><body style="width:{w}px">{h}'); g.goto('file://'+os.path.join(S,f'_{k}.html')); g.wait_for_timeout(400); g.locator('body').screenshot(path=f'lembar/{f}.png'); os.remove(f'_{k}.html'); print(f,cv2.imread(f'lembar/{f}.png').shape)
        b.close()
