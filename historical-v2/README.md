# Assam Road Inspection Benchmark
## Corrected historical analysis — v2.0.0
**Historical aggregate-evidence package.**
Historical scope: four Assam SAR acquisition pairs (2020–2023). The outcomes are reference-dependent SAR change/exposure proxies, not observed closures, total inundation or operational probabilities.

### Results at a glance
| Quantity | Verified result |
|---|---:|
| Historical road-edge records | 258,560 |
| Eligible observations | 211,175 |
| Medium proxy positives | 2,487 |
| Consistent family/regime/target reversal contrasts | 36 / 36 |
| Mean realized worst-case capture: robust LP | 0.20378 |
| Mean realized worst-case capture: nominal LP | 0.20464 |
| Mean realized worst-case capture: mean-utility LP | 0.17812 |

Static predictors lead combined predictors under the historical event-based regimes; combined predictors lead under mixed-event buffered spatial validation. Comparable nominal LP slightly outperforms robust LP on mean realized capture. The hindsight oracle is not a deployable policy.

### Version history
The prior P10 V10.1 analysis is preserved at commit 19622b443343033a07b7165a202a2470b74d59d7. See [correction notice](docs/LEGACY_CORRECTION_NOTICE_DRAFT.md) before interpreting legacy results. This candidate adds repaired rainfall coverage, validation controls and stronger inspection comparisons. The immutable repository reference should be used when citing this version. No release DOI is claimed.

### Verify aggregate evidence
Requires Python 3.9+; standard library only:
```sh
python -I -B scripts/verify_aggregate_results.py
```
33 CSV tables and an integrity manifest accompany the script. The verification recomputes selected aggregate results from supplied fold/decision summaries. It does not regenerate raw SAR masks, road-level scores, trained models or inspection selections. See [reproducibility scope](docs/AGGREGATE_REPRODUCIBILITY.md), [algorithm](docs/ALGORITHM_SPECIFICATION_DRAFT.md), [data attribution and rights](docs/DATA_RIGHTS_AND_ATTRIBUTION.md) and [claim map](docs/CLAIM_TO_ARTIFACT.md).

### Citation and attribution
Repository citation metadata is not a published article citation. Road source: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright (ODbL). Contains modified Copernicus Climate Change Service information (2020–2023). Neither the European Commission nor ECMWF is responsible for any use of that information. Original data providers retain their applicable terms. No raw satellite or road databases, road IDs, private files, proprietary font assets or locked event outcomes are included.

The package contains aggregate evidence only; consult the rights and attribution notes before reuse.
