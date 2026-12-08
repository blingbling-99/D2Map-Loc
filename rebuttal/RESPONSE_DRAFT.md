# Current response draft

[Back to evidence index](README.md)

**Provisional, 8 December 2026.** This draft uses the current author-reported evidence. Final indoor candidate-qualification repair results are pending. It is not represented as a response already submitted to the conference.

The body below contains 376 whitespace-delimited words, including its paragraph labels. The submission form may count differently. No external evidence URL is embedded in the body.

---

Scope and protocol. D² selects existing descriptor/XYZ pairs for a smaller searchable index while retaining the Gaussian scene and localization backend. Selection is offline and requires no retraining. For unit-norm descriptors, its rule is classical farthest-first. We rebuilt all seven maps from training observations at fixed public training-camera poses, replacing the original initialization that used test-image geometry. A subsequent audit identified 1,630/140,000 retained candidate rows lacking prescribed training-support evidence. The indoor measurements below use the rebuilt maps with these retained pools; candidate-qualification repair remains pending.

Baselines and generalization. On 17,000 7-Scenes queries, D²10k minus k-means++ seeding and Lloyd representatives gives −0.135 [−0.775, +0.504] and −0.049 [−0.651, +0.571] percentage points in R@1cm/1°. At 5k, the difference versus seeding is −0.102 [−1.284, +1.065] points. Strict-recall superiority is therefore not established. In the repaired four-scene Cambridge follow-up at 10k, the corresponding differences in scene-averaged median translation error are −0.178 [−0.324, −0.065] and −0.118 [−0.268, +0.023] cm. These conclusions persist on the 1,128 queries jointly valid across D² and all baseline seeds. Recall and failure rates include all 1,158 queries. Intervals are paired 95% bootstrap estimates; metrics are computed separately before averaging seeds.

Mechanism. Against seeding at 10k, D² averages 618.2 versus 625.3 sparse correspondences within five pixels of ground-truth projections, despite 1345.7 versus 1334.8 PnP inliers. We separate geometric correctness from solver inlier counts. Historical component ablations require the same candidate-qualification recheck.

Cost and failure analysis. Construction tests with 80k candidates and 10k outputs took 91.49 versus 158.53 seconds per scene for D² versus seeding on one CPU core. These engineering timings retain historical prefixes and use a dense-distance baseline implementation; localization at this pool size is untested. With 20k pools, selecting 10k cuts index storage by 49.99%, but total deployment assets by only 4.42%. Across 224 paired queries, online latency versus seeding differs by +0.03 ms [−3.71, +3.95], providing no evidence of acceleration. Historical tail replays showed inliers concentrated on one or three query pixels; those queries remain in their respective full evaluations.

Clarity and positioning. We will explain the numerical safeguards, define the map notation, specify correspondence selection, thresholds and units in Fig. 3, and discuss SplatLoc and SceneSqueezer. We delimit the contribution to descriptor-based budgeted selection and its measured quality–construction-cost tradeoff; broader backend generalization remains untested.
