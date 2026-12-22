import sqlite3
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path
from unittest.mock import Mock

from scripts.daily_sql import refresh

DATA = """time,depth,mag,id,type,magSource
2026-12-22T00:03:00Z,10,3.5,a,earthquake,us
2026-12-21T23:02:00Z,8,2.49,d,earthquake,us
2026-12-21T23:00:00Z,21,4.5,b,earthquake,us
2026-12-21T23:01:00Z,11,3.0,c,earthquake,us
"""


class DailyTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "daily.md"
        self.now = datetime(2026, 12, 22, 1, tzinfo=UTC)

    def test_replay_and_retry(self):
        provider = Mock(return_value=DATA)
        refresh(self.path, self.now, provider)
        report = self.path.read_text()
        sql = report.split("```sql\n")[1].split("```")[0]
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        self.assertEqual(
            db.execute(sql).fetchall(),
            [("2026-12-21 23:00", 2, 4.5, 16.0), ("2026-12-22 00:00", 1, 3.5, 10.0)],
        )
        self.assertIn("| 2026-12-21 23:00 | 2 | 4.5 | 16.0 |", report)
        refresh(self.path, self.now, provider)
        provider.assert_called_once()
        refresh(
            self.path, self.now + timedelta(days=1), lambda: DATA.replace("22T", "23T").replace("21T", "22T")
        )
        self.assertIn("2026-12-23 UTC", self.path.read_text())

    def test_bad_data_preserves_report(self):
        self.path.write_text("last good report")
        for data in (
            "",
            DATA.replace("4.5", "nan"),
            DATA.replace(",b,", ",a,"),
            DATA.replace("2026", "2020"),
            DATA[:-8],
        ):
            with self.assertRaises(ValueError):
                refresh(self.path, self.now, lambda data=data: data)
            self.assertEqual(self.path.read_text(), "last good report")
        with self.assertRaises(TimeoutError):
            refresh(self.path, self.now, Mock(side_effect=TimeoutError))
        self.assertEqual(self.path.read_text(), "last good report")
