# Exponential counterexamples to Guyot's square-root state complexity conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We refute Guyot’s Conjecture 2.10 (arXiv:2407.10355v1, §2.2, p. 10) and the quadratic growth conjecture in §4, p. 20, by constructing a binary word of length 8k−1 whose subword closure has a square root with at least 2^k left quotients. A suffix selects a bit by aligning it with an empty gap. Swapping the last two letters of Guyot’s proposed maximizer at length 3m raises the count from m²−m+3 to m² for m ≥ 4.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25429643](https://doi.org/10.5281/zenodo.25429643)
- Concept DOI: [https://doi.org/10.5281/zenodo.25429642](https://doi.org/10.5281/zenodo.25429642)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [guyot-2024-square-root-state-complexity](https://mathesis-omega-research.apps.chrono-ai.fun/papers/guyot-2024-square-root-state-complexity?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Exponential counterexamples to Guyot's square-root state complexity conjecture. Mathesis, version 1. https://doi.org/10.5281/zenodo.25429643

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/51d5f84528467498cce1f838f345e271dce81ee9/D5/S0/Automata/GuyotSquareRootStateComplexityRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/51d5f84528467498cce1f838f345e271dce81ee9/D5/S0/Automata/GuyotSquareRootStateComplexityRefutation.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/51d5f84528467498cce1f838f345e271dce81ee9/D5/S0/Automata/GuyotSquareRootStateComplexityRefutation.lean) | No public receipt |
| Lemma (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/51d5f84528467498cce1f838f345e271dce81ee9/D5/S0/Automata/GuyotSquareRootStateComplexityRefutation.lean) | No public receipt |
| Proposition (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/51d5f84528467498cce1f838f345e271dce81ee9/D5/S0/Automata/GuyotSquareRootStateComplexityRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
