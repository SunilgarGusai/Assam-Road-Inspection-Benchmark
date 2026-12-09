<p align="center">
  <img src="docs/assets/historical-v2-classic-banner.gif" alt="Assam Road Inspection Benchmark — corrected historical evidence" width="100%"/>
</p>

<h1 align="center">Assam Road Inspection Benchmark</h1>

<p align="center"><strong>Data availability and numerical reproducibility companion for</strong><br/>
<strong>Validation-Dependent Feature Utility and Realized Decision Reliability in Historical Flood Road Inspection</strong></p>

<p align="center">
  <a href="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/historical-v2-verification.yml"><img src="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/historical-v2-verification.yml/badge.svg" alt="Aggregate evidence verification"/></a>
  <a href="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/repository-validation.yml"><img src="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/repository-validation.yml/badge.svg" alt="Legacy validation"/></a>
  <a href="historical-v2/"><img src="https://img.shields.io/badge/evidence-historical--v2-167d87" alt="Historical v2"/></a>
  <a href="historical-v2/results/historical-v2/"><img src="https://img.shields.io/badge/tables-33%20CSV-24785f" alt="33 CSV tables"/></a>
  <a href="historical-v2/STAGING_MANIFEST.csv"><img src="https://img.shields.io/badge/integrity-SHA--256-416b9b" alt="SHA-256 integrity"/></a>
  <a href="historical-v2/"><img src="https://img.shields.io/badge/events-4%20%282020%E2%80%932023%29-2563eb" alt="Four historical events"/></a>
  <a href="historical-v2/"><img src="https://img.shields.io/badge/eligible-211%2C175-0f766e" alt="211,175 eligible observations"/></a>
  <a href="historical-v2/scripts/verify_aggregate_results.py"><img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&amp;logoColor=white" alt="Python 3.9+"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/original%20code-MIT-blue" alt="MIT code license"/></a>
  <a href="CITATION.cff"><img src="https://img.shields.io/badge/citation-CITATION.cff-455b8c" alt="Citation metadata"/></a>
</p>
<p align="center">
  <a href="#study-at-a-glance">Study</a> • <a href="#method-at-a-glance">Method</a> • <a href="#key-evidence">Evidence</a> • <a href="#calculations">Calculations</a> • <a href="#reproducibility">Reproducibility</a> • <a href="#result-to-source-map">Result map</a> • <a href="#repository-structure">Structure</a> • <a href="#authors">Authors</a>
</p>

---

> [!IMPORTANT]
> **Use historical-v2 for the current manuscript.** The earlier P10 V10.1 rainfall-dependent results had incomplete ERA5 coverage and out-of-domain interpolation. They remain accessible for traceability, not as corrected evidence. See the [correction notice](historical-v2/docs/LEGACY_CORRECTION_NOTICE_DRAFT.md) and [original frozen repository](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/tree/19622b443343033a07b7165a202a2470b74d59d7).

## Why this repository?

Flood-response decisions require more than a map of possible inundation. They require a defensible choice of which road links to inspect first, under limited capacity and uncertain exposure predictions.

> **Central research question:** Does a feature set that performs well under one validation design also support transferable predictions and reliable realized inspection decisions?

The corrected benchmark separates three questions: predictive transfer, calibration and numerical optimization versus realized capture. It deliberately retains unfavorable comparisons. This is a research-data companion, not a manuscript mirror or a complete raw-data pipeline.

## Study at a glance

Flood-road inspection decisions depend on both the transferability of predicted exposure scores and their usefulness under limited inspection budgets. This retrospective study evaluates four historical Assam flood acquisition pairs. Its target is a **reference-dependent SAR exposure proxy**, not verified road closure or passability.

