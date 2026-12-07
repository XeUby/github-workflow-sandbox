"""Timezone-aware date conversion. Run with Python 3; assertions verify the example."""

from datetime import datetime, timezone, timedelta
local = datetime(2026, 12, 7, 12, tzinfo=timezone(timedelta(hours=2)))
utc = local.astimezone(timezone.utc)
assert utc.hour == 10
assert utc.timestamp() == local.timestamp()
print('OK: timezone_conversion')
