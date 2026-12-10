# Reviewer-addressed author response

[Evidence index](README.md) · [Detailed reviewer responses](REVIEWER_RESPONSES.md) · [Plain-text submission copy](RESPONSE_SUBMISSION.txt)

**Working author response, updated 10 December 2026.**

**Body length: 386 whitespace-delimited words**, including the acknowledgment, reviewer labels and GitHub URL. The plain-text file contains only the submission body. Check the private form's counter when pasting.

The response foregrounds the supported design effects, the outdoor error reduction against descriptor-space k-means++ seeding, and measured offline value. The outdoor paragraph expresses error reduction as baseline minus D² and includes the common-valid sensitivity result. The full same-pool indoor/outdoor seeding and Lloyd estimates remain in [Results](RESULTS.md), and the [reviewer guide](REVIEWER_RESPONSES.md) provides detailed answers and source scopes.

The GitHub link supplies the complete comparator tables and supporting details.

---

We thank all reviewers for their constructive feedback and for recognizing the practical motivation, offline design and controlled budget comparisons.

**85AD, 284F — Task and notation.** D² selects K original descriptor/XYZ pairs offline for camera localization, preserving the Gaussian scene and backend. M denotes the searchable map; M_{S_K} denotes its selected subset. Public-code ε_d=float32-tiny and ε_μ=10^-12 ensure well-defined descriptor/mean normalization. We will clarify the introduction and Fig.3 caption with definitions, axes, units and thresholds.

**Shared protocol.** Our indoor results use maps rebuilt from training-image observations at fixed public training-camera poses, replacing joint-SfM initialization containing test-image geometry. Selectors share each scene's qualified pool.

**284F, 0D18, 661E — Contribution and design evidence.** D² integrates classical farthest-first into training-free selection for budgeted Gaussian-map localization. Holding the pool, budget and backend fixed, normalization and iterative updates improve R@1cm/1° over NoNorm and OneShot by +8.694 [6.988, 10.459] and +1.471 [0.482, 2.482] percentage points. Normalization emphasizes descriptor direction; iterative updates reassess coverage after each selection. Both intervals remain positive at 25/50/100-frame blocks. Mean-opposed initialization fixes the starting rule.

**284F, 0D18, 661E — Outdoor evidence and strong baselines.** On the repaired four-scene Cambridge evaluation, D² reduces scene-averaged median translation error against same-pool k-means++ seeding by 0.178 cm (95% CI [0.065, 0.324]). The reduction remains 0.165 cm [0.045, 0.327] on 1,128 jointly valid queries, using the same backend. We completed same-pool seeding and full Lloyd comparisons on both datasets; all paired results are linked.

**661E — Geometric evidence and positioning.** Historical matches within 5 pixels of GT projection (D²/seeding: 618.2/625.3) and PnP inliers (1345.7/1334.8) characterize geometric correctness and solver consensus. SplatLoc combines learned descriptors with landmark selection; SceneSqueezer learns selection and quantization. D² preserves existing pairs without additional training.

**4C1F, 284F, 0D18, 661E — Budgets and cost.** At 5k, D²-minus-seeding strict recall is −0.010 [−1.094, +1.092] points; versus Random, +1.271 [−0.100, +2.659]. Historical 20k-to-10k measurements show 49.99% lower searchable-index storage and 4.42% lower total assets. In the historical single-core 80k-to-10k benchmark, D² builds indices in 91.49 seconds/scene versus 158.53 for the measured dense-distance seeding implementation. Evidence includes online timing, per-scene tails and failures.

**All reviewers — Reliability.** All 17,000 indoor queries are evaluated; stochastic metrics are computed per seed before averaging three seeds. Indoor 95% intervals use 10,000 paired within-sequence 50-frame block resamples; Cambridge uses whole-sequence resampling. All queries enter recall denominators.

Evidence: [https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal](https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal)
