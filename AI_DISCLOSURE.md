# AI disclosure

This work was carried out by one independent researcher (Damjan Žakelj) together with several AI systems. **Division of work:** the ideas and the thinking about the problem are the author's (approach, key observations, which steps to pursue, verification rules); the mathematical development, code, certificates and verification runs were done by AI systems under his direction. The research questions, the decision structure and several key ideas (e.g. "two views, one object": using the joint behaviour of projections in different directions instead of each projection alone) came from the author. Essentially all code and most written derivations were produced by AI systems under his direction.

## Roles

| System (as used, Dec 2026) | Role |
|---|---|
| OpenAI models in long-running coding windows ("Astra", "Sence", Codex windows) | main chain: lemmas, cost certificates, geometric searches (`chain/`) |
| Anthropic Claude | coordination, review of every branch, reruns on independent platforms, preparation of blind seeds and of this repository |
| Fresh "blind" windows (OpenAI models) | independent re-derivations from scratch (`independent/F`, `independent/E`, `independent/D`) with no access to the main repository; a separate referee window for the closing step |
| Google Gemini ("Carbon") | one blind attempt (D), result: undecided; not used further for code-heavy checks |

## How outputs were checked

1. **Preregistration.** Every blind test was committed (statement, allowed inputs, pass criteria) before the seed was given. Seeds are in `independent/seeds/`.
2. **Blind seeds.** Independent windows received only a "prove OR disprove" statement with fixed conventions and an explicit list of allowed published inputs; they did not see the main chain.
3. **Reruns on a second platform.** Windows-MSVC results were rerun on Linux-g++ (cloud and rented 52-core servers); all counts and certificate outcomes were compared line by line.
4. **Independent review.** The closing step was reviewed by a separate window acting as a referee; it found a missing input (OZKI101), which was then proved independently (F5).
5. **Published inputs.** The final chain rests on a(4), a(5), a(6), uniqueness of the 112-cap (Potechin), Thackeray's theorem that every 110-cap in AG(6,3) lies in a 112-cap, and, in parts of the main chain, the classification of caps of size ≥ 41 in AG(5,3) (Thackeray arXiv:2206.09719; Edel et al. 2002). The blind windows E and F5 did not use the published classifications but computed their own; which inputs each check used is listed in Table 3 of the paper.

## Use of other unreviewed work

The window that wrote most of the main chain read unreviewed work by others (iis:2612.01418, iis:2612.01419, an ExactMargin entry on isitsolved.com, and the repository of H. Shao). It reproduced the bound 272 with its own certificates and took over ideas and some auxiliary data, which it re-checked. Details are in "Related work" in the paper. Versions 1 and 2 of the paper did not say this correctly; the omission arose when the paper was drafted by an AI system without carrying over the source list in the working report (`chain/ros/testi/X-20261219-kape-kompas/astra/POROCILO.md`, section "Kaj je prevzeto").

No result is claimed beyond what these checks support. Errors found along the way (naming collisions, worker limits, a missing allowed input) are recorded in the logs.
