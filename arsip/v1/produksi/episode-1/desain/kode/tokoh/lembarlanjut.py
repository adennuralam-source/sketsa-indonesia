"""Lembar pose dan tempat adegan 6 sampai 20. Pakai: python3 lembarlanjut.py [bagian ...] (tanpa nama = semua, digabung juga jadi satu gambar)"""
from lembarelemen import *; import semeru19,pose6,numpy as np
P={**semeru19.S6,**pose6.P6}; Z=.375*1500/1300; LB=1970
P['kanvas_merah']=dict(tokoh='Kanvas Semeru',judul='Garis merah tumbuh dari danau ke lereng',adegan=7,skala=.2456/Z,polos=1); P['bt_gemetar']['skala']=.80
for n in('cr_kedip','cr_intip','cr_lompat'): P[n]['tokoh']='Coret'
def bagian(j,bg,ns,maks=99):   # kartu dibagi ke beberapa baris, skala semua pose tetap sama
    px={n:pot(n) for n in ns}; q={n:Z*P[n]['skala'] for n in ns}; lb={n:max(px[n][1]*q[n]+48,176) for n in ns}; br=[[]]
    N=len(ns); w=lambda i,k:sum(lb[n] for n in ns[i:k])+22*(k-i-1); bst={N:(0,0,[])}   # pembagian baris paling rata
    for i in range(N-1,-1,-1): bst[i]=min((bst[k][0]+1,bst[k][1]+((LB-w(i,k)))**2,[ns[i:k]]+bst[k][2]) for k in range(i+1,min(N,i+maks)+1) if w(i,k)<=LB and k in bst)
    br=bst[0][2]
    o=f'<h2>{j}</h2>'
    for i,b in enumerate(br): sisa=(LB-22*(len(b)-1)-sum(lb[n] for n in b))/len(b); h=round(max(px[n][0]*q[n] for n in b))+44; o+=f'<div class=k style="margin-top:{22 if i else 0}px">'+''.join(kartu(n,P[n]['tokoh'],P[n]['judul']+(f" (adegan\u00a0{P[n]['adegan']})" if ' DAN ' in j or 'SAMPAI' in j else ''),int(lb[n]+sisa),h,bg,q[n]) for n in b)+'</div>'; print(j,[len(b)],round(sisa))
    return o
KN,HJ,AB,UG,BR='#FFE9B8','#D8F1E6','#E3E5E8','#DCD6EC','#D5E4F3'
def l1(): return '<h1>POSE ADEGAN 6 SAMPAI 11</h1><p>Wajah, baju, warna, dan perbandingan tingginya sama dengan SEMUA-TOKOH.</p>'+bagian('ADEGAN 6 DAN 7: PENSIL DAN GARIS MERAH',KN,'sk_raut sk_ujung sm_lukis sm_kaget kanvas_merah'.split())+bagian('ADEGAN 8 DAN 9: LUMPUR DAN PINTU WARUNG',HJ,'sm_jalan sm_lumpur sm_lapar sm_sangkut sm_miring sm_jongkok sm_pintu'.split())+bagian('ADEGAN 10: ALIS YANG SALAH PAHAM',KN,'sp_dompet sy_jam mm_gorengan sm_pesan bt_ketok sm_ketok bt_tagih'.split())+bagian('ADEGAN 11: SANDAL PINK',HJ,'sm_makan bt_lempar bt_diam bt_gemetar sm_belakang'.split()),2058
def l2(): return '<h1>POSE ADEGAN 12 SAMPAI 17</h1><p>Mulai dari sini Semeru memakai sandal pink. Kekerasannya tanpa darah.</p>'+bagian('ADEGAN 12 DAN 13: TAMBANG DAN MANDOR LINGGIS',AB,'pk_sekop sm_tunduk md_seret sm_kancing md_angkat sm_cabut'.split())+bagian('ADEGAN 14: KALAH PERTAMA',UG,'sm_tahan sm_tebas md_tawa md_tusuk sm_pental'.split())+bagian('ADEGAN 15 SAMPAI 17: PERUT GUNUNG',BR,'sm_atap md_turun sm_hapus sm_hampa sm_raba sm_ingat'.split()),2058
def l3(): return '<h1>POSE ADEGAN 18 SAMPAI 20</h1><p>Coret memakai gaya garisnya sendiri, sama seperti desain final.</p>'+bagian('ADEGAN 18: JURUS GAMBAR ULANG',KN,'sm_jurus sm_pucuk'.split())+bagian('ADEGAN 19: TIGA BENTURAN',UG,'sm_lompat md_udara sm_akhir md_lempar pk_tatap pk_mesin'.split())+bagian('ADEGAN 20: YANG TERSISA, LALU YANG BERKEDIP',BR,'md_lari sm_arsir sm_tulis lentera cr_kedip cr_intip cr_lompat bt_teriak'.split()),2058
TB=[('lereng_belah','Lereng terbelah','14'),('dinding_akar','Akar jati di dinding gua','17'),('hutan_tumbuh','Hutan jati tumbuh dari lubang tambang','18, 19'),('danau_malam','Tepi danau, malam','20B')]
def l4(): return '<h1>TEMPAT BARU</h1><p>Alamnya 3D, tokohnya 2D. Adegan lain memakai tempat yang sudah lo setujui di Lembar 4.</p><div class=k>'+''.join(f'<div class=c style="width:974px"><img src="../tempat/jadi/{n}.png" width=962><div class=n><b>{j}</b><span>Adegan {a}</span></div></div>' for n,j,a in TB)+'</div>',2058
LL=dict(a=('Lembar-5a-Pose-Adegan-6-11',l1),b=('Lembar-5b-Pose-Adegan-12-17',l2),c=('Lembar-5c-Pose-Adegan-18-20',l3),d=('Lembar-5d-Tempat-Baru',l4))
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport=dict(width=2300,height=1500))
        for k in(sys.argv[1:] or LL):
            f,fn=LL[k]; h,w=fn(); open(f'_{k}.html','w').write(f'<!doctype html><meta charset=utf8><style>{css}</style><body style="width:{w}px">{h}'); g.goto('file://'+os.path.join(S,f'_{k}.html')); g.wait_for_timeout(400); g.locator('body').screenshot(path=f'lembar/{f}.png'); os.remove(f'_{k}.html'); print(f,cv2.imread(f'lembar/{f}.png').shape)
        b.close()
