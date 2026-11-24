from decimal import Decimal

_CONVERSIONS = {
    ('m','cm'): Decimal('100'), ('cm','m'): Decimal('0.01'),
    ('m2','ft2'): Decimal('10.7639104167'), ('ft2','m2'): Decimal('0.09290304'),
    ('kg','t'): Decimal('0.001'), ('t','kg'): Decimal('1000'),
    ('l','m3'): Decimal('0.001'), ('m3','l'): Decimal('1000'),
}

def convert(value: Decimal, from_unit: str, to_unit: str) -> Decimal:
    if from_unit == to_unit:
        return value
    key = (from_unit.lower(), to_unit.lower())
    if key not in _CONVERSIONS:
        raise ValueError(f'unsupported conversion: {from_unit} -> {to_unit}')
    return value * _CONVERSIONS[key]
