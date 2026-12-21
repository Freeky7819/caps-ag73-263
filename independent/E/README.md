# Window E — blind proofs of E1, E2, E3

A fresh window received only the seed `../seeds/SEME_E_geometrija.md` (prove OR disprove) and wrote all code from scratch. It computed its own classifications in dimensions 4 and 5 and did **not** use the uniqueness of the Hill cap or any published classification (see the first page of `window/Porocilo.md`).

| Statement | Window result | Coordinator rerun |
|---|---|---|
| E1: a distant 102-cap with all hyperplanes ≤ 42 points and at most one hyperplane ≥ 41 contains none of the 64 grids | proved (2,233,867,694 positions, 0 open) | rented server, 48 threads, g++ (`rerun_server/E1_E3/`): all steps rc=0, `final3 open 0`, 1,279,148 witnesses, sweep risks 0 |
| E2: a distant 101-cap with r ≥ 43 in some direction has s ≤ 39 there | reduced to a server computation, code supplied | rented server, 40 workers, 3,589 s (`rerun_server/E2/`): 612/612 parts, 660,508,992 bases, 3,014,563,039,488 tests, 0 risks, all `.open` files empty |
| E3: a distant cap with ≥ 98 points has at most one hyperplane with ≥ 42 points in total | proved (parallel case + 2,125,668 intersecting positions, 0 open) | same server run as E1 |

`window/` is the window's archive without compiled binaries and without three large intermediate data files (`arms`, `hard3`, `check2`, 13–529 MB) that its code regenerates; `window/SHA256SUMS_original` lists the hashes of the complete original archive. Instructions: `window/NAVODILA.md`; report: `window/Porocilo.md` (Slovenian, see `../../GLOSSARY.md`).
