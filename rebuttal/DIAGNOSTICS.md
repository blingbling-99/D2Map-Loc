# Mechanism, component, and failure diagnostics

[Back to evidence index](README.md)

All indoor diagnostics in this snapshot concern the retained candidate pools unless explicitly labelled as original-map replay. Source qualification is still pending, and the underlying per-query diagnostic files are not deposited.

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

## 3. Component ablations: historical-pool scope

| D²10k minus comparison arm | Strict-recall difference [95% interval], pp |
|---|---:|
| NoNorm10k | +9.118 [+7.406, +10.912] |
| OneShot10k | +1.600 [+0.588, +2.612] |
| RandomInit-DD10k | −0.129 [−0.629, +0.351] |

Normalization and iterative-update gains were reported on the retained pools. Their interpretation must be revisited after candidate qualification, particularly where zero or unsupported descriptors may affect the selection trajectory. The mean-opposed initialization did not establish a strict-recall advantage over random initialization.

No future repair result is assumed here.

## 4. Historical tail replay

The original-map extreme failures were reproduced in historical replay. In the Stairs case, 546 dense inliers covered one query pixel; in the Heads case, 1,104 inliers covered three query pixels. Those observations expose a geometric degeneracy in the inlier distribution; they do not establish a complete diagnosis of every extreme solution.

The extreme queries remained in their respective full evaluations. Their historical outputs are not mixed into the repaired-map performance tables. The unified dense backend includes finite positive-depth filtering, but that is not a claim that all forms of correspondence degeneracy have been eliminated.

