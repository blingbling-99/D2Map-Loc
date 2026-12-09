# Design evidence and geometric diagnostics

[Back to evidence index](README.md)

The repaired-pool component comparisons provide direct evidence for descriptor normalization and iterative coverage updates. Historical correspondence counts, stage transitions, and tail replays complement this analysis with diagnostics of how selected maps enter the localization solver. Each section identifies its input scope.

## 1. Component ablations: repaired candidate pools

| D²10k minus comparison arm | Strict-recall difference [95% interval], pp |
|---|---:|
| NoNorm10k | +8.694 [+6.988, +10.459] |
| OneShot10k | +1.471 [+0.482, +2.482] |

These values select repaired/micro/50/r1_pct from the [uploaded CSV](sources/qualified_pool_20261209/PAIRED_COMPARISONS.csv). Both intervals remain positive at 25, 50, and 100 frames, supporting normalization and iterative coverage updates within the evaluated selector. The [complete baseline comparisons](RESULTS.md) separately quantify performance against k-means++ and Lloyd.

![Repaired-pool component evidence](figures/qualified_component_ablations.svg)

The positive NoNorm and OneShot results are present after the input qualification repair. Earlier retained-pool differences were +9.118 and +1.600 pp; the new comparisons are +8.694 and +1.471 pp. The historical RandomInit-DD contrast remains −0.129 [−0.629, +0.351] pp and is separately scoped because RandomInit was not evaluated in the final repair matrix.

The support audit replaced 1,640 rows, including 632 exact-zero and 1,008 nonzero features. It changed candidates and potentially selection initialization/trajectories. A positive component comparison does not turn this combined intervention into an isolated zero-descriptor experiment.

## 2. Ground-truth consistency and PnP inliers are different

At 10k, the reported mean sparse correspondence statistics were:

| Measure | D² | k-means++ seeding |
|---|---:|---:|
| Correspondences within 5 pixels of the ground-truth projection | 618.2 | 625.3 |
| Sparse PnP inliers | 1345.7 | 1334.8 |
| Candidate pairs actually submitted per query | 4096 | 4096 |

Reporting both measures separates solver consensus from correspondence correctness under the ground-truth projection. These descriptive diagnostics let readers inspect what changes at the matcher and solver inputs, rather than interpreting an inlier-count increase alone as geometric improvement.

## 3. Sparse-to-final difference analysis

The reported change in the D²-minus-seeding strict-recall difference from sparse output to final output was:

| Budget | Change in paired method difference [95% interval], pp |
|---|---:|
| 10k | −0.471 [−1.167, +0.233] |
| 5k | −0.351 [−1.392, +0.667] |

The intervals span both directions. The stage analysis documents the effect of the common refinement pipeline while keeping stage-specific behavior separate from the final endpoint. Both stages use the same localization backend.

## 4. Historical tail replay

The original-map extreme failures were reproduced in historical replay. In the Stairs case, 546 dense inliers covered one query pixel; in the Heads case, 1,104 inliers covered three query pixels. Those observations expose a geometric degeneracy in the inlier distribution; they do not establish a complete diagnosis of every extreme solution.

The extreme queries remained in their respective full evaluations. Their historical outputs are not mixed into the repaired-map performance tables. The unified dense backend includes finite positive-depth filtering, but that is not a claim that all forms of correspondence degeneracy have been eliminated.
