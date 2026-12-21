# Reproduction record (20–21 Dec 2026)

`bash reproduce.sh` on a rented server (Massed Compute, 52 vCPU AMD EPYC, 160 GB, Ubuntu 22.04, g++ 11.4, Python 3.10.12), from a clean extraction of this repository (commit 048153e).

* Part A (main chain): 59 steps, all `rc=0`, no differences to the archived reference outputs where these exist; ends with `ce102.py 1` → `a(7) <= 263`. Duration 21:08–23:57 UTC.
* Part B/C (independent windows): F (NC104, P103, P102 reduction) OK, F4 OK, F5 OK, D OK. F3 failed on the first run because an empty folder was not shipped (fixed in commit 2787d53); rerun on the same server: `checked 6426093440 of 6426093440 unresolved 0`, `VSI PREOSTALI PARI POKRITI` (`B_F3b.out`).
* `reproduction_logs.tar.gz` SHA256 8c5641393214150488b30c45eb29dacaac868e33744cbcd8fef348d4725f7710.
