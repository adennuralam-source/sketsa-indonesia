# Campur narasi dan latar dengan penguatan tetap (musik nggak naik turun sendiri), lalu gabungkan klip. Jalankan: sh sambung10.sh (dari folder berisi narasi.wav, latar.wav, v0..v3.mp4)
set -e
M="[0]highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=1.5,aecho=0.9:0.3:32:0.09,acompressor=threshold=-20dB:ratio=3:attack=5:release=140,volume=2.2,pan=stereo|c0=c0|c1=c0[a];[1]volume=${LATAR:-0.85}[b];[a][b]amix=2:normalize=0"
I=$(ffmpeg -hide_banner -nostats -i narasi.wav -i latar.wav -filter_complex "$M,ebur128=framelog=quiet" -f null - 2>&1 | awk '/I:/{v=$2} END{print v}')
G=$(python3 -c "print(round(-15-($I),2))"); echo "keras awal $I LUFS, ditambah $G dB"
ffmpeg -v error -y -i narasi.wav -i latar.wav -filter_complex "$M,volume=${G}dB,aresample=176400,alimiter=limit=0.70:attack=5:release=90:level=0,aresample=44100" -ar 44100 suara.wav
[ -f v3.mp4 ] || exit 0
printf "file v0.mp4\nfile v1.mp4\nfile v2.mp4\nfile v3.mp4\n" > l.txt; mkdir -p hasil
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i suara.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart hasil/Adegan-10-Alis-yang-Salah-Paham.mp4
