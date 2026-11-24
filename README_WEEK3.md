# Week 3 - Commercial Normalization and Price Comparison

Extends the standalone AI Tender Analysis and Bid Comparison prototype with deterministic commercial normalization.

## Highlights
- 90 tender-line-to-bid mapping benchmark
- Explicit unit conversion and base-currency conversion
- Decimal arithmetic with ROUND_HALF_UP to AED 0.01
- Separate quoted and normalized totals
- Discounts, tax, provisional sums, allowances, exclusions and missing prices
- Alternative offers kept separate
- Blocking of unsupported conversions and incomplete comparable totals
- 12 hand-calculated fixtures
- Commercial comparison XLSX/CSV/JSON exports
- Discrepancy and assumptions registers

Run: `python demo_week3.py` and `python -m pytest`.
