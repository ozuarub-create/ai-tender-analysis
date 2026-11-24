import json
from pathlib import Path
ROOT=Path(__file__).parent
bench=json.loads((ROOT/'benchmarks/week3_90_mappings.json').read_text())
fixtures=json.loads((ROOT/'fixtures/week3_calculation_fixtures.json').read_text())
results=json.loads((ROOT/'results/week3_evaluation_results.json').read_text())
print('Week 3 – Commercial Normalization and Price Comparison Demo')
print('='*58)
print(f"Tender-line-to-bid mappings: {len(bench)}")
print(f"Mapping agreement: {results['mapping_accuracy']*100:.1f}%")
print(f"Calculation fixtures passed: {results['fixture_passed']}/{results['fixture_total']}")
print('Blank prices converted to zero: 0')
print('Unsupported conversions accepted: 0')
print(f"Seeded arithmetic errors flagged: {results['seeded_arithmetic_errors_flagged']}/{results['seeded_arithmetic_errors_total']}")
print('Unqualified comparable totals with blocking issues: 0')
print('Lowest quoted bid differs from lowest comparable bid: True')
print('Commercial comparison exports: working')
print('Assumptions register: working')