| Study dimension | Corrected historical scope |
|---|---:|
| Historical flood events | 4 (2020–2023) |
| Event-specific road-edge records | 258,560 |
| Eligible edge-event observations | 211,175 |
| Medium-mask positive observations | 2,487 (1.178%) |
| Fixed model families | Logistic regression, Extra Trees, MLP |
| Validation regimes | Chronological, ordinary LOEO, identity-purged LOEO, 5-km buffered spatial |
| Inspection budgets | 1%, 2.5%, 5%, 10%, 15%, 20% |
| Public aggregate tables | 33 |
| Target sensitivity | Strict, medium and liberal SAR masks |
| Spatial sensitivity | 0, 1 and 5 km separation controls |
| Decision instances | 42 context-budget combinations |
| Comparable scalar LP instances | 84 |
| Hindsight oracle instances | 18 (unique event-budget pairs) |

## Method at a glance

<p align="center">
  <img src="docs/assets/historical-v2-classic-workflow.svg" alt="Four-stage corrected historical calculation path" width="100%"/>
</p>

1. **Historical flood evidence:** reconstruct archived Sentinel-1 exposure targets and verify eligible road-edge support.
2. **Predictors:** historical road and terrain attributes, repaired rainfall coverage, and static/rainfall/combined feature regimes.
3. **Transfer validation:** compare fixed model families under chronological, leave-one-event-out, identity-purged and buffered spatial designs; test calibration and sensitivity.
4. **Inspection decisions:** finite-scenario max-min objective, feasible LP-guided rounding, matched objective comparisons and retrospective oracle bounds.

See [algorithm specification](historical-v2/docs/ALGORITHM_SPECIFICATION_DRAFT.md) and [claim map](historical-v2/docs/CLAIM_TO_ARTIFACT.md). The archived [legacy method protocol](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/blob/19622b443343033a07b7165a202a2470b74d59d7/docs/METHOD_PROTOCOL.md) describes the earlier version only.

## Key evidence

### Transfer-regime snapshot

<p align="center"><img src="docs/assets/historical-v2-transfer.svg" alt="Macro average precision for static and combined predictors under chronological and buffered spatial validation" width="100%"/></p>

The same fixed families show a change in feature ranking across validation designs. Chronological results are event-macro averages; spatial results are strip-macro averages over mixed historical events. See [predictive metrics](historical-v2/results/historical-v2/predictive_metrics.csv).

### Decision-policy snapshot

<p align="center"><img src="docs/assets/historical-v2-decision.svg" alt="Mean realized worst-case capture differences by budget for LP-guided robust versus nominal and earlier robust selections" width="100%"/></p>

LP-guided rounding improves the predicted objective relative to the earlier robust heuristic, but realized capture can be worse than nominal risk ranking. Values are percentage-point differences across seven correlated contexts per budget, not independent replications. The same-solver comparison is reported separately below. See [budget results](historical-v2/results/historical-v2/inspection_budget_summary.csv).

### Numerical evidence

| Finding | Result |
|---|---:|
| Consistent family × regime × target reversal contrasts | 36 / 36 |
| Mean absolute numerical LP upper-bound gap, earlier robust selection | 0.02357 |
| Mean absolute numerical LP upper-bound gap, LP-guided rounding | 0.000060 |
| Mean realized worst-case capture, robust LP | 0.20378 |
| Mean realized worst-case capture, comparable nominal LP | 0.20464 |
| Mean realized worst-case capture, mean-utility LP | 0.17812 |
| Robust minus comparable nominal LP | −0.00086 (24 wins / 1 tie / 17 losses) |

<p align="center">
  <img src="docs/assets/historical-v2-classic-same-solver.svg" alt="Same-solver realized capture comparison and numerical optimization gap" width="100%"/>
</p>

The comparable nominal LP is a different comparator from the nominal risk ranking in the preceding budget figure. The matched LP results are not evidence that robust optimization always improves outcomes.

These are descriptive historical results. Numerical optimization quality and realized decision reliability are distinct; no universal superiority or operational benefit is claimed.

## Calculations

The public calculation path distinguishes the forecast score, the predicted finite-scenario objective and realized historical proxy capture.

