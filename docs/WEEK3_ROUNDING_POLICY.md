# Week 3 Rounding Policy
All monetary calculations use Python Decimal. Monetary outputs are rounded with ROUND_HALF_UP to 0.01 of the base currency after each explicit monetary adjustment. Blank prices remain null and are never coerced to zero.
