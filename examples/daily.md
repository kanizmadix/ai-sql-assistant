# Daily SQL · 2026-12-22 UTC

**Which UTC hour had the most reported earthquakes of magnitude 2.5 or greater?**

The [USGS past-day feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.csv) contained **32 qualifying earthquakes** at 13:21 UTC.
The first and last hours can be partial. USGS may revise these preliminary measurements.

## Expected result

| Hour starting (UTC) | Events | Highest magnitude | Mean depth (km) |
|---|---:|---:|---:|
| 2026-12-21 18:00 | 4 | 5.1 | 24.6 |
| 2026-12-22 09:00 | 3 | 5.0 | 14.7 |
| 2026-12-21 20:00 | 3 | 5.5 | 53.9 |
| 2026-12-21 16:00 | 3 | 4.9 | 18.3 |
| 2026-12-21 13:00 | 3 | 4.2 | 36.4 |
| 2026-12-21 21:00 | 2 | 3.7 | 12.6 |
| 2026-12-21 14:00 | 2 | 3.1 | 48.3 |
| 2026-12-22 12:00 | 1 | 3.35 | 22.5 |
| 2026-12-22 11:00 | 1 | 4.5 | 10.0 |
| 2026-12-22 10:00 | 1 | 3.7 | 55.3 |
| 2026-12-22 07:00 | 1 | 2.7 | 123.4 |
| 2026-12-22 06:00 | 1 | 4.3 | 36.1 |
| 2026-12-22 05:00 | 1 | 4.9 | 34.9 |
| 2026-12-22 03:00 | 1 | 4.7 | 10.0 |
| 2026-12-22 02:00 | 1 | 4.5 | 32.1 |
| 2026-12-22 01:00 | 1 | 4.9 | 23.3 |
| 2026-12-22 00:00 | 1 | 2.7 | 3.7 |
| 2026-12-21 23:00 | 1 | 2.56 | 66.4 |
| 2026-12-21 19:00 | 1 | 4.2 | 5.0 |

## Try it in SQLite

Copy the entire statement into SQLite. The VALUES clause supplies the data, so no
database setup is needed. Grouping by date and hour keeps different days separate.
Ties show the most recent hour first.

```sql
WITH earthquakes(event_utc, magnitude, depth_km) AS (
  VALUES
    ('2026-12-22 12:58:27', 3.35, 22.530),
    ('2026-12-22 11:33:18', 4.5, 10.000),
    ('2026-12-22 10:18:13', 3.7, 55.300),
    ('2026-12-22 09:36:23', 3.08, 3.370),
    ('2026-12-22 09:30:13', 5.0, 30.820),
    ('2026-12-22 09:13:13', 3.9, 10.000),
    ('2026-12-22 07:49:36', 2.7, 123.400),
    ('2026-12-22 06:14:53', 4.3, 36.086),
    ('2026-12-22 05:42:50', 4.9, 34.867),
    ('2026-12-22 03:46:50', 4.7, 10.000),
    ('2026-12-22 02:20:41', 4.5, 32.091),
    ('2026-12-22 01:16:19', 4.9, 23.278),
    ('2026-12-22 00:20:17', 2.7, 3.700),
    ('2026-12-21 23:25:50', 2.56, 66.360),
    ('2026-12-21 21:44:06', 3.1, 12.200),
    ('2026-12-21 21:11:18', 3.7, 12.900),
    ('2026-12-21 20:56:39', 2.51, 33.250),
    ('2026-12-21 20:47:04', 5.5, 118.503),
    ('2026-12-21 20:12:06', 4.4, 10.000),
    ('2026-12-21 19:27:30', 4.2, 5.000),
    ('2026-12-21 18:55:31', 5.1, 54.115),
    ('2026-12-21 18:18:45', 3.3, 23.000),
    ('2026-12-21 18:13:29', 4.3, 10.000),
    ('2026-12-21 18:04:03', 2.5, 11.400),
    ('2026-12-21 16:56:42', 4.6, 35.000),
    ('2026-12-21 16:53:05', 4.9, 10.000),
    ('2026-12-21 16:51:07', 3.4, 10.000),
    ('2026-12-21 14:17:56', 3.1, 82.700),
    ('2026-12-21 14:00:29', 3.03, 13.880),
    ('2026-12-21 13:45:04', 4.1, 10.000),
    ('2026-12-21 13:35:09', 4.2, 10.000),
    ('2026-12-21 13:31:46', 3.1, 89.200)
)
SELECT substr(event_utc, 1, 13) || ':00' AS hour_utc,
       COUNT(*) AS events,
       MAX(magnitude) AS strongest,
       ROUND(AVG(depth_km), 1) AS mean_depth_km
FROM earthquakes
GROUP BY hour_utc
ORDER BY events DESC, hour_utc DESC;
```

**Follow-up** — Add `HAVING COUNT(*) >= 2` after `GROUP BY`. Which hours remain?

[USGS feed documentation](https://earthquake.usgs.gov/earthquakes/feed/v1.0/csv.php)
