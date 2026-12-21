#!/usr/bin/env bash
# Polna ponovitev verige a(7) <= 263 (#267 Sence b6731a19, #268 Astra d8ef2787) na Linuxu.
# To je PONOVITEV ISTE KODE (preveri, da arhivi res nastanejo iz kode), NE neodvisna preverba.
# Zahteve: Linux, g++ (C++17), Python 3.10+, vsaj 16 jeder priporočeno.
# Uporaba:  tar xzf kape263_paket.tar.gz && cd kape263_paket && bash run_all.sh [delavcev]
set -u
W=${1:-$(nproc)}
ROOT=$(cd "$(dirname "$0")" && pwd)
T=$ROOT/testi
AS=$T/X-20261219-kape-kompas/astra
SE=$T/X-20261220-kape-zunaj
PO=$T/X-20261219-kape-pogledi
ZN=$T/X-20261219-kape-sence/znotraj
LOG=$ROOT/logi; mkdir -p "$LOG"
SUM=$ROOT/POVZETEK.txt
echo "zacetek $(date -Is) delavcev=$W jeder=$(nproc) $(uname -a)" > "$SUM"
PY="python3 -I -S -B -X utf8"

cd "$SE"
for f in presek izbrisa izjemna lega41 os43 rez17_101 stik40; do
  g++ -O3 -march=native -std=c++17 -o $f $f.cpp || { echo "PREVAJANJE $f NAPAKA" >> "$SUM"; exit 1; }
done
echo "prevajanje OK (g++ $(g++ -dumpversion))" >> "$SUM"

run() {  # run <imenik> <ime_loga> <ukaz...>
  local dir=$1 name=$2; shift 2
  local s=$(date +%s)
  ( cd "$dir" && $PY "$@" ) > "$LOG/$name.txt" 2>&1
  local rc=$? d=$(( $(date +%s)-s ))
  local ref=""
  if [ "$dir" = "$AS" ] && [ -f "$AS/rezultati/$name.txt" ]; then
    if diff -q <(tr -d '\r' < "$AS/rezultati/$name.txt" | sort) <(sort "$LOG/$name.txt") >/dev/null; then ref=" | enako rezultati/$name.txt"; else ref=" | RAZLIKA z rezultati/$name.txt"; fi
  fi
  printf '%-28s rc=%s %6ss | %s%s\n' "$name" "$rc" "$d" "$(tail -1 "$LOG/$name.txt" | cut -c1-120)" "$ref" >> "$SUM"
}

# §2 skupni modeli in lokalne leme
run "$AS" preveri    preveri.py $W --razsiritev --odboji
run "$AS" par102     par102.py $W
run "$AS" par100     par100.py $W
run "$AS" delta102   delta102.py
run "$AS" par99      par99.py $W
run "$AS" nujni102   nujni102.py $W
run "$AS" legasest   legasest.py
run "$AS" odboj      odboj.py
run "$AS" tipi41     tipi41.py
run "$PO" pogledi    -c "import os,sys; sys.path.insert(0,os.getcwd()); import inputs; h=inputs.generate(); assert h==inputs.read(); print({k:len(v) for k,v in h.items()})"
run "$SE" modeli     modeli.py
# §3 geometrijski vhodi
run "$SE" stik101    stik101.py ./presek $W
run "$SE" cena101    cena101.py
run "$SE" ena101     ena101.py ./presek $W
run "$SE" mesani     mesani.py ./presek $W
run "$SE" ostali     ostali.py ./presek $W
for v in 16 15 10 5 r; do run "$SE" ozki101_$v ozki101.py ./presek $v $W; done
run "$SE" cena102    cena102.py
run "$SE" tocke41    tocke41.py
run "$SE" os43       os43.py ./os43 $W
run "$SE" cista43    cista43.py
run "$SE" izbrisa    izbrisa.py ./izbrisa 98
run "$SE" izjemna    izjemna.py ./lega41 ./izjemna 98
run "$AS" kratek103  kratek103.py
# §4 do 264
run "$AS" krajsa264  krajsa264.py 1
# §5 dodatno za 263
run "$ZN" tezisce    tezisce.py
run "$SE" pregled101 pregled101.py ./rez17_101 $W
run "$SE" smeri98    smeri98.py ./presek $W
run "$AS" manj102    skupaj102.py manj102.json
run "$SE" primer16   primer16.py
run "$SE" prelet     prelet.py
run "$AS" masa64     masa64.py
for v in 19 18 17; do
  run "$SE" stik40_$v    stik40.py ./stik40 $v $W
  run "$SE" dodatne40_$v dodatne40.py ./stik40 $v $W
  run "$SE" qq40_$v      qq40.py ./stik40 $v $W
  run "$SE" vec40PQ_$v   vec40.py PQ ./stik40 $v $W
done
run "$SE" vec40PP_18     vec40.py PP ./stik40 18 $W
run "$SE" vec40PP_17rob  vec40.py PP ./stik40 17 $W --rob
run "$SE" vec40PP_17     vec40.py PP ./stik40 17 $W
run "$SE" stik16         stik16.py ./stik40 16 $W
run "$SE" most64         most64.py
# §6 do 263 in rezervna pot 76
run "$AS" ce102      ce102.py 1
run "$SE" vsota102   vsota102.py
run "$SE" vec40QQ_18 vec40.py QQ ./stik40 18 $W
run "$AS" brez17     brez17.py
run "$SE" most76     most64.py --76
run "$AS" g263       g263.py

echo "konec $(date -Is)" >> "$SUM"
echo "Napake (rc != 0):" >> "$SUM"; grep -v "rc=0 " "$SUM" | grep "rc=" >> "$SUM" || echo "  nobene" >> "$SUM"
cat "$SUM"
