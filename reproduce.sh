#!/usr/bin/env bash
# Full reproduction of the a(7) <= 263 proof on Linux (g++ >= 9 with OpenMP, Python >= 3.10).
# Usage:  bash reproduce.sh            (recommended: >= 48 cores, ~1-3 h)
# Writes REPRODUCTION_SUMMARY.txt and logs/ ; never modifies the committed files.
set -u
ROOT=$(cd "$(dirname "$0")" && pwd); cd "$ROOT"
N=$(nproc); HALF=$(( N/2 > 16 ? N/2 : 16 ))
SUM=$ROOT/REPRODUCTION_SUMMARY.txt; LOGS=$ROOT/logs; mkdir -p "$LOGS"
echo "start $(date -Is) cores=$N $(uname -sr) g++ $(g++ -dumpversion) $(python3 -V)" > "$SUM"
WORK=$ROOT/_work; rm -rf "$WORK"; mkdir -p "$WORK"

# --- Part A: the chain (frozen snapshots A=1fcfb3c5, S=5a04310b), 16 workers (program limits) ---
partA() {
  mkdir -p "$WORK/chain" && cp -r "$ROOT/chain/ros/testi" "$WORK/chain/testi" && cp "$ROOT/independent/E/run_all.sh" "$WORK/chain/"
  ( cd "$WORK/chain" && bash run_all.sh 16 ) > "$LOGS/A_chain.out" 2>&1
  echo "--- A: chain (run_all.sh, ends with ce102.py 1 -> a(7) <= 263)" >> "$SUM"
  sed -n '1,200p' "$WORK/chain/POVZETEK.txt" >> "$SUM"
}

# --- Part B: independent window F (F1-F3, F4, F5) ---
partB() {
  export OMP_NUM_THREADS=$HALF
  cp -r "$ROOT/independent/F" "$WORK/F"
  ( cd "$WORK/F" && python3 ponovi.py ) > "$LOGS/B_F.out" 2>&1; echo "B F (NC104, P103, P102 reduction) rc=$?" >> "$LOGS/B.sum"
  mkdir -p "$WORK/F/F3-server/rezultati"; sed 's/$/\r/' "$WORK/F/zagon/rezultati/jedra16.txt" > "$WORK/F/F3-server/rezultati/jedra16.txt"   # archived table has CRLF line ends
  ( cd "$WORK/F/F3-server" && python3 nadaljuj.py --niti $HALF --deli 16 && python3 nadaljuj.py --preveri --deli 16 ) > "$LOGS/B_F3.out" 2>&1; echo "B F3 (P102 remainder, 6,426,093,440 positions) rc=$?" >> "$LOGS/B.sum"
  ( cd "$WORK/F/F4" && python3 ponovi.py ) > "$LOGS/B_F4.out" 2>&1; echo "B F4 (ladder 109..103 from Thackeray 110) rc=$?" >> "$LOGS/B.sum"
  ( cd "$WORK/F/F5" && python3 ponovi.py ) > "$LOGS/B_F5.out" 2>&1; echo "B F5 (OZKI101) rc=$?" >> "$LOGS/B.sum"
}

# --- Part C: independent window D (64-grid reduction D1; partial D2) ---
partC() {
  cp -r "$ROOT/independent/D" "$WORK/D"
  ( cd "$WORK/D" && python3 preveri_vse.py ) > "$LOGS/C_D.out" 2>&1; echo "C D1/D2-partial rc=$?" >> "$LOGS/C.sum"
}

partA & PA=$!
( partB; partC ) & PB=$!
wait $PB; echo "--- B/C: independent verifications" >> "$SUM"; cat "$LOGS/B.sum" "$LOGS/C.sum" >> "$SUM"
for f in B_F B_F3 B_F4 B_F5 C_D; do echo "  $f: $(tail -2 "$LOGS/$f.out" | tr '\n' ' ' | cut -c1-200)" >> "$SUM"; done
echo "B/C done $(date -Is)" >> "$SUM"
wait $PA; echo "A done $(date -Is)" >> "$SUM"
echo "end $(date -Is)" >> "$SUM"
tar --exclude='jedra16.txt' --exclude='jedra10.txt' --exclude='*.bin' -czf "$ROOT/reproduction_logs.tar.gz" REPRODUCTION_SUMMARY.txt logs _work/chain/logi _work/chain/POVZETEK.txt _work/F/zagon/rezultati _work/F/F3-server/izracun _work/F/F4/zagon/rezultati _work/F/F5/zagon/rezultati 2>/dev/null
sha256sum "$ROOT/reproduction_logs.tar.gz" >> "$SUM"
cat "$SUM"
