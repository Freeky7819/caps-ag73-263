# Caps in AG(7,3): a computer-assisted proof that a(7) ≤ 263

*Draft public repository (private staging inside vmes-lab). Not yet released.*

**Claim.** Every cap in AG(7,3) = F₃⁷ (a set with no three distinct points summing to zero) has at most 263 points. Together with the Calderbank–Fishburn construction, 236 ≤ a(7) ≤ 263.

**Timestamp.** Hash commitments: DOI 10.5281/zenodo.25454226 (263), DOI 10.5281/zenodo.25463147 (261, follow-up).

## Structure of the argument

| Step | Statement | Independent verification |
|---|---|---|
| base | every 110-cap in AG(6,3) lies in a 112-cap (Thackeray, arXiv:2206.09804, Thm 3.9) | published |
| F4 | every n-cap in AG(6,3), 105 ≤ n ≤ 109, extends by one point; hence lies in a 112-cap | blind window F + rerun |
| NC104 | every 104-cap lies in a 112-cap | blind F + rerun (Linux/Windows) |
| P103 | every 103-cap meets some 112-cap in ≥ 102 points | blind F + rerun |
| P102 | no 102-cap in AG(6,3) is *distant* (≤ 83 points in common with every 112-cap) | three routes: original, blind E, blind F (6.4·10⁹ positions on a rented server) |
| OZKI101 | a distant 101-cap has at most three hyperplanes with ≥ 41 points | blind F5 + rerun |
| H3, H4 | auxiliary bounds for distant 101/98-caps | blind E |
| 64 grids | a distant-type 102-cap contains one of 64 two-direction grids | blind D1 + rerun |
| closing step | moment identities in AG(7,3), first critical direction, SIDRO/KOREN/E/F/G/H ⇒ no 264-cap | independent review R (gap OZKI101 closed by F5) |

## Reproduction

```sh
bash reproduce.sh   # Linux, g++ with OpenMP, Python >= 3.10; >= 48 cores recommended
```
Runs three parts in parallel: (A) the main chain from the frozen snapshots, ending with `ce102.py` → `a(7) <= 263`; (B) the independent window F (F1–F3, F4, F5), including the 6.4·10⁹-position remainder of F3; (C) the independent window D. Writes `REPRODUCTION_SUMMARY.txt` and `reproduction_logs.tar.gz`. Expected: every step `rc=0`, `unresolved 0`/`bad 0`, all certificate checks `OK`/`ALL VERIFIED`.

## AI disclosure

See [AI_DISCLOSURE.md](AI_DISCLOSURE.md).

## License

Code MIT, data and text CC-BY 4.0.
