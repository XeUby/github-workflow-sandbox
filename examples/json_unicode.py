"""Unicode JSON round-trip. Run with Python 3; assertions verify the example."""

import json
data = {'city': 'Helsinki', 'greeting': 'Привет'}
encoded = json.dumps(data, ensure_ascii=False)
assert 'Привет' in encoded
assert json.loads(encoded) == data
print('OK: json_unicode')
