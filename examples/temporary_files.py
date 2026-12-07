"""Temporary directory lifecycle. Run with Python 3; assertions verify the example."""

from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as folder:
    path = Path(folder) / 'hello.txt'
    path.write_text('Привет\n', encoding='utf-8')
    assert path.read_text(encoding='utf-8') == 'Привет\n'
assert not path.exists()
print('OK: temporary_files')
