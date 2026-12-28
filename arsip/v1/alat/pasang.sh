#!/bin/sh
# Pasang folder kode siap pakai dari berkas project. Pakai: sh pasang.sh <folder project> <folder kode baru> [nomor adegan ...]
# Contoh untuk adegan 11 (memakai ruang truk dan potongan tokoh adegan 10): sh pasang.sh /folder/project /tmp/kerja/kode 10
set -e
P=$(cd "$1" && pwd); K=$2; shift 2; E=$P/produksi/episode-${EPISODE:-1}; T=$(mktemp -d)
[ -e "$K" ] && { echo "$K sudah ada, pilih folder baru"; exit 1; }
unzip -q "$P/Sketsa-Indonesia.zip" -d "$T"; mkdir -p "$(dirname "$K")"; mv "$T/Sketsa-Indonesia/kode" "$K"; rm -rf "$T"
cp -r "$E/desain/kode/." "$K/"; mkdir -p "$K/tokoh/pose"; cp -r "$E/desain/png/." "$K/tokoh/pose/"; cp "$E/desain/kode/tokoh/goresan.json" "$K/tokoh/pose/"
for a in $(find "$E" -name '*.bag01'); do b=${a%.bag01}; [ -f "$b" ] || cat "$b".bag* > "$b"; done   # satukan berkas yang dipotong
for n in "$@"; do
  A=$E/adegan-$n/kode; [ -d "$A" ] || { echo "adegan-$n belum ada"; exit 1; }
  [ -d "$A/pose" ] && cp -r "$A/pose/." "$K/tokoh/pose/"
  for f in "$A"/pose*.tar; do [ -f "$f" ] && tar xf "$f" -C "$K/tokoh/pose"; done
  [ -d "$A/tempat" ] && mkdir -p "$K/tempat/a$n" && cp -r "$A/tempat/." "$K/tempat/a$n/"
  [ -f "$A/semeru_bot.npz" ] && cp "$A/semeru_bot.npz" "$K/adegan/"
  for f in "$A"/pose*.py "$A"/cetak*.py "$A"/goresan*.py; do [ -f "$f" ] && cp "$f" "$K/tokoh/"; done; :
done
echo "siap: $K"
