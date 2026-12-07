"""Top-k values without sorting all data. Run with Python 3; assertions verify the example."""

import heapq
values = [4, -1, 8, 3, 8, 2]
assert heapq.nlargest(3, values) == [8, 8, 4]
assert heapq.nlargest(3, []) == []
print('OK: heap_topk')
