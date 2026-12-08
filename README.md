<p align="center">
  <img src="docs/assets/historical-v2-banner.svg" alt="Assam Road Inspection Benchmark — corrected historical evidence" width="100%"/>
</p>

<p align="center"><strong>Data availability and numerical reproducibility companion for</strong><br/>
<strong>Validation-Dependent Feature Utility and Realized Decision Reliability in Historical Flood Road Inspection</strong></p>

<p align="center">
  <a href="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/historical-v2-verification.yml"><img src="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/historical-v2-verification.yml/badge.svg" alt="Aggregate evidence verification"/></a>
  <a href="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/repository-validation.yml"><img src="https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/actions/workflows/repository-validation.yml/badge.svg" alt="Legacy validation"/></a>
  <a href="historical-v2/"><img src="https://img.shields.io/badge/evidence-historical--v2-167d87" alt="Historical v2"/></a>
  <a href="historical-v2/results/historical-v2/"><img src="https://img.shields.io/badge/tables-33%20CSV-24785f" alt="33 CSV tables"/></a>
  <a href="historical-v2/STAGING_MANIFEST.csv"><img src="https://img.shields.io/badge/integrity-SHA--256-416b9b" alt="SHA-256 integrity"/></a>
  <a href="CITATION.cff"><img src="https://img.shields.io/badge/citation-CITATION.cff-455b8c" alt="Citation metadata"/></a>
</p>
<p align="center">
  <a href="#study-at-a-glance">Study</a> · <a href="#visual-evidence">Figures</a> · <a href="#numerical-evidence">Evidence</a> · <a href="#reviewer-map">Reviewer map</a> · <a href="#reproducibility">Verification</a> · <a href="#citation">Citation</a>
</p>

> [!IMPORTANT]
> **Use historical-v2 for the current manuscript.** The earlier P10 V10.1 rainfall-dependent results had incomplete ERA5 coverage and out-of-domain interpolation. They remain accessible for traceability, not as corrected evidence. See the [correction notice](historical-v2/docs/LEGACY_CORRECTION_NOTICE_DRAFT.md) and [original frozen repository](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/tree/19622b443343033a07b7165a202a2470b74d59d7).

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

## Visual evidence

<p align="center"><img src="docs/assets/historical-v2-transfer.svg" alt="Macro average precision for static and combined predictors under chronological and buffered spatial validation" width="100%"/></p>

The same fixed families show a change in feature ranking across validation designs. Chronological results are event-macro averages; spatial results are strip-macro averages over mixed historical events. See [predictive metrics](historical-v2/results/historical-v2/predictive_metrics.csv).

<p align="center"><img src="docs/assets/historical-v2-decision.svg" alt="Mean realized worst-case capture differences by budget for LP-guided robust versus nominal and earlier robust selections" width="100%"/></p>

LP-guided rounding improves the predicted objective relative to the earlier robust heuristic, but realized capture can be worse than nominal risk ranking. Values are percentage-point differences across seven correlated contexts per budget, not independent replications. The same-solver comparison is reported separately below. See [budget results](historical-v2/results/historical-v2/inspection_budget_summary.csv).

## Numerical evidence

| Finding | Result |
|---|---:|
| Consistent family × regime × target reversal contrasts | 36 / 36 |
| Mean absolute numerical LP upper-bound gap, earlier robust selection | 0.02357 |
| Mean absolute numerical LP upper-bound gap, LP-guided rounding | 0.000060 |
| Mean realized worst-case capture, robust LP | 0.20378 |
| Mean realized worst-case capture, comparable nominal LP | 0.20464 |
| Mean realized worst-case capture, mean-utility LP | 0.17812 |
| Robust minus comparable nominal LP | −0.00086 (24 wins / 1 tie / 17 losses) |

These are descriptive historical results. Numerical optimization quality and realized decision reliability are distinct; no universal superiority or operational benefit is claimed.

## Reviewer map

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

## Reproducibility

From the repository root (Python 3.9+; standard library only):

```bash
python -I -B historical-v2/scripts/verify_aggregate_results.py
```

The verifier checks 42 manifest-listed files, including 33 CSV tables, and recomputes selected aggregate statistics. It does not rerun source imagery processing, model fitting or road-level inspection selection. The [immutable aggregate snapshot](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/tree/fb455f2a47b6e657e24d0b3048093c53f31d953e/historical-v2) is preserved byte-for-byte; the root presentation is updated separately.

## Data availability and scope

Raw satellite imagery, road databases, private working files and row-level prediction data are not redistributed in this corrected package. Historical reference normality, actual closures and prospective external generalization are not independently established. Costs and consequences are stylized proxies; numerical LP bounds are not exact-arithmetic certificates.

Road source: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. Contains modified Copernicus Climate Change Service information (2020–2023). Neither the European Commission nor ECMWF is responsible for any use of that information. Source-provider terms apply. See [data rights and attribution](historical-v2/docs/DATA_RIGHTS_AND_ATTRIBUTION.md). The existing MIT license covers applicable original code and documentation, not upstream data.

## Related research

Recent work by [Li et al. (2026)](https://doi.org/10.1007/s11069-026-08496-w) studies likelihood-robust crowd-report fusion, vehicle-specific passability and relief-dispatch decisions. Its Zhengzhou replay illustrates sensitivity to report timing and incomplete closure references. The Assam study instead addresses validation-dependent feature utility and realized exposure capture across historical events. The outcomes are different and no direct numerical superiority is claimed.

## Citation

**Sunilgar L. Gusai** · Faculty of Computer Applications, Marwadi University, India · [ORCID](https://orcid.org/0009-0004-0739-4812)  
**Manoharsinh R. Jadeja** · Department of Artificial Intelligence, Machine Learning and Data Science, Marwadi University, India · [ORCID](https://orcid.org/0000-0003-1833-4730)

Both authors contributed equally. Cite the [repository metadata](CITATION.cff) and the immutable commit used. The associated manuscript is prepared for journal submission; no publication DOI or acceptance is claimed.

## Version history

- **Historical-v2:** corrected aggregate evidence, validation controls and same-solver comparisons ([evidence directory](historical-v2/)).
- **Legacy P10 V10.1:** retained in the [original frozen snapshot](https://github.com/SunilgarGusai/Assam-Road-Inspection-Benchmark/tree/19622b443343033a07b7165a202a2470b74d59d7) with its original README, figures and citation metadata. The existing legacy validation remains a consistency check, not a confirmation of corrected scientific results.
