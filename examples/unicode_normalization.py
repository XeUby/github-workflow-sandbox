"""Canonical Unicode normalization. Run with Python 3; assertions verify the example."""

import unicodedata
composed = 'caf\u00e9'
decomposed = 'cafe\u0301'
assert composed != decomposed
assert unicodedata.normalize('NFC', decomposed) == composed
print('OK: unicode_normalization')
