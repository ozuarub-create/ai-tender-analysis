from decimal import Decimal, ROUND_HALF_UP

Q = Decimal('0.01')

def money(v):
    return Decimal(str(v)).quantize(Q, rounding=ROUND_HALF_UP)

def line_amount(qty, rate):
    if qty is None or rate is None:
        return None
    return money(Decimal(str(qty)) * Decimal(str(rate)))

def apply_adjustments(subtotal, discount_pct=0, tax_pct=0, provisional_sum=0, allowance=0):
    s = Decimal(str(subtotal))
    discount = money(s * Decimal(str(discount_pct)) / Decimal('100'))
    after_discount = s - discount
    tax = money(after_discount * Decimal(str(tax_pct)) / Decimal('100'))
    total = money(after_discount + tax + Decimal(str(provisional_sum)) + Decimal(str(allowance)))
    return {'subtotal': money(s), 'discount': discount, 'tax': tax, 'provisional_sum': money(provisional_sum), 'allowance': money(allowance), 'total': total}
