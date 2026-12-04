#!/usr/bin/env python3
"""Standalone zero-dependency quickstart analysis for fantasy-romance-trope-spice-taxonomy."""

import csv
import statistics
from collections import Counter
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / 'data' / 'fantasy-romance-trope-spice-taxonomy.csv'
with CSV_PATH.open(encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

print(f'Loaded {len(rows)} rows from {CSV_PATH.name}')
rated = [int(r['spice_tier_1_to_5']) for r in rows if r['spice_tier_1_to_5']]
print('Spice-rated books:', len(rated), '| Mean spice:', round(statistics.mean(rated), 2))
tropes = Counter(t for r in rows for t in r['trope_tags_pipe'].split('|') if t)
print('Top 5 tropes:', tropes.most_common(5))
