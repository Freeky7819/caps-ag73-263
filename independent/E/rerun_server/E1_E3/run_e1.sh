#!/usr/bin/env bash
# Ponovitev Astrinega E1 (in E3 od začetka) na Linuxu, po NAVODILA.md iz kape_6. Koda je njena; dodan je le msvc_compat.h za g++.
set -u
cd "$(dirname "$0")"
T=${1:-32}; export OMP_NUM_THREADS=$T
SUM=POVZETEK_E1.txt; echo "zacetek $(date -Is) niti=$T" > $SUM
for p in four five partial extra arms opt cache switch grid cross clique fast server3 sweep; do
  g++ -O3 -march=native -std=c++17 -fopenmp -include msvc_compat.h $p.cpp -o $p.x || { echo "PREVAJANJE $p NAPAKA" >> $SUM; exit 1; }
done
echo "prevajanje OK" >> $SUM
norm(){ tr -d '\r' | sed -E 's/sec[ =]*[0-9.e+-]+//g; s/[0-9]+\.[0-9]+$//; s/^new [0-9]+ /new /; s/ +$//' | sort; }
step(){ local log=$1; shift; local s=$(date +%s); "$@" > $log.log 2>&1; local rc=$?
  local cmp="(ni reference)"; if [ -f ref/$log.log ]; then
    if diff -q <(norm < ref/$log.log) <(norm < $log.log) >/dev/null; then cmp="enako ref"; else cmp="RAZLIKA $(diff <(norm < ref/$log.log) <(norm < $log.log) | grep -c '^[<>]') vrstic"; fi; fi
  printf '%-8s rc=%s %6ss | %s | %s\n' "$log" "$rc" "$(( $(date +%s)-s ))" "$cmp" "$(tail -1 $log.log | cut -c1-100)" >> $SUM; }
step four    ./four.x
step check45 ./five.x 45 18 18
step out42   ./five.x 42
step out43   ./five.x 43
step out40   ./partial.x 40
step extra   ./extra.x
step arms    ./arms.x
step opt     ./opt.x 1 1 100000 og
step cache   ./cache.x 2 4 100000 cg
step switch  ./switch.x 5 12 100000 sg
step mid     ./cache.x 13 30 100000 mid
step last    ./cache.x 31 59 100000 last
step qq      ./grid.x 60 64 5000 gqq
step audit   python3 audit.py
step fp8     ./fast.x 45 45 3 3 8 fp8
step fm11    ./fast.x 42 45 0 3 11 fm11
step ff      ./fast.x 42 42 0 0 14 ff
step fp11    ./fast.x 45 45 2 5 11 fp11
step verify  python3 verify.py
step refine  python3 refine.py
step cross   ./cross.x
step clique  ./clique.x
step final3  ./server3.x hard3 final3 10000000000 1
step sweep   ./sweep.x 0 1 sweepout
echo "konec $(date -Is)" >> $SUM; echo "Napake:" >> $SUM; grep "rc=" $SUM | grep -v "rc=0 " >> $SUM || echo "  nobene" >> $SUM
cat $SUM
