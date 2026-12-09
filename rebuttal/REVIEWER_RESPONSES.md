# Reviewer-specific responses and supporting evidence

[Evidence index](README.md) · [400-word response](RESPONSE_DRAFT.md) · [Plain-text submission copy](RESPONSE_SUBMISSION.txt) · [Complete results](RESULTS.md)

**Updated 9 December 2026.** This page connects the author response to each reviewer's questions. The issue descriptions are author-written paraphrases keyed to the anonymous reviewer codes. The numerical sources and comparison scopes are linked beside the answers. The submitted manuscript and its Fig. 3 have not been edited by this documentation update.

## Where each question is answered

| Reviewer(s) | Question addressed | Direct answer and evidence |
|---|---|---|
| 85AD; also 284F | What practical problem is solved, and what do the notation and numerical constants mean? | Plain-language task, map/subset definitions, public-code normalization safeguards, and planned figure explanation in Section 1 |
| 85AD, 0D18, 4C1F | Are small changes supported by uncertainty estimates? | All official queries, seed-wise metrics, paired block intervals and complete distributions in Sections 1 and 5 |
| 284F, 0D18, 661E | What is the contribution relative to classical farthest-first, and where are the descriptor-space baselines? | Explicit classical-rule positioning, qualified same-pool seeding/Lloyd comparisons, and component ablations in Section 2 |
| 284F, 0D18, 661E | Does the evidence extend beyond indoor 7-Scenes? | Four-scene Cambridge follow-up and common-valid sensitivity in Section 3 |
| 0D18; also 4C1F | What does mean-based initialization contribute, and how should Native-KC be interpreted? | Initialization uncertainty and separation of independent-pool comparisons in Section 4 |
| 661E | Does descriptor coverage improve geometric matches or PnP, and how does the work relate to SplatLoc/SceneSqueezer? | Distinct geometric and solver statistics, and specific prior-work positioning in Section 5 |
| 4C1F, 284F, 0D18, 661E | What happens at 5k, including tails and failures? | Current qualified-pool recall/error table and historical tail diagnosis in Section 6 |
| 4C1F; also 661E | What is actually smaller or faster, and what happens with larger candidate pools? | Separate index/total storage, construction cost, online timing, and measurement scopes in Section 7 |

## 1. To 85AD: application, definitions, numerical safeguards, and uncertainty

### The practical task

The input is a completed localization map containing 3D landmarks and their appearance descriptors. Given a query image, the existing localization backend matches image features to those landmarks and estimates the camera's pose. D² performs one offline operation: retain exactly K original descriptor/XYZ pairs for a smaller searchable map. The stored descriptor values, 3D coordinates, Gaussian scene, and localization backend remain unchanged.

A clear notation for the revision is:

- M = {(x_i, d_i)} for i = 1,...,N: the complete searchable landmark map, with XYZ coordinate x_i and descriptor d_i.
- S_K: the selected set of K original row indices.
- M_{S_K} = {(x_i, d_i): i in S_K}: the selected searchable subset.
- The full Gaussian representation is a separate retained asset. Reducing M does not reduce the entire Gaussian scene by the same fraction.

This definition makes the intended application and the object being budgeted explicit.

### Numerical constants in the public implementation

