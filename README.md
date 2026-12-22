# Caps in AG(7,3): a computer-assisted proof that a(7) ≤ 263

**Claim.** Every cap in AG(7,3) = F₃⁷ (a set with no three distinct points summing to zero) has at most 263 points. With the Calderbank–Fishburn construction, 236 ≤ a(7) ≤ 263. The previous published upper bound is 288 (H. R. Thackeray, arXiv:2206.09804). Smaller upper bounds had already been claimed in unreviewed work: 272 ([iis:2612.01418](https://isitsolved.com/journal/6256660d7b0c)) and, under stated assumptions, 268 ([H. Shao](https://github.com/petershao666/cap-set-problem-f3-7)). The main chain started from these sources and uses ideas and some re-checked auxiliary data from them; see "Related work" in the paper.

**Paper:** [`paper/caps263.pdf`](paper/caps263.pdf) (source `paper/caps263.tex`); preprint on Zenodo, DOI [10.5281/zenodo.25468293](https://doi.org/10.5281/zenodo.25468293) (all versions).
**Timestamp:** hash commitment on Zenodo, DOI [10.5281/zenodo.25454226](https://doi.org/10.5281/zenodo.25454226).

## The argument in four lines

1. **Dimension 6.** From published inputs only (a(4), a(5), a(6), uniqueness of the 112-cap, Thackeray: every 110-cap lies in a 112-cap): every 104-cap lies in a 112-cap; every 103-cap shares ≥ 102 points with one; **no 102-cap is distant** (≤ 83 points in common with every 112-cap); plus finer statements on distant caps of size 101 and ≥ 98.
2. **Moments in dimension 7.** For a 264-cap the sums over all 1093 directions of V = a²+b²+c²−ab−bc−ca and H = (3a−N)(3b−N)(3c−N) are exact, so some direction is *critical*.
3. **Certificates.** Fix the first critical direction; each of the 364 pencils gives a 3×3 grid. An integer weight vector negative on every admissible grid, with nonnegative average for a real cap, excludes the profile. Verifiers use exact integer arithmetic only.
4. **Closing.** Profiles with a layer ≥ 103 or top 102 fall to certificates plus "no distant 102-cap"; (101,101,62), (101,100,63), (101,99,64), (100,100,64) fall one by one. No critical direction is left.

## Independent checks

| Statement | Independent check |
|---|---|
| every n-cap, 104 ≤ n ≤ 109, extends (base: Thackeray 110) | blind window F4, Linux rerun identical |
| every 103-cap meets a 112-cap in ≥ 102 points | blind window F, rerun identical |
| no distant 102-cap | blind window F (6.4·10⁹ final positions on a 52-core server, 0 unresolved); second route via blind windows D (64-grid reduction) and E (exclusion of the 64 grids) |
| distant 101-cap: r ≥ 43 ⇒ s ≤ 39 | blind window E (own catalogues, no published classification); server rerun |
| distant 101-cap has ≤ 3 hyperplanes with ≥ 41 points | blind window F5 (own catalogue); rerun identical |
| distant cap ≥ 98 points: ≤ 1 hyperplane with ≥ 42 points | blind window E; server rerun |
| closing step | referee window R; it found one missing input, closed by F5 |
| everything | `reproduce.sh` from a clean copy on a 52-core Linux server: all 59 chain steps and all window checks pass (`reproduction/`) |

## Layout

See [MAP.md](MAP.md). Most code comments and reports are in Slovenian; [GLOSSARY.md](GLOSSARY.md) translates the terms that matter.

## Reproduction

```sh
bash reproduce.sh   # Linux, g++ with OpenMP, Python >= 3.10; >= 48 cores recommended
```
Part A reruns the main chain from the frozen snapshots and ends with `ce102.py` → `a(7) <= 263`; part B reruns window F (F1–F3, F4, F5); part C reruns window D. Expected: every step `rc=0`, `unresolved 0` / `bad 0`, all certificate checks `OK` / `ALL VERIFIED`. Window E's server runs are recorded in `independent/E/rerun_server/`.

## AI disclosure and license

Division of work: the ideas and the approach to the problem are the author's; the mathematical development, code and verification were done with AI systems under his direction ([AI_DISCLOSURE.md](AI_DISCLOSURE.md)). Code MIT, text and data CC BY 4.0 ([LICENSE](LICENSE)). Please cite via [CITATION.cff](CITATION.cff). Reports of errors are very welcome (open an issue).
