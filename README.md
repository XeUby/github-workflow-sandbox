# GitHub workflow sandbox

Personal sandbox for practicing branches, pull requests, merges, and issue closure. Created with Codex assistance on 2026-12-07 to explore GitHub achievements through isolated learning exercises. No human co-authorship or external review is claimed.

## Run

Python 3.8+; standard library only. Run any file with `python examples/csv_roundtrip.py`.

Run all examples from the repository root:

```python
from pathlib import Path
import runpy
for path in sorted(Path('examples').glob('*.py')):
    runpy.run_path(str(path), run_name='__main__')
```

Each example uses assertions and prints OK on success. Run without Python's -O flag. File examples use temporary directories and clean up their own files. No network calls or external dependencies are required.

## Examples

- [CSV quoting and round-trip](examples/csv_roundtrip.py)
- [Unicode JSON round-trip](examples/json_unicode.py)
- [Case-insensitive word frequencies](examples/word_counts.py)
- [Stable deduplication](examples/stable_unique.py)
- [Exact decimal arithmetic](examples/decimal_money.py)
- [Timezone-aware date conversion](examples/timezone_conversion.py)
- [URL query encoding with repeated keys](examples/url_query.py)
- [Streaming file hashing](examples/file_hash.py)
- [Parameterized SQLite queries](examples/sqlite_parameters.py)
- [In-memory gzip compression](examples/gzip_roundtrip.py)
- [Top-k values without sorting all data](examples/heap_topk.py)
- [Grouping records by key](examples/group_records.py)
- [Mean and median with outliers](examples/statistics_summary.py)
- [IP network membership](examples/ip_network.py)
- [Canonical Unicode normalization](examples/unicode_normalization.py)
- [Temporary directory lifecycle](examples/temporary_files.py)

## Workflow record

16 independently runnable examples were added through 16 merged pull requests. Issue #7 records local validation. All examples passed locally. This repository is a personal learning sandbox; it does not represent contributions to other people's projects.
