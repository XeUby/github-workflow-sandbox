"""CSV quoting and round-trip. Run with Python 3; assertions verify the example."""

import csv, io
buffer = io.StringIO(newline='')
rows = [['name', 'note'], ['Boris', 'comma, and "quote"']]
csv.writer(buffer).writerows(rows)
buffer.seek(0)
assert list(csv.reader(buffer)) == rows
print('OK: csv_roundtrip')
