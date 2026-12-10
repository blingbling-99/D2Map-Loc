# Reviewer-addressed author response

[Evidence index](README.md) · [Detailed reviewer responses](REVIEWER_RESPONSES.md) · [Plain-text submission copy](RESPONSE_SUBMISSION.txt)

**Working author response, updated 10 December 2026; not submitted.**

**Body length: 398 whitespace-delimited words**, including the acknowledgment, reviewer labels and GitHub URL. The plain-text file contains only the submission body. Check the private form's counter when pasting.

The response opens with the strengths recognized by the reviewers, explains the task and shared evaluation basis, then connects each question to its controlled comparison, result and interpretation. It prioritizes 85AD's clarity concerns and the contribution, strong-baseline and outdoor-validation questions shared by 284F, 0D18 and 661E. Statistical conventions follow the results. The [detailed reviewer guide](REVIEWER_RESPONSES.md) provides the full explanations and source scopes.

The essential findings are stated in the response itself; the GitHub link supplies supporting details. Original review screenshots and verbatim review text are not deposited.

---

We thank all reviewers for their constructive feedback and for recognizing the practical motivation, offline design and controlled budget comparisons.

**85AD, 284F — Task and notation.** We select K original descriptor/XYZ pairs offline for camera localization, preserving the Gaussian scene and backend. M denotes the searchable map; M_{S_K} denotes its selected subset. Public-code ε_d=float32-tiny and ε_μ=10^-12 prevent zero-denominator normalization. We will clarify the introduction and Fig.3 caption, including definitions, axes, units and thresholds.

**Shared protocol.** We replaced joint-SfM initialization containing test-image geometry with training-observation maps at fixed public training-camera poses. All selectors share each scene's qualified candidate pool.

**284F, 0D18, 661E — Contribution and design evidence.** D² instantiates classical farthest-first as a training-free component for budgeted localization. Holding the pool, budget and backend fixed, normalization and iterative updates improve R@1cm/1° over NoNorm and OneShot by +8.694 [6.988, 10.459] and +1.471 [0.482, 2.482] percentage points. Normalization emphasizes descriptor direction; iterative updates reassess coverage after each selection. Both intervals remain positive at 25/50/100-frame blocks. Mean initialization fixes the start; its accuracy effect is reported separately.

**284F, 0D18, 661E — Strong baselines and outdoor validation.** Same-pool k-means++ seeding and full Lloyd representatives are now compared. D²-minus-baseline strict-recall differences at 10k are −0.139 [−0.722, +0.441] and −0.239 [−0.857, +0.384] points: D²'s point estimate is within 0.24 points of both. On the separate repaired four-scene Cambridge follow-up, scene-averaged median TE differences are −0.178 [−0.324, −0.065] and −0.118 [−0.268, +0.023] cm, respectively. The seeding improvement persists on jointly valid queries. This extends validation outdoors with the same backend.

**661E — Geometric evidence and positioning.** Historical matches within 5 pixels of the GT projection (D²/seeding: 618.2/625.3) and PnP inliers (1345.7/1334.8) distinguish correctness from solver consensus. SplatLoc combines learned descriptors with landmark selection; SceneSqueezer learns selection and quantization. D² selects existing pairs without additional training.

**4C1F, 284F, 0D18, 661E — Budgets and cost.** At 5k, D²-minus-seeding strict recall is −0.010 [−1.094, +1.092] points; versus Random, +1.271 [−0.100, +2.659]. Historical 20k-to-10k measurements reduce searchable-index storage by 49.99%, total assets by 4.42%. Historical single-core 80k-to-10k construction takes 91.49 seconds/scene for D² versus 158.53 for the measured dense-distance seeding implementation. Online timing and error tails are reported separately.

**All reviewers — Reliability.** All 17,000 indoor queries are evaluated; stochastic metrics are computed per seed before averaging three seeds. Indoor 95% intervals use 10,000 paired within-sequence 50-frame block resamples; Cambridge uses whole-sequence resampling. Failures remain in recall denominators.

Evidence: [https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal](https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal)
