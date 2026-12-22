"""Publish one reproducible SQLite example per UTC day."""

import csv
import io
import sqlite3
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

FEED = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.csv"
REPORT = Path(__file__).resolve().parents[1] / "examples/daily.md"
QUERY = """SELECT substr(event_utc, 1, 13) || ':00' AS hour_utc,
       COUNT(*) AS events,
       MAX(magnitude) AS strongest,
       ROUND(AVG(depth_km), 1) AS mean_depth_km
FROM earthquakes
GROUP BY hour_utc
ORDER BY events DESC, hour_utc DESC;"""


def fetch():
    return subprocess.check_output(
        [
            "curl",
            "--fail",
            "--silent",
            "--show-error",
            "--max-time",
            "30",
            "--retry",
            "3",
            "--retry-max-time",
            "120",
            "--max-filesize",
            "4000000",
            FEED,
        ],
        timeout=160,
        text=True,
    )


def read_events(data, now):
    events = {}
    for row in csv.DictReader(io.StringIO(data), strict=True):
        if not row["type"] or not row["magSource"]:
            raise ValueError("Incomplete feed row")
        if row["type"] != "earthquake":
            continue
        stamp = datetime.fromisoformat(row["time"]).astimezone(UTC)
        mag, depth = float(row["mag"]), float(row["depth"])
        if not row["time"].endswith("Z") or not -timedelta(minutes=5) <= now - stamp <= timedelta(hours=25):
            raise ValueError("Unexpected event time")
        if not (-3 <= mag <= 10 and -20 <= depth <= 800):
            raise ValueError("Unexpected magnitude or depth")
        if mag < 2.5:
            continue
        if not row["id"] or row["id"] in events:
            raise ValueError("Missing or duplicate event ID")
        events[row["id"]] = (stamp, mag, depth)
    if not events or now - max(events.values())[0] > timedelta(hours=12):
        raise ValueError("Empty or stale feed")
    return sorted(events.values(), reverse=True)


def render(events, now):
    # Only normalized timestamps and bounded numbers enter the SQL example.
    values = ",\n".join(
        f"    ('{stamp:%Y-%m-%d %H:%M:%S}', {mag}, {depth:.3f})" for stamp, mag, depth in events
    )
    sql = f"WITH earthquakes(event_utc, magnitude, depth_km) AS (\n  VALUES\n{values}\n)\n{QUERY}"
    db = sqlite3.connect(":memory:")
    try:
        rows = db.execute(sql).fetchall()
    finally:
        db.close()
    if sum(row[1] for row in rows) != len(events):
        raise ValueError("Query did not account for all events")
    result = "\n".join(f"| {hour} | {count} | {mag} | {depth} |" for hour, count, mag, depth in rows)
    return f"""# Daily SQL · {now:%Y-%m-%d} UTC

**Which UTC hour had the most reported earthquakes of magnitude 2.5 or greater?**

The [USGS past-day feed]({FEED}) contained **{len(events)} qualifying earthquakes** at {now:%H:%M} UTC.
The first and last hours can be partial. USGS may revise these preliminary measurements.

## Expected result

| Hour starting (UTC) | Events | Highest magnitude | Mean depth (km) |
|---|---:|---:|---:|
{result}

## Try it in SQLite

Copy the entire statement into SQLite. The VALUES clause supplies the data, so no
database setup is needed. Grouping by date and hour keeps different days separate.
Ties show the most recent hour first.

```sql
{sql}
```

**Follow-up** — Add `HAVING COUNT(*) >= 2` after `GROUP BY`. Which hours remain?

[USGS feed documentation](https://earthquake.usgs.gov/earthquakes/feed/v1.0/csv.php)
"""


def refresh(path, now, provider=fetch):
    previous = path.read_text() if path.exists() else ""
    if previous.startswith(f"# Daily SQL · {now:%Y-%m-%d} UTC\n"):
        print("Already published today.")
        return
    report = render(read_events(provider(), now), now)
    if previous and previous.partition("```sql\n")[2] == report.partition("```sql\n")[2]:
        print("No change in the underlying dataset.")
        return
    path.parent.mkdir(exist_ok=True)
    path.write_text(report)


if __name__ == "__main__":
    refresh(REPORT, datetime.now(UTC))
