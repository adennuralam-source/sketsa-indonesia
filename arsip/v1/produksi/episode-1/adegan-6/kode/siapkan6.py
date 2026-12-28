"""Siapkan tempat adegan 6. lebar, dekat, tanah: sama dengan adegan 5 (siapkan5.py). jalan: jalan tanah untuk perjalanan sebelas tahun.
Pakai: KODE=... python3 siapkan6.py [lebar dekat tanah jalan]"""
import os,sys; from siapkan5 import *; import siapkan5
def jalan():
    os.environ['SUMBER']=KODE+'/tempat/a6'; b=Bingkai('jalan_lebar').langit(('#6E9AC8','#A9C4DA','#F2DDBE','#FFE3B0'),.60,(.17,.565),(.26,.18,.07),op=.62,gel=(.66,.68,.78),trg=(1.04,.95,.86)); b=gunung(b,.04,.125,.94,(.84,.80,.80),.60).kabut(14,130,(.97,.86,.72),.78,.2).gabung(); simpan('jalan',b,(26,9,4.6),(0,0,1.65),0,.0429)
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['lebar','dekat','tanah','jalan'])]