The [public selector at the inspected code revision](https://github.com/blingbling-99/D2Map-Loc/blob/9bf2b63b2e57b9bfac8364e8495990ac048507db/d2map_loc/selector.py) uses two normalization safeguards:

| Operation | Public-code behavior | Role |
|---|---|---|
| Descriptor normalization | d / max(||d||_2, float32 tiny), with float32 tiny approximately 1.17549435 × 10^-38 | Keeps the normalization denominator positive |
| Normalization of the descriptor mean | PyTorch F.normalize, without an explicit eps argument; documented default eps = 10^-12 | Protects the mean-direction normalization when its norm is very small |

The float32 floor follows the chosen numeric representation; the mean guard follows the library default. These constants enter normalization denominators. They are not weights balancing a pose loss against a coverage loss.

The mean operation normalizes the average of the row-normalized descriptors. A zero mean remains zero under the safeguard, and fixed index-based tie-breaking determines the first selected row. Exact replay also requires the input order, dtype, library version, and device to remain fixed.

The final qualified-pool report explicitly gives eps_d = float32 tiny and requires nonzero, normalizable input descriptors. The experimental source revision and dependency receipts were not part of the three uploaded files, so the public-code eps_mu explanation is not presented as an independent audit of every historical run. [PyTorch's normalization definition](https://docs.pytorch.org/docs/main/generated/torch.nn.functional.normalize.html) documents the default and denominator formula.

### Figure and manuscript clarification

The proposed revision will explain the camera-localization task before the mathematics, define M and M_{S_K} at first use, and state the roles and values of both safeguards. Fig. 3's caption will specify the displayed quantities, axes, units, thresholds, aggregation, and the meaning of any intervals, together with a plain-language explanation of how to read each panel. D² will be placed consistently in the comparison tables as requested by 284F.

These are concrete planned manuscript changes. This evidence update does not claim to have modified or inspected a new compiled manuscript or the original figure.

### Statistical answer to the small-margin concern

The current indoor primary endpoint is query-micro R@1 cm/1° over all 17,000 official queries. Each stochastic method's metric is first computed for seeds 0, 1 and 2, then averaged. Main paired 95% intervals use 10,000 shared resamples of 50-frame blocks within sequences; 25- and 100-frame sensitivities are also deposited. The same resampled queries enter both methods in each contrast.

The repaired-pool ablations give positive intervals for normalization and iterative updates. The seeding/Lloyd comparisons quantify small observed localization differences with uncertainty. The response assigns those two findings different roles: the ablations support the design choices, while the strong baselines establish the measured operating point.

[Statistical conventions](METHODS_AND_STATISTICS.md) · [All primary comparisons](summaries/paired_results.csv) · [Original 4,608-row statistics](sources/qualified_pool_20261209/PAIRED_COMPARISONS.csv)

## 2. To 284F, 0D18 and 661E: contribution and strong baselines

### Contribution in relation to established selection methods

D² applies classical farthest-first selection in normalized descriptor space. For unit descriptors, squared Euclidean distance equals 2 minus twice the dot product, so the implemented minimum-maximum-similarity rule selects the farthest candidate from the current selected set in that space.

The contribution concerns a reproducible, training-free selection module for budgeted Gaussian-map localization, preserving original descriptor/geometry identities and the existing backend. Its empirical contribution is the controlled characterization of design choices, localization quality, and implementation cost. The mean-based initial center specifies a fixed starting rule. No new k-center approximation theorem is asserted.

The public implementation stores one running coverage score per candidate and updates it after each selection, avoiding a dense N-by-N distance cache. Its time complexity remains O(KNd). [Method definitions and classical sources](METHODS_AND_STATISTICS.md)

### The previously missing descriptor-space comparisons are now included

Within every scene, all arms use the same qualified 20k candidate pool, the same backend, and the same official queries. The new comparison includes both k-means++ seeding and full Lloyd clustering followed by extraction of unique real-landmark representatives.

| 10k method | Current strict recall |
|---|---:|
| D² | 58.400% |
| k-means++ seeding, three-seed mean | 58.539% |
| Lloyd representatives, three-seed mean | 58.639% |

| Current D²-minus-comparator contrast | Difference, pp [95% paired interval] |
|---|---:|
| Seeding10k | −0.139 [−0.722, +0.441] |
| Lloyd10k | −0.239 [−0.857, +0.384] |
| Random10k | +0.214 [−0.594, +1.024] |

D²'s observed strict-recall point estimate is within 0.24 percentage points of both clustering baselines. These intervals specify the uncertainty; the experiment did not test an equivalence or noninferiority margin.

The earlier Lloyd study also checked that Lloyd actually improved its descriptor clustering objective after projection to real representatives. That historical objective check is documented separately from the final repaired-pool localization results. A lower descriptor objective is not assumed to guarantee a lower pose error.

### Component effects are supported directly

| Current D²10k minus ablation | Strict-recall difference, pp [95% paired interval] |
|---|---:|
| NoNorm10k | +8.694 [+6.988, +10.459] |
| OneShot10k | +1.471 [+0.482, +2.482] |

Both intervals remain positive with 25-, 50-, and 100-frame blocks. Normalization makes the selection criterion depend on descriptor direction rather than raw magnitude; iterative updates recompute coverage after each added landmark. The measured ablations support these design choices within the evaluated selector. They do not turn the classical farthest-first rule into a new clustering theorem.

[Current results](RESULTS.md) · [Component diagnostics](DIAGNOSTICS.md) · [Block sensitivity](summaries/qualified_pool_block_sensitivity.csv)

## 3. To 284F, 0D18 and 661E: outdoor validation and scope

The separate repaired Cambridge follow-up covers KingsCollege, OldHospital, ShopFacade, and StMarysChurch: 1,158 official queries. The reported endpoint averages each scene's median translation error equally after computing the per-seed metric and averaging seeds.

| D²10k minus baseline | Each method's valid queries, cm [95% interval] | Common-valid intersection, cm [95% interval] |
|---|---:|---:|
| k-means++ seeding | −0.178 [−0.324, −0.065] | −0.165 [−0.327, −0.045] |
| Lloyd representatives | −0.118 [−0.268, +0.023] | −0.106 [−0.262, +0.035] |

The common-valid intersection contains 1,128 queries. All 1,158 remain in recall and failure-rate denominators. Intervals use 5,000 paired whole-sequence resamples within scenes. The negative interval against seeding persists under both valid-query definitions; the Lloyd point estimates are also favorable with intervals spanning zero.

This adds outdoor dataset evidence using the same localization backend. Transfer to another backend or descriptor family has not been measured. The selector's simple descriptor/XYZ interface is an implementation property, not a substitute for such an experiment.

The four-scene results belong to the repaired follow-up. They do not retroactively qualify the blocked original OldHospital pool. [Cambridge results and provenance](RESULTS.md) · [Source register](SOURCES.md)

## 4. To 0D18: initialization, Random, and the independent Native-KC reference

The historical same-pool D²10k-minus-RandomInit-DD10k strict-recall difference is −0.129 pp [−0.629, +0.351]. Its role is to quantify the initialization effect. A mean-based start supplies a fixed starting rule; the available interval does not establish an accuracy advantage for that initialization.

RandomInit-DD was not part of the final qualified-pool matrix. The current positive NoNorm and OneShot ablations therefore answer the normalization and iterative-update questions separately from the initialization question.

The qualified-pool comparisons against Random are +0.214 pp [−0.594, +1.024] at 10k and +1.271 pp [−0.100, +2.659] at 5k. Those full intervals remain visible. The frozen 50-frame 5k interval stays primary even though the 25-frame sensitivity excludes zero.

The original Native-KC result used an independently constructed candidate pool. It remains a descriptive cross-pool reference. No native-KC result is presented as a matched same-pool victory or as part of the final qualified-pool matrix.

[Initialization and stages](DIAGNOSTICS.md) · [Historical contrasts](summaries/historical_retained_pool_paired_results.csv) · [Current comparisons](summaries/paired_results.csv)

## 5. To 661E: geometry, PnP, and related work

### Correspondence correctness and solver consensus

The reported historical 10k diagnostics use 4,096 candidate pairs actually submitted per query:

| Measure | D² | Seeding |
|---|---:|---:|
| Mean pairs within 5 pixels of the GT projection | 618.2 | 625.3 |
| Mean sparse PnP inliers | 1,345.7 | 1,334.8 |
| GT-5-pixel count / 4,096, approximately | 15.09% | 15.27% |
| PnP-inlier count / 4,096, approximately | 32.85% | 32.59% |

The percentages are descriptive calculations from rounded mean counts. They are fractions of submitted pairs, not recall over all possible ground-truth correspondences. The GT test and PnP consensus test measure different properties, so the larger PnP count is not described as more GT-correct matches.

The historical sparse-to-final change in the D²-minus-seeding strict-recall difference is −0.471 pp [−1.167, +0.233] at 10k and −0.351 pp [−1.392, +0.667] at 5k. This separates matcher/solver stages without attributing an unestablished hidden advantage to dense refinement.

These diagnostics concern the historical retained pools. The final qualified-pool deposit supplies new pose metrics and paired statistics, not a new full correspondence-level audit. [Diagnostic scope and data](DIAGNOSTICS.md)

### Positioning relative to SplatLoc and SceneSqueezer

[SplatLoc](https://zju3dv.github.io/splatloc/) develops a learned scene-specific descriptor decoder, selects salient Gaussian landmarks, and regularizes key primitives. [SceneSqueezer](https://openaccess.thecvf.com/content/CVPR2022/papers/Yang_SceneSqueezer_Learning_To_Compress_Scene_for_Camera_Relocalization_CVPR_2022_paper.pdf) combines co-visible frame clustering, learned point selection, and learned feature quantization.

D² operates on a completed map: its additional operation selects existing descriptor/XYZ pairs without learning a selector or changing the stored pairs, Gaussian representation, or backend. This defines the intervention being evaluated. Neither prior method was run as an end-to-end matched comparator here, so these descriptions establish positioning rather than a measured performance ranking.

The manuscript revision will cite and discuss both methods explicitly, together with the classical farthest-first and k-means++ sources.

## 6. To 4C1F, 284F, 0D18 and 661E: 5k behavior, tails, and failures

The final qualified-pool comparison evaluates every method on all 17,000 official queries.

| Current 5k arm | Strict recall | Mean TE, cm | Median TE, cm | Invalid final poses |
|---|---:|---:|---:|---:|
| D²5k | 54.900% | 1.752 | 0.932 | 0 |
| Seeding5k, three-seed mean | 54.910% | 1.750 | 0.928 | 0 |
| Random5k, three-seed mean | 53.629% | 2.205 | 0.948 | 0 |

D²-minus-seeding strict recall is −0.010 pp [−1.094, +1.092]; D²-minus-Random is +1.271 pp [−0.100, +2.659]. Mean TE differences are approximately +0.002 cm [−0.540, +0.519] against seeding and −0.453 cm [−1.349, +0.132] against Random.

The [report](sources/qualified_pool_20261209/FINAL_REPORT.md) includes mean, median, p95, p99, p99.9 and maximum errors. The [source CSV](sources/qualified_pool_20261209/PAIRED_COMPARISONS.csv) includes per-scene comparisons, query-micro/scene-equal scopes, and the available endpoint/block sensitivities. No failing query was removed to improve the averages.

Historical extreme-query replays identified 546 dense inliers concentrated at one query pixel in Stairs and 1,104 at three pixels in Heads. These findings explain why inlier counts need spatial/geometric context; they are retained as historical diagnostics and are not mixed into the current results.

At 10k, the reported secondary R@5 cm/5° point estimate is 99.259% for both D²10k and Full20k, with a paired difference of 0.000 pp [−0.153, +0.159]. The primary R@1 cm/1° decreases by 2.682 pp [1.917, 3.471] at half the landmark budget. Both thresholds define the observed budget tradeoff.

## 7. To 4C1F and 661E: resource accounting and larger candidate pools

### Index footprint and total assets

Historical 20k-to-10k measurements show a 49.99% reduction in searchable-index storage and a 4.42% reduction in complete deployment assets. The full Gaussian and fixed backend assets remain. The response identifies the searchable index as the intended budgeted object.

### Construction scalability

Historical retained-pool, single-core measurements construct 10k-landmark indices from 20k, 40k and 80k candidates. At 80k, measured per-scene build times are 91.49 s for D², 158.53 s for seeding, and 518.03 s for seeding plus Lloyd and real-representative extraction.

D²'s measured time is 42.3% below that seeding implementation at 80k. The seeding baseline explicitly constructs dense distances; its measured 48.53 GiB peak is implementation-specific. D²'s measured peak is 0.77 GiB. These are construction-process measurements, not online query-memory measurements or intrinsic memory lower bounds for k-means++.

The historical scaling inputs retain unsupported prefix rows, so these are engineering timing curves. No qualified-pool 40k/80k localization-quality curve is claimed. The asymptotic selection time remains O(KNd).

### Online costs are a separate measurement

In the historical 224-query paired comparison, CPU-built D²10k and seeding10k have end-to-end times of 245.02 and 244.98 ms, with paired difference +0.03 ms [−3.71, +3.95]. A separate Full20k-versus-D²10k measurement reports 229.35 versus 249.87 ms. Reducing the searchable index therefore does not establish end-to-end acceleration.

Dedicated online peak-query memory and new timing on the final qualified pools are not available in this evidence deposit. [Complete cost tables and measurement boundaries](COSTS.md)

## 8. Shared evaluation correction and source access

The original joint-SfM initialization contained test-image geometry. Current indoor conclusions use maps rebuilt from training-image observations at fixed public training-camera poses, followed by a common candidate-qualification repair. All methods share the repaired pool within each scene. The final report documents 140 complete units and 340,000 new query solves, with zero old-pose reuse, missing, duplicate or extra queries, and execution exceptions.

The original final report, English facts, and full paired CSV are deposited unchanged. Source-file consistency and public-copy hashes have been checked. Original per-query outputs, pointwise support files, the original run seal, and complete experiment environment receipts are outside this three-file deposit. Their absence is kept distinct from the checks performed on the received reports/statistics.

[Protocol lineage](PROTOCOL_AND_PROVENANCE.md) · [Original uploaded files](sources/qualified_pool_20261209/README.md) · [Source register and checks](SOURCES.md)

The 400-word response states the essential evidence in the response itself. This page supplies the reviewer-specific explanation and supporting tables for readers who follow the GitHub link.
