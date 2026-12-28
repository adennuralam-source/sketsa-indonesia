"""Tempat 3D adegan 6. Memakai bagian dari tempat.py. Pakai: UKURAN=LxT python3 tempat6.py <nama> <skala> <sampel>
jalan_lebar: jalan tanah yang sudah disetujui (tempat.py jalan), bingkainya dilebarkan supaya kamera bisa bergeser"""
import os; _s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tempat.py')).read(); _i=_s.index('\nglobals()[nama]()'); exec(_s[:_i])
def jalan_lebar(): jalan(); kamera((0,0,1.65),0,_sud(2240),.0429)
exec(_s[_i:])
