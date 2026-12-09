# Current response draft

[Back to evidence index](README.md)

**Working author response, updated 9 December 2026; not submitted.** Sources and verification status are documented in the [source register](SOURCES.md). The body below is self-contained and contains no external evidence URL.

**Body length: 383 whitespace-delimited words**, including paragraph labels. Check the private submission form's counter before submission.

---

Contribution and protocol. D² provides training-free, offline selection of existing descriptor/XYZ pairs for budgeted Gaussian-map localization, preserving the Gaussian representation and localization backend. Its normalized-descriptor rule applies classical farthest-first. The implementation maintains one running coverage score per candidate, avoiding a dense pairwise distance matrix while preserving the original descriptor/geometry identities in the selected map. We replaced the original joint-SfM initialization, which included test-image geometry, with maps rebuilt from training-image observations at fixed public training-camera poses. All methods share each scene's qualified 20k pool, with nonzero descriptors and positive-depth training-fusion support.

Design evidence. On all 17,000 7-Scenes queries, normalization improves strict R@1cm/1° over NoNorm by +8.694 percentage points [6.988, 10.459]; iterative updates improve over OneShot by +1.471 [0.482, 2.482]. These repaired-pool ablations directly support the two design choices, with positive intervals at 25-, 50- and 100-frame block lengths. Every evaluated indoor query returns a valid pose. Stochastic metrics are computed per seed before averaging seeds 0, 1 and 2; indoor paired 95% intervals use 10,000 common resamples of 50-frame sequence blocks.

Strong baselines and budgets. D²10k, same-pool k-means++ seeding and Lloyd representatives achieve 58.400%, 58.539% and 58.639% strict recall. D²-minus-baseline differences are −0.139 [−0.722, +0.441] and −0.239 [−0.857, +0.384] points. At 5k, D² minus seeding is −0.010 [−1.094, +1.092]. At 10k, D²'s point estimate is within 0.24 percentage points of both clustering baselines. D²10k and Full20k both report 99.259% R@5cm/5°; halving the landmark budget reduces strict recall by 2.682 points [1.917, 3.471].

Outdoor evidence. In the separate repaired four-scene Cambridge follow-up, D²10k minus seeding and Lloyd gives −0.178 [−0.324, −0.065] and −0.118 [−0.268, +0.023] cm in scene-averaged median translation error. Both point estimates remain favorable on 1,128 jointly valid queries, with a negative interval against seeding; all 1,158 remain in recall/failure denominators. Cambridge intervals use whole-sequence resampling.

Practical cost. Historical retained-pool engineering measurements show 91.49 versus 158.53 seconds per scene for D² versus seeding at 80k-to-10k on one CPU core. These timings concern historical inputs and the specified dense-distance seeding implementation. Historical 20k-to-10k selection reduces searchable-index storage by 49.99% and total assets by 4.42%. The measured construction benefit concerns the offline stage; online latency is reported separately.

Clarity. We will specify numerical safeguards, map notation, correspondence selection and Fig. 3 thresholds/units, distinguish geometric correctness from PnP inliers, and clarify relations to SplatLoc and SceneSqueezer.
