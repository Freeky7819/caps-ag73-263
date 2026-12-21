# Map of the repository

| Folder | What | Origin |
|---|---|---|
| `paper/` | preprint (PDF and LaTeX source) | author |
| `chain/ros/testi/X-20261219-kape-kompas/astra` | main chain: moments, critical directions, closing step (VERIGA.md §6, CE102, SIDRO, KOREN, NASLEDNJI, `ce102.py`) | frozen snapshot A = 1fcfb3c56332ce46dc11c5551ff67f638ec1c802 |
| `chain/ros/testi/X-20261219-kape-pogledi` | two-view lemmas used by the chain | snapshot A |
| `chain/ros/testi/X-20261220-kape-zunaj` | geometric searches (P102 route, OD98, OZKI101, E264, H264, MOST64) | frozen snapshot S = 5a04310bf8a88be7e90f310208afb6f7504d41bf |
| `chain/ros/testi/X-20261219-kape-sence/znotraj` | lemma on 40-caps used by STO_ENA | snapshot S |
| `independent/F` | blind window F: NC104, P103, P102; `F4/` extension ladder 109→104 from Thackeray 110; `F5/` OZKI101; `F3-server/` server remainder | written from scratch |
| `independent/E` | blind window E: E1 (64 grids excluded in distant 102-caps), E2, E3; server reruns | written from scratch |
| `independent/D` | blind window D: 64-grid reduction (D1), integer certificates | written from scratch |
| `independent/seeds` | the exact "prove OR disprove" prompts given to the windows, and to the referee | preregistered |
| `rerun/` | script that reruns the main chain and compares with the archives (same code, not independent) | coordinator |
| `reproduction/` | record of the clean-room run of `reproduce.sh`, logs with SHA-256 | coordinator |
| `reproduce.sh` | one-command reproduction | coordinator |
