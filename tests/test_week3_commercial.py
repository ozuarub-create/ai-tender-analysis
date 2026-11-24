from decimal import Decimal
from app.pricing_engine import line_amount, apply_adjustments
from app.currency_service import ExchangeRateBook
from app.unit_conversion import convert
from app.normalization_engine import normalize_line
from app.discrepancy_detector import detect_arithmetic_error

def test_rounding(): assert line_amount('3','2.335') == Decimal('7.01')
def test_discount_tax(): assert apply_adjustments('100','10','5')['total'] == Decimal('94.50')
def test_currency():
    b=ExchangeRateBook(); b.add_rate('USD','3.6725','User supplied','2026-11-24')
    assert b.to_base(Decimal('100'),'USD') == Decimal('367.2500')
def test_unit_conversion(): assert convert(Decimal('100'),'cm','m') == Decimal('1.00')
def test_unsupported_conversion():
    try: convert(Decimal('1'),'ea','kg'); assert False
    except ValueError: assert True
def test_missing_price_blocks():
    b=ExchangeRateBook()
    r=normalize_line(quoted_qty='1',quoted_unit='ea',quoted_rate=None,comparison_qty='1',comparison_unit='ea',currency='AED',rate_book=b)
    assert r['comparable'] is False and r['normalized_amount'] is None
def test_arithmetic_error(): assert detect_arithmetic_error('2','10','25')
def test_exclusion_blocks():
    b=ExchangeRateBook(); r=normalize_line(quoted_qty='1',quoted_unit='m',quoted_rate='2',comparison_qty='1',comparison_unit='m',currency='AED',rate_book=b,excluded=True)
    assert not r['comparable']
def test_alternative_blocks():
    b=ExchangeRateBook(); r=normalize_line(quoted_qty='1',quoted_unit='m',quoted_rate='2',comparison_qty='1',comparison_unit='m',currency='AED',rate_book=b,alternative_offer=True)
    assert not r['comparable']
