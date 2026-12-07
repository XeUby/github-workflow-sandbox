"""Case-insensitive word frequencies. Run with Python 3; assertions verify the example."""

import re
from collections import Counter
text = 'Hello, hello! World.'
counts = Counter(re.findall(r'\w+', text.casefold()))
assert counts == {'hello': 2, 'world': 1}
print('OK: word_counts')
