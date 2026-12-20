# AI disclosure

This work was carried out by one independent researcher (Damjan Žakelj) together with several AI systems. The research questions, the decision structure and several key ideas (e.g. "two views, one object": using the joint behaviour of projections in different directions instead of each projection alone) came from the author. Essentially all code and most written derivations were produced by AI systems under his direction.

## Roles

| System (as used, Dec 2026) | Role |
|---|---|
| OpenAI models in long-running coding windows ("Astra", "Sence", Codex windows) | main chain: lemmas, cost certificates, geometric searches (`chain/`) |
| Anthropic Claude | coordination, review of every branch, reruns on independent platforms, preparation of blind seeds and of this repository |
| Fresh "blind" windows (OpenAI Codex / GPT) | independent re-derivations from scratch (`independent/F`, `independent/D`, E-checks) with no access to the main repository |
| Google Gemini ("Carbon") | one blind attempt (D), result: undecided; not used further for code-heavy checks |

## How outputs were checked

1. **Preregistration.** Every blind test was committed (statement, allowed inputs, pass criteria) before the seed was given. Seeds are in `independent/seeds/`.
2. **Blind seeds.** Independent windows received only a "prove OR disprove" statement with fixed conventions and an explicit list of allowed published inputs; they did not see the main chain.
3. **Reruns on a second platform.** Windows-MSVC results were rerun on Linux-g++ (cloud and rented 52-core servers); all counts and certificate outcomes were compared line by line.
4. **Independent review.** The closing step was reviewed by a separate window acting as a referee; it found a missing input (OZKI101), which was then proved independently (F5).
5. **Published inputs only.** The final chain rests on a(4), a(5), a(6), uniqueness of the 112-cap (Potechin) and Thackeray's theorem that every 110-cap in AG(6,3) lies in a 112-cap; all other steps are proved and verified here.

No result is claimed beyond what these checks support. Errors found along the way (naming collisions, worker limits, a missing allowed input) are recorded in the logs.
