# Reviewer-addressed author response

[Evidence index](README.md) · [Detailed reviewer responses](REVIEWER_RESPONSES.md) · [Plain-text submission copy](RESPONSE_SUBMISSION.txt)

**Working author response, updated 10 December 2026.**

**Body length: 396 whitespace-delimited words**, including the acknowledgment, reviewer labels and GitHub URL. The plain-text file contains only the submission body. Check the private form's counter when pasting.

The acknowledgment identifies the practical motivation, offline design, controlled evaluation and public implementation. The following sentence distinguishes the additional clustering comparisons and outdoor validation. The response summarizes supported component effects, the repaired Cambridge follow-up and historical resource measurements. The full indoor/outdoor seeding and Lloyd comparisons remain in [Results](RESULTS.md); the [reviewer guide](REVIEWER_RESPONSES.md) provides detailed answers and source scopes.

The protocol correction, historical measurement scope and distinction between searchable-index and total-asset storage remain explicit. All scientific numbers, source tables, intervals, figures and original deposited files are unchanged from the previous version.

---

We thank the reviewers for their constructive comments and positive assessments of the practical motivation, fully offline design, controlled evaluation, and public implementation. Their feedback guided the additional same-pool clustering comparisons, outdoor validation, and detailed uncertainty and resource analyses.

**85AD, 284F — Clarity.** D² selects K original descriptor/XYZ pairs offline for camera localization, preserving the Gaussian scene and backend. M denotes the searchable map; M_{S_K} is its selected subset. In the public implementation, ε_d=float32-tiny and ε_μ=10^-12 are normalization safeguards. We will expand the introduction and Fig.3 caption with definitions, axes, units and thresholds.

**Shared protocol.** We rebuilt all seven indoor maps from training-image observations at fixed public training-camera poses, replacing joint-SfM initialization containing test-image geometry. Selectors share qualified pools.

**284F, 0D18, 661E — Design evidence.** D² provides deterministic, training-free landmark selection for Gaussian-map localization using farthest-first coverage in normalized descriptor space. At fixed pool, budget and backend, normalization and iterative updates improve R@1cm/1° over NoNorm and OneShot by +8.694 [6.988, 10.459] and +1.471 [0.482, 2.482] percentage points. Normalization emphasizes descriptor direction; iterative updates reassess coverage after each selection. Both intervals remain positive at 25/50/100-frame blocks. Mean-opposed initialization gives a deterministic starting point.

**284F, 0D18, 661E — Outdoor evidence and strong baselines.** On the repaired four-scene Cambridge follow-up with the same backend, D² reduces scene-averaged median translation error against same-pool k-means++ seeding by 0.178 cm (paired 95% CI [0.065, 0.324]); the reduction remains 0.165 cm [0.045, 0.327] on 1,128 jointly valid queries. Same-pool seeding and full Lloyd results for both datasets are linked.

**661E — Diagnostics and positioning.** Historical diagnostics report GT-projection agreement and PnP inliers separately to distinguish correspondence correctness from solver consensus. SplatLoc combines learned descriptors with landmark selection; SceneSqueezer learns selection and quantization. D² selects existing pairs without additional training.

**4C1F, 284F, 0D18, 661E — Budgets and cost.** The 5k evaluation covers all official queries, with paired recall, per-scene error quantiles and failure counts. Historical 20k-to-10k measurements show 49.99% lower searchable-index storage and 4.42% lower total assets. In the single-core benchmark on retained historical pools, D²'s 80k-to-10k construction takes 91.49 seconds/scene versus 158.53 for the measured dense-distance seeding implementation.

**All reviewers — Reliability.** All 17,000 indoor queries enter recall denominators. Stochastic metrics are computed per seed, then averaged across three seeds. Indoor 95% intervals use 10,000 paired within-sequence 50-frame block resamples; Cambridge uses whole-sequence resampling.

Supporting tables, paired confidence intervals, and protocol details: [https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal](https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal)
