# Current response draft

[Back to evidence index](README.md)

**Working draft, updated 9 December 2026; not submitted.** The supplied qualified-pool files FINAL_REPORT.md, REBUTTAL_FACTS_EN.md and PAIRED_COMPARISONS.csv have been received and cross-checked for consistency of the qualified-pool headline figures. The underlying per-query records, pointwise support files and original run seal have not been received here; this is not an independent recomputation of the experiment. Cambridge and cost statements retain their separate historical source scopes.

The body below contains **373 whitespace-delimited words**, including paragraph labels. The private submission form may count differently. No external evidence URL is embedded in the body. See [results](RESULTS.md), [costs](COSTS.md) and [source register](SOURCES.md) for the scope of its factual claims.

---

Scope and provenance. D² selects original descriptor/XYZ pairs offline, preserving the Gaussian map and localization backend. For unit-norm descriptors it applies classical farthest-first; our contribution is budgeted descriptor-based map selection. We rebuilt seven maps from training-image observations at fixed public training-camera poses, withdrawing the original test-geometry initialization. We subsequently replaced 1,640 candidate rows using frozen training-support rules. Each scene now shares 20,000 distinct supported landmarks with nonzero descriptors across methods. Every candidate has positive-depth, positive-weight training-fusion evidence. All 140 evaluation units were rerun, yielding 340,000 new records.

Baselines and budgets. On all 17,000 official 7-Scenes queries, D²10k achieves 58.400% R@1cm/1°. Its differences from same-pool k-means++ seeding, Lloyd representatives and Random are −0.139 [−0.722, +0.441], −0.239 [−0.857, +0.384] and +0.214 [−0.594, +1.024] percentage points. At 5k, D² minus seeding is −0.010 [−1.094, +1.092]. These comparisons establish neither superiority nor equivalence. D²10k minus Full20k is −2.682 [−3.471, −1.917] points, quantifying the accuracy cost of halving the landmark budget. All evaluated 7-Scenes arms return valid poses for every query, with no query exclusions. Stochastic metrics are computed per seed before averaging seeds 0, 1 and 2; 95% intervals use 10,000 common resamples of 50-frame blocks within sequences.

Components. On the repaired pools, D²10k improves strict recall over NoNorm by +8.694 [6.988, 10.459] points and OneShot by +1.471 [0.482, 2.482]. These support normalization and iterative updates within the evaluated selector, without establishing superiority over clustering baselines.

Outdoor validation. In the separate repaired four-scene Cambridge follow-up, D²10k minus seeding and Lloyd gives −0.178 [−0.324, −0.065] and −0.118 [−0.268, +0.023] cm in scene-averaged median translation error. The qualitative conclusions persist on 1,128 jointly valid queries; all 1,158 remain in recall/failure denominators. The Lloyd comparison is inconclusive.

Resources. Separate historical retained-pool measurements reduced searchable-index storage by 49.99% but total assets by 4.42%, and established no online speedup. On one CPU core, 80k-to-10k construction took 91.49 versus 158.53 seconds per scene for D² versus seeding. This baseline explicitly constructs dense distances; the result describes those implementations, not an intrinsic complexity advantage. These costs were not measured on the newly repaired pools, and expanded-pool localization remains untested.

Clarity. We will clarify numerical safeguards, map notation, correspondence selection and Fig. 3 thresholds/units, distinguish GT-consistent correspondences from PnP inliers, and discuss SplatLoc and SceneSqueezer.
