from decimal import Decimal
from .unit_conversion import convert
from .pricing_engine import money

def normalize_line(*, quoted_qty, quoted_unit, quoted_rate, comparison_qty, comparison_unit, currency, rate_book, excluded=False, alternative_offer=False):
    if excluded:
        return {'comparable':False,'reason':'excluded scope','normalized_amount':None}
    if alternative_offer:
        return {'comparable':False,'reason':'alternative offer kept separate','normalized_amount':None}
    if quoted_rate is None:
        return {'comparable':False,'reason':'missing price','normalized_amount':None}
    try:
        q = convert(Decimal(str(comparison_qty)), comparison_unit, quoted_unit)
        local = q * Decimal(str(quoted_rate))
        base = rate_book.to_base(local, currency)
        return {'comparable':True,'reason':'ok','normalized_amount':money(base)}
    except ValueError as e:
        return {'comparable':False,'reason':str(e),'normalized_amount':None}
