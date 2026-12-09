# Mechanism, component, and failure diagnostics

[Back to evidence index](README.md)

The current component results in Section 3 come from the deposited qualified-pool statistics. Correspondence counts, stage-transition analysis, and original-map tail replays retain their historical input scope. Underlying per-query files are not deposited.

## 1. Ground-truth consistency and PnP inliers are different

At 10k, the reported mean sparse correspondence statistics were:

| Measure | D² | k-means++ seeding |
|---|---:|---:|
| Correspondences within 5 pixels of the ground-truth projection | 618.2 | 625.3 |
| Sparse PnP inliers | 1345.7 | 1334.8 |
| Candidate pairs actually submitted per query | 4096 | 4096 |

These are descriptive aggregates. More PnP inliers do not, by themselves, demonstrate more geometrically correct matches. The supplied figures do not establish a causal link from descriptor coverage to pose improvement.

## 2. Sparse-to-final difference analysis

The reported change in the D²-minus-seeding strict-recall difference from sparse output to final output was:

| Budget | Change in paired method difference [95% interval], pp |
|---|---:|
| 10k | −0.471 [−1.167, +0.233] |
| 5k | −0.351 [−1.392, +0.667] |

Both intervals include zero. This does not establish that dense refinement hides an otherwise clear D² advantage. Two stages of the same pipeline are not independent backend generalization tests.

## 3. Component ablations: repaired candidate pools

| D²10k minus comparison arm | Strict-recall difference [95% interval], pp |
|---|---:|
| NoNorm10k | +8.694 [+6.988, +10.459] |
| OneShot10k | +1.471 [+0.482, +2.482] |

These values select repaired/micro/50/r1_pct from the [uploaded CSV](sources/qualified_pool_20261209/PAIRED_COMPARISONS.csv). Both intervals remain positive at 25, 50, and 100 frames. They support normalization and iterative updates within the evaluated selector on the repaired pools. They do not establish superiority over k-means++ or Lloyd, and they do not isolate which part of the candidate repair caused any change.

![Repaired-pool component evidence](figures/qualified_component_ablations.svg)

The earlier NoNorm/OneShot differences, +9.118 and +1.600 pp, remain historical. Their replacement by the current +8.694 and +1.471 pp is explicit rather than a reuse of old results. The historical RandomInit-DD difference, −0.129 [−0.629, +0.351] pp, is unchanged in scope; RandomInit was not included in the final repaired-pool matrix.

The support audit replaced 1,640 rows, including 632 exact-zero and 1,008 nonzero features. It changed candidates and potentially selection initialization/trajectories. A positive component comparison does not turn this combined intervention into an isolated zero-descriptor experiment.

## 4. Historical tail replay

The original-map extreme failures were reproduced in historical replay. In the Stairs case, 546 dense inliers covered one query pixel; in the Heads case, 1,104 inliers covered three query pixels. Those observations expose a geometric degeneracy in the inlier distribution; they do not establish a complete diagnosis of every extreme solution.

The extreme queries remained in their respective full evaluations. Their historical outputs are not mixed into the repaired-map performance tables. The unified dense backend includes finite positive-depth filtering, but that is not a claim that all forms of correspondence degeneracy have been eliminated.
