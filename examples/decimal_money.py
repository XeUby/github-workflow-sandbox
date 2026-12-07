"""Exact decimal arithmetic. Run with Python 3; assertions verify the example."""

from decimal import Decimal, ROUND_HALF_UP
price = Decimal('19.99')
tax = (price * Decimal('0.255')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
assert tax == Decimal('5.10')
assert price + tax == Decimal('25.09')
print('OK: decimal_money')
