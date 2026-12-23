# The first two solutions of gcd(m, φ(m)) = n in Karttunen's divisibility conjecture — An extension of ishaanko's result

**Authors:** Haobo Ma, Wenlin Zhang

By classifying the positive solutions of gcd(m, φ(m)) = n for Euler's totient φ, we extend ishaanko's divisibility result (29 November 2026, proofs/oeis-a129598.lean, lines 108–307) on Karttunen's Conjecture 2 (OEIS A129598, revision 17, Comments). The least solution is M = nb, where b = n/gcd(n, φ(n)), as recorded by LODA and Sequence Machine. For n > 1 with an odd prime factor, the second solution is at least 2M + n, with equality exactly when 2b + 1 is prime. For powers of two greater than one, the second solution is 3n.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25569101](https://doi.org/10.5281/zenodo.25569101)
- Concept DOI: [https://doi.org/10.5281/zenodo.25569100](https://doi.org/10.5281/zenodo.25569100)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [oeis-a129598-karttunen-least-totient-preimage](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a129598-karttunen-least-totient-preimage?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The first two solutions of gcd(m, φ(m)) = n in Karttunen's divisibility conjecture — An extension of ishaanko's result. Mathesis, version 1. https://doi.org/10.5281/zenodo.25569101

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a1d32b5d070bb55525b43c169cf95a3546cf72f4/D5/S3/Factorization/KarttunenLeastTotientPreimage.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a1d32b5d070bb55525b43c169cf95a3546cf72f4/D5/S3/Factorization/KarttunenLeastTotientPreimage.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a1d32b5d070bb55525b43c169cf95a3546cf72f4/D5/S3/Factorization/KarttunenLeastTotientPreimage.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
