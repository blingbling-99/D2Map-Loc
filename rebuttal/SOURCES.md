# Source register and artifact deposit

[Back to evidence index](README.md)

**Updated 9 December 2026.** Final indoor solving is author-reported complete. The original files remain unavailable in this repository; completion and artifact verification are separate statuses.

## Current source level

All numerical summaries in this snapshot were supplied by the authors in their reported experiment updates. Original experiment files have not yet been copied into this repository. The public CSVs are **new transcriptions**, not byte-identical copies of the sealed CSVs.

| Source ID | Reported experiment material | Original files deposited here? |
|---|---|---|
| S01 | Unified-backend 7-Scenes 5k summary, reported 6 December 2026; includes main_query_micro_final_unified_backend.csv and 5k paired results | No |
| S02 | CPU build/quality bridge, repaired OldHospital/four-scene Cambridge follow-up, and sparse-to-final analysis; reported 6 December 2026; FINAL_EXTENSION_REPORT.md, QUALITY_COST_TABLE.csv, SPARSE_DENSE_EFFECTS.csv | No |
| S03 | Full Lloyd representative study, reported 7 December 2026; FULL_CLUSTERING_REPORT.md, PAIRED_COMPARISONS.csv, per-scene/seed/query outputs | No |
| S04 | CPU scaling and Cambridge validity sensitivity, reported 8 December 2026; FINAL_REPORT.md, SCALABILITY_REPORT.md, CONSTRUCTION_TIMINGS.csv, CAMBRIDGE_VALIDITY_SENSITIVITY.csv, CAMBRIDGE_LEAVE_ONE_SCENE_OUT.csv | No |
| S05 | Training-observation rebuild, original initialization audit, and historical dense-tail replay reports | No |
| S06 | Normalization, one-shot, and initialization component results; reported 6 December 2026 | No |
| S07 | Qualified-pool run completion and two paired recall comparisons, reported 9 December 2026; QUALIFIED_POOL_EVIDENCE.zip, FINAL_REPORT.md, REBUTTAL_FACTS_EN.md, PAIRED_COMPARISONS.csv | No |

The authors reported successful run checks and archival hashes for these studies. This repository does not independently certify those claims until the underlying records and seals are deposited and checked.

## What has been checked for this public package

- Each reported comparison has an explicit direction, metric, unit, scope, and source label.
- Displayed differences and intervals are consistent between the summary CSVs, tables, and plot where displayed.
- Missing underlying artifact hashes remain null; no experiment hash has been fabricated.
- Public-package SHA-256 values identify the files in this snapshot. They do not certify original training data, maps, indices, or query outputs.
- No reviewer identities, review screenshots, private editor URLs, local service links, or machine credentials are included.

## Deposit the underlying evidence

A useful deposit contains selected, relevant scientific records rather than an entire experiment directory:

1. Final reports and decision/scope records for the cited runs.
2. Per-scene, per-seed, and paired-comparison CSVs.
3. Per-query scientific outputs with dataset-relative query identifiers and error/validity fields.
4. Official split inventories, candidate qualification tables, pool/index receipts, and applicable source audits.
5. Software/environment versions, seed identifiers, backend configuration, and original run seals.
6. Timing logs with measurement boundaries, repetition aggregation, and resource-contention exclusions explained.

Before publication, inspect exported files for private machine paths, account identifiers, credentials, and unpublished review text. Dataset images, pretrained models, and Gaussian maps are outside this aggregate-summary deposit.

For every deposited artifact, record:

- dataset, scene scope, method/seed/budget, and protocol version;
- original source filename and original run identifier without private absolute paths;
- original byte size and SHA-256 from the sealed record;
- deposited filename, byte size, and SHA-256;
- whether the deposited bytes are original or a redacted export;
- the exact checks performed and any unresolved mismatch.

If redaction changes bytes, preserve the distinction between the original sealed hash and the public export hash. Do not describe a redacted file as byte-identical to the original.

## Depositing the completed final candidate-repair output

The run is reported complete, with no old-pose reuse. The detailed repair classification, original completed matrix, input identities, arm-level results, and seals still need deposit. Publish any newly verified information as a new version, retaining the current and historical commits.

For any separate reuse claim, an unchanged row number is insufficient to certify equality if its candidate contents have changed. Do not combine new quality results with unrelated old timing results.

A confirmed result deposit should update evidence_manifest.json, the source table, and the public checksums. Only upgrade a verification status for checks actually completed.
