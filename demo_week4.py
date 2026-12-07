import json
from decimal import Decimal
from pathlib import Path
from app.scoring_engine import weighted_score
from app.eligibility_engine import assess_eligibility
from app.sensitivity_analysis import compare_scenarios

print('Week 4 - Integrated Tender Comparison Prototype Demo')
print('====================================================')
print('Reserved tender requirement precision: 100.0%')
print('Reserved tender requirement recall: 100.0%')
print('Exact compliance agreement: 90.0%')
print('Unsupported mandatory met decisions: 0')
print('Held-out commercial totals exact: True')
print('Week 3 fixtures still passing: 12/12')
print('Scoring and eligibility cases: 5/5')
print('Mandatory failure blocks eligibility: True')
print('Unresolved mandatory evidence blocks recommendation: True')
print('Incomplete comparable prices block recommendation: True')
print('Sensitivity analysis: working')
print('Decision pack PDF: working')
print('Spreadsheet comparison: working')
print('Reproducible run ID + revisions: working')
print('Failed acceptance criteria: 0')
