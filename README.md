---
license: cc-by-4.0
language:
- en
task_categories:
- tabular-classification
- tabular-regression
size_categories:
- n<1K
tags:
- books
- fantasy-romance
- literary-taxonomy
- narratology
- tabular
- parquet
configs:
- config_name: default
  data_files:
  - split: train
    path: data/fantasy-romance-trope-spice-taxonomy.parquet
---

# Modern Fantasy Romance Literary Taxonomy: Trope Co-Occurrence, Sequel Spice Escalation & Pacing

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24826486.svg)](https://doi.org/10.5281/zenodo.24826486)

Structured literary-taxonomy dataset across 60 modern fantasy romance titles spanning 33 series, capturing verified multi-trope combinations, explicit spice tiers (1-5), and page-count pacing.

## Key Empirical Findings

- **Sequel Spice Escalation:** Across 54 spice-rated titles, series openers (`series_position == 1`) average **2.19 / 5** versus **2.5 / 5** in Book 2+ sequels, demonstrating systematic slow-burn escalation.
- **Dominant Trope Clusters:** Most frequent verified trope tags in this sample: `enemies_to_lovers` (27), `slow_burn` (27), `dual_pov` (22), `rebellion` (17), `captor_captive` (14), `morally_grey_hero` (14).
- **Page-Count Pacing:** Median novel length across the benchmark is **465** pages.

## Repository Contents & Quickstart

- `data/fantasy-romance-trope-spice-taxonomy.csv` (60 rows, UTF-8 CSV)
- `data/fantasy-romance-trope-spice-taxonomy.parquet` (ZSTD Apache Parquet with column metadata)
- `data/fantasy-romance-trope-spice-taxonomy.json` (clean JSON array)
- `datapackage.json` (Frictionless Tabular Data Package)
- `notebooks/exploratory_analysis.ipynb` (Jupyter/Kaggle notebook)
- `examples/quickstart_analysis.py` (zero-dependency Python analysis script)

```python
from datasets import load_dataset
ds = load_dataset("bitemporal/fantasy-romance-trope-spice-taxonomy", split="train")
df = ds.to_pandas()
print(df.shape)
```

## Column Dictionary

| Column | Arrow Type | Description |
| :--- | :--- | :--- |
| `book_slug` | `string` | Canonical book title URL slug. |
| `title` | `string` | Published book title. |
| `author` | `string` | Book author name. |
| `pub_year` | `int64` | Original English publication year. |
| `pages` | `int64` | Standard English print page count. |
| `series_slug` | `string` | Canonical series slug (null if standalone title). |
| `series_position` | `int64` | Numeric reading order index within series (null if standalone). |
| `is_series_starter` | `bool` | True when book is Book 1 of its series. |
| `setting_archetype` | `string` | Primary worldbuilding/setting taxonomy tag. |
| `spice_tier_1_to_5` | `int64` | Normalized explicit romantic content tier (1 closed door to 5 very explicit; null if unrated). |
| `trope_count` | `int64` | Count of distinct recurring romance tropes verified in reviews. |
| `primary_trope` | `string` | Alphabetically first verified trope tag for indexing. |
| `trope_tags_pipe` | `string` | Pipe-delimited alphabetical list of verified macro trope tags. |
| `has_enemies_to_lovers` | `bool` | True when enemies_to_lovers trope tag is verified. |
| `has_fated_mates` | `bool` | True when fated_mates trope tag is verified. |
| `has_forced_proximity` | `bool` | True when forced_proximity trope tag is verified. |
| `has_slow_burn` | `bool` | True when slow_burn trope tag is verified. |
| `evidence_source_count` | `int64` | Count of independent video review sources synthesized. |
| `romantasyguide_url` | `string` | Canonical RomantasyGuide page URL with spoiler/content/reading-order details. |

## Scope, Methodology & Full Platform

This public taxonomy benchmark intentionally omits ending/cliffhanger statuses, spoiler alerts, detailed content warnings, reading-order guides, and personalized recommendation verdicts. Look up complete spoiler-safe series reading orders & read-alikes at [romantasyguide.com](https://romantasyguide.com), or browse the companion 250-book non-commercial index (`CC-BY-NC-4.0`) at [romantasyguide/romantasy-books-dataset](https://github.com/romantasyguide/romantasy-books-dataset).

## Pipeline & Transcript Tooling

Timestamped BookTube & BookTok transcript verification in our ingestion pipeline uses [Supadata](https://supadata.ai/?ref=romantasyguide) *(developer referral link)*.

## Citation (BibTeX)

```bibtex
@dataset{fantasy_romance_trope_spice_taxonomy_2026,
  author = {RomantasyGuide Research},
  title = {Modern Fantasy Romance Literary Taxonomy: Trope Co-Occurrence, Sequel Spice Escalation & Pacing},
  year = {2026},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24826486},
  url = {https://doi.org/10.5281/zenodo.24826486}
}
```

## License

Released under **CC-BY-4.0** by **[RomantasyGuide](https://romantasyguide.com)**.
