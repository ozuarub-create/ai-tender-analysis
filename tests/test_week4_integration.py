from decimal import Decimal
from app.scoring_engine import weighted_score
from app.eligibility_engine import assess_eligibility

def test_weights_and_score():
    assert weighted_score({'technical':90,'commercial':80},{'technical':Decimal('60'),'commercial':Decimal('40')}) == Decimal('86.00')

def test_mandatory_failure_blocks():
    x=assess_eligibility(mandatory_failure=True)
    assert x['eligible'] is False and x['recommendation_blocked'] is True

def test_missing_evidence_blocks_recommendation():
    x=assess_eligibility(unresolved_mandatory=True)
    assert x['eligible'] is None and x['recommendation_blocked'] is True

def test_incomplete_price_blocks_recommendation():
    x=assess_eligibility(incomplete_comparable_price=True)
    assert x['eligible'] is True and x['recommendation_blocked'] is True
