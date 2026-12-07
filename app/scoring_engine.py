from decimal import Decimal, ROUND_HALF_UP

def validate_weights(weights: dict[str, Decimal]) -> None:
    total=sum(Decimal(str(v)) for v in weights.values())
    if total != Decimal('100'):
        raise ValueError('weights_must_total_100')

def weighted_score(criteria_scores: dict[str, Decimal], weights: dict[str, Decimal]) -> Decimal:
    validate_weights(weights)
    total=Decimal('0')
    for key, weight in weights.items():
        score=Decimal(str(criteria_scores.get(key, 0)))
        total += score * Decimal(str(weight)) / Decimal('100')
    return total.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
