"""Grouping records by key. Run with Python 3; assertions verify the example."""

from collections import defaultdict
records = [('red', 2), ('blue', 5), ('red', 3)]
groups = defaultdict(list)
for key, value in records:
    groups[key].append(value)
assert dict(groups) == {'red': [2, 3], 'blue': [5]}
print('OK: group_records')