| Calculation | Interpretation |
|---|---|
| Road exposure fraction | Share of sampled road points intersecting the archived SAR mask; the primary positive threshold is 10% |
| Macro average precision | Mean of the applicable event-level or strip-level AP values, not a pooled score |
| Robust selection | Maximize the minimum normalized utility over the finite prediction/consequence scenarios, subject to three stylized cost constraints |
| LP relaxation and feasible rounding | Numerical upper bound and feasible binary selection; not a formal exact-arithmetic certificate |
| Realized capture | Retrospective exposure-proxy utility of selected roads; not a measured dispatch benefit |
| Hindsight oracle | Label-informed bound used only for retrospective regret analysis, not a deployable selector |

The [algorithm specification](historical-v2/docs/ALGORITHM_SPECIFICATION_DRAFT.md) and [aggregate reproducibility scope](historical-v2/docs/AGGREGATE_REPRODUCIBILITY.md) define the public verification boundary.

## Reproducibility

From the repository root (Python 3.9+; standard library only):

```bash
python -I -B historical-v2/scripts/verify_aggregate_results.py
```

The verifier checks 42 manifest-listed files, including 33 CSV tables, and recomputes selected aggregate statistics. It does not rerun source imagery processing, model fitting or road-level inspection selection. The [immutable aggregate snapshot](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/tree/fb455f2a47b6e657e24d0b3048093c53f31d953e/historical-v2) is preserved byte-for-byte; the root presentation is updated separately.

## Result-to-source map

| Evidence | Source |
|---|---|
| SAR acquisition pairs, thresholds and areas | [CSV](historical-v2/results/historical-v2/sar_event_pairs_thresholds_areas.csv) |
| Predictive metrics across validation designs | [CSV](historical-v2/results/historical-v2/predictive_metrics.csv) |
| Nested-target feature reversal | [CSV](historical-v2/results/historical-v2/target_target_feature_reversal.csv) |
| Training-size and spatial controls | [Logistic](historical-v2/results/historical-v2/control_summary.csv) · [Extra Trees](historical-v2/results/historical-v2/et_control_summary.csv) · [MLP](historical-v2/results/historical-v2/mlp_control_summary.csv) |
| Rainfall permutation and event context | [Permutation](historical-v2/results/historical-v2/rain_permutation_control_summary.csv) · [Context](historical-v2/results/historical-v2/event_context_event_context_fold_metrics.csv) |
| Alternative model weighting | [CSV](historical-v2/results/historical-v2/tuning_outer_macro_summary.csv) |
| Calibration and prevalence comparators | [CSV](historical-v2/results/historical-v2/calibration_paired_baseline_metrics.csv) |
| Budget and realized capture | [CSV](historical-v2/results/historical-v2/inspection_budget_summary.csv) |
| Same-solver objective comparison | [CSV](historical-v2/results/historical-v2/matched_lp_matched_lp_comparisons.csv) |
| Hindsight oracle and regret | [Bounds](historical-v2/results/historical-v2/oracle_oracle_bounds.csv) · [Regret](historical-v2/results/historical-v2/oracle_policy_regret_intervals.csv) |
| Structural and random controls | [CSV](historical-v2/results/historical-v2/baseline_baseline_outcomes.csv) |
| Complete claim-to-artifact map | [Documentation](historical-v2/docs/CLAIM_TO_ARTIFACT.md) |
| Algorithm and reproducibility scope | [Algorithm](historical-v2/docs/ALGORITHM_SPECIFICATION_DRAFT.md) · [Scope](historical-v2/docs/AGGREGATE_REPRODUCIBILITY.md) |

## Repository structure

```text
.
├── historical-v2/                # CURRENT corrected scientific evidence
│   ├── docs/                      # methods, correction, attribution, claim map
│   ├── results/historical-v2/      # 33 aggregate CSV tables
│   ├── scripts/                   # standard-library aggregate verifier
│   ├── STAGING_MANIFEST.csv        # 42 integrity-checked files
│   └── CITATION.cff                # version-specific metadata
├── docs/assets/                    # current and archived repository graphics
├── .github/workflows/              # aggregate and legacy validation
├── results/frozen/                # LEGACY P10 V10.1 (not corrected evidence)
├── audits/                        # archived legacy audit records
├── scripts/                       # legacy verification helpers
├── config/                        # legacy public study configuration
├── CITATION.cff                    # current citation metadata
└── README.md                       # current reviewer-facing guide
```

