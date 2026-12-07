"""Mean and median with outliers. Run with Python 3; assertions verify the example."""

from statistics import mean, median, multimode
values = [1, 2, 2, 3, 100]
assert median(values) == 2
assert mean(values) == 21.6
assert multimode(values) == [2]
print('OK: statistics_summary')
