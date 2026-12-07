"""Streaming file hashing. Run with Python 3; assertions verify the example."""

import hashlib, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / 'sample.bin'
    path.write_bytes(b'abc')
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(2), b''):
            digest.update(chunk)
    assert digest.hexdigest() == 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
print('OK: file_hash')
