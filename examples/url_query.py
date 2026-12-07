"""URL query encoding with repeated keys. Run with Python 3; assertions verify the example."""

from urllib.parse import urlencode, parse_qs
params = {'q': 'hello world & more', 'tag': ['python', 'stdlib']}
encoded = urlencode(params, doseq=True)
assert parse_qs(encoded) == {'q': ['hello world & more'], 'tag': ['python', 'stdlib']}
print('OK: url_query')
