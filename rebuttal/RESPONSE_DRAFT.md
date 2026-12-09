# Current response draft

[Back to evidence index](README.md)

**Working draft, updated 9 December 2026.** This text uses author-reported results and has not been submitted to the conference. The final indoor candidate-repair calculations are reported complete. Their original sealed files have not yet been deposited here; the new Lloyd, Full20k, Random and component estimates still need to be transferred and checked before this response is finalized. Historical indoor values are not substituted for them.

The body below contains **343 whitespace-delimited words**, including paragraph labels. The private submission form may count differently. No external evidence URL is embedded in the body. See [results](RESULTS.md), [costs](COSTS.md) and [source register](SOURCES.md) for the scope of its factual claims.

---

Scope and protocol. D² is an offline selector of original descriptor/XYZ pairs. It reduces the searchable index while retaining the Gaussian scene and localization backend. On unit-norm descriptors, its rule is classical farthest-first; we position the contribution as its application to budgeted descriptor-space selection. We rebuilt all seven maps from training-image observations at fixed public training-camera poses, withdrawing the original test-geometry initialization as training-only evidence. After auditing candidate support, we reran all 140 scheduled configurations on repaired pools, producing 340,000 new query records.

Baselines and budgets. Each budget evaluates all 17,000 official 7-Scenes queries. At 10k, D² and same-pool k-means++ seeding achieve 58.400% and 58.539% R@1cm/1°; their difference is −0.139 percentage points [−0.722, +0.441]. At 5k, the respective recalls are 54.900% and 54.910%, with difference −0.010 [−1.094, +1.092]. We compute each baseline seed's metric before averaging three fixed seeds. These paired 95% intervals do not establish strict-recall superiority or equivalence.

Generalization. In the separate repaired four-scene Cambridge follow-up, D²10k minus seeding and Lloyd representatives gives −0.178 [−0.324, −0.065] and −0.118 [−0.268, +0.023] cm in scene-averaged median translation error. The qualitative conclusions persist on the 1,128 queries jointly valid across D² and all baseline seeds. Recall and failure rates retain all 1,158 queries. The Lloyd comparison remains inconclusive.

Resources. Historical retained-pool engineering tests with 80k candidates and 10k outputs took 91.49 versus 158.53 seconds per scene for D² versus seeding on one CPU core. The baseline explicitly constructs dense distances; these timings do not establish an intrinsic complexity advantage or expanded-pool localization accuracy. Historical 20k-to-10k measurements reduced index storage by 49.99%, total assets by 4.42%, and showed no online speedup versus seeding: +0.03 ms [−3.71, +3.95] over 224 paired queries. These costs are not measurements of the newly repaired pools.

Diagnostics and clarity. We distinguish GT-consistent correspondences from PnP inliers. Historical extreme failures had inliers concentrated on one or three query pixels; those queries remain in their full evaluations. We will clarify numerical safeguards, map notation, correspondence selection and Fig. 3 thresholds/units, and discuss SplatLoc and SceneSqueezer. Generalization to another localization backend remains untested.
