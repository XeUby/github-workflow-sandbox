"""In-memory gzip compression. Run with Python 3; assertions verify the example."""

import gzip
payload = ('repeat me\n' * 100).encode()
compressed = gzip.compress(payload, mtime=0)
assert len(compressed) < len(payload)
assert gzip.decompress(compressed) == payload
print('OK: gzip_roundtrip')
