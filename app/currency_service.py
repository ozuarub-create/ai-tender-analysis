from decimal import Decimal

class ExchangeRateBook:
    def __init__(self, base_currency='AED'):
        self.base_currency = base_currency
        self._rates = {base_currency: {'rate': Decimal('1'), 'source':'base', 'date':'2026-11-24'}}

    def add_rate(self, currency, rate, source, date):
        self._rates[currency] = {'rate': Decimal(str(rate)), 'source': source, 'date': date}

    def to_base(self, amount: Decimal, currency: str) -> Decimal:
        if currency not in self._rates:
            raise ValueError(f'missing exchange rate for {currency}')
        return amount * self._rates[currency]['rate']

    def metadata(self, currency):
        return dict(self._rates[currency])
