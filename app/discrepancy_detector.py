from decimal import Decimal
from .pricing_engine import line_amount

def detect_arithmetic_error(qty, rate, quoted_amount):
    if qty is None or rate is None or quoted_amount is None:
        return False
    calc = line_amount(qty, rate)
    return calc != Decimal(str(quoted_amount)).quantize(Decimal('0.01'))

def detect_discrepancies(rows):
    out=[]
    for r in rows:
        if r.get('excluded'): out.append({'type':'exclusion','line':r['tender_line_id'],'bidder':r['bidder']})
        if r.get('quoted_rate') is None: out.append({'type':'missing_price','line':r['tender_line_id'],'bidder':r['bidder']})
        if r.get('arithmetic_error'): out.append({'type':'arithmetic_error','line':r['tender_line_id'],'bidder':r['bidder']})
        if r.get('mapping_status') in ('uncertain','unsupported'): out.append({'type':'mapping_review','line':r['tender_line_id'],'bidder':r['bidder']})
    return out
