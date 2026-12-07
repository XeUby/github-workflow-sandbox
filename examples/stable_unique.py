"""Stable deduplication. Run with Python 3; assertions verify the example."""

values = ['a', 'b', 'a', 'c', 'b']
unique = list(dict.fromkeys(values))
assert unique == ['a', 'b', 'c']
assert list(dict.fromkeys([])) == []
print('OK: stable_unique')