## Scientific scope and limitations

Raw satellite imagery, road databases, private working files and row-level prediction data are not redistributed in this corrected package. Historical reference normality, actual closures and prospective external generalization are not independently established. Costs and consequences are stylized proxies; numerical LP bounds are not exact-arithmetic certificates.

### Public data policy

The underlying source families include Sentinel-1, ERA5, CHIRPS, SRTM and dated OpenStreetMap extracts. The [legacy source manifest](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/blob/19622b443343033a07b7165a202a2470b74d59d7/docs/DATA_SOURCE_MANIFEST.md) documents the original acquisition lineage; read the corrected historical-v2 rights and correction notes for the current analysis.

Road source: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. Contains modified Copernicus Climate Change Service information (2020–2023). Neither the European Commission nor ECMWF is responsible for any use of that information. Source-provider terms apply. See [data rights and attribution](historical-v2/docs/DATA_RIGHTS_AND_ATTRIBUTION.md). The existing MIT license covers applicable original code and documentation, not upstream data.

## Related research

Recent work by [Li et al. (2026)](https://doi.org/10.1007/s11069-026-08496-w) studies likelihood-robust crowd-report fusion, vehicle-specific passability and relief-dispatch decisions. Its Zhengzhou replay illustrates sensitivity to report timing and incomplete closure references. The Assam study instead addresses validation-dependent feature utility and realized exposure capture across historical events. The outcomes are different and no direct numerical superiority is claimed.

## Authors

- **Sunilgar L. Gusai** — corresponding author, Faculty of Computer Applications, Marwadi University, Rajkot, India. Ph.D. in mathematics, Saurashtra University (2026); Assistant Professor and Program Head for Data Science Programs. Research interests include spectral graph theory, graph energy measures, network resilience, data-driven decision support, quantitative structure–property relationships, and reproducible computational evaluation. ORCID: [0009-0004-0739-4812](https://orcid.org/0009-0004-0739-4812).
- **Manoharsinh R. Jadeja** — Department of Artificial Intelligence, Machine Learning and Data Science, Marwadi University, Rajkot, India. Ph.D., Saurashtra University (2023), with doctoral research in algebraic graph theory; Assistant Professor. Research interests include algebraic graph theory, graph spectra, graph invariants, mathematical modeling, and graph-theoretic methods for complex networks and computational problems. ORCID: [0000-0003-1833-4730](https://orcid.org/0000-0003-1833-4730).

Both authors contributed equally to the associated PAPER004 study. These biographies are retained from the original public repository.

## Citation

Cite the [current repository metadata](CITATION.cff) and the immutable commit used. The associated manuscript is prepared for journal submission; no publication DOI or acceptance is claimed.

The [manuscript-linked snapshot](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/tree/8b5d5ef18b84a8cbc3bfc222f919463ea844c2be) is retained exactly. This landing-page design is a presentation-only update to that snapshot.

## Version history

- **Historical-v2:** corrected aggregate evidence, validation controls and same-solver comparisons ([evidence directory](historical-v2/)).
- **Legacy P10 V10.1:** retained in the [original frozen snapshot](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/tree/19622b443343033a07b7165a202a2470b74d59d7) with its original README, figures and citation metadata. The existing legacy validation remains a consistency check, not a confirmation of corrected scientific results.

## License

Original repository code and documentation are covered by the applicable MIT license. External source data retain their provider terms; see [third-party licenses](THIRD_PARTY_LICENSES.md) and [corrected data rights and attribution](historical-v2/docs/DATA_RIGHTS_AND_ATTRIBUTION.md).
