# Independent verifications

Each subfolder was produced by a window that did **not** see the main chain (`chain/`). It received only the seed in `seeds/` and wrote its code from scratch. Reruns by the coordinator on Linux are recorded next to the original outputs.

| Folder | Statements | Result | Rerun |
|---|---|---|---|
| `F/` | F1 every 104-cap ⊂ 112-cap; F2 every 103-cap meets a 112-cap in ≥102 points; F3 no distant 102-cap | proved (F3 remainder: 6,426,093,440 positions on a 52-core server, 0 unresolved) | Linux, identical counts |
| `F/F4/` | every n-cap, 105 ≤ n ≤ 109, extends by one point (base: Thackeray 110); F1, F2 without the ≥105 premise | proved | Linux, identical counts |
| `F/F5/` | two non-parallel ≥41 sections of a 101-cap meeting in ≥10 points force ≥100 common points with a 112-cap; hence a distant 101-cap has ≤3 hyperplanes with ≥41 points (OZKI101) | proved | Linux, identical counts |
| `D/` | D1: a 102-cap of the stated type contains one of the 64 grids; D2 (partial) | D1 proved; D2 partial (not needed, closing step reviewed separately) | Linux, all certificates OK |
| `E/` | full rerun script of the main chain (used by `reproduce.sh`) | — | — |

Language: the windows wrote in Slovenian. Key words: *kapa* cap, *oddaljena* distant, *bližnja* near, *smer* direction, *prerez/sloj* section/layer, *mreža* grid, *potrdilo* certificate, *DOKAZANO* proved, *nerešeni* unresolved.
