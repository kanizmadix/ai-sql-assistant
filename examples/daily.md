# Daily SQL · 2026-12-23 UTC

**Which UTC hour had the most reported earthquakes of magnitude 2.5 or greater?**

The [USGS past-day feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.csv) contained **31 qualifying earthquakes** at 08:53 UTC.
The first and last hours can be partial. USGS may revise these preliminary measurements.

## Expected result

| Hour starting (UTC) | Events | Highest magnitude | Mean depth (km) |
|---|---:|---:|---:|
| 2026-12-22 09:00 | 3 | 5.0 | 14.8 |
| 2026-12-23 08:00 | 2 | 3.08 | 51.0 |
| 2026-12-23 05:00 | 2 | 2.7 | 49.8 |
| 2026-12-23 01:00 | 2 | 2.7 | 5.6 |
| 2026-12-23 00:00 | 2 | 4.7 | 138.3 |
| 2026-12-22 20:00 | 2 | 5.2 | 10.0 |
| 2026-12-22 19:00 | 2 | 4.7 | 8.9 |
| 2026-12-22 16:00 | 2 | 4.8 | 8.7 |
| 2026-12-22 15:00 | 2 | 4.5 | 36.5 |
| 2026-12-22 12:00 | 2 | 4.4 | 16.3 |
| 2026-12-23 07:00 | 1 | 4.9 | 521.8 |
| 2026-12-23 06:00 | 1 | 2.65 | 10.3 |
| 2026-12-23 04:00 | 1 | 2.5 | 17.6 |
| 2026-12-23 03:00 | 1 | 4.2 | 467.2 |
| 2026-12-22 23:00 | 1 | 3.74 | 9.1 |
| 2026-12-22 21:00 | 1 | 3.2 | 54.9 |
| 2026-12-22 17:00 | 1 | 5.4 | 10.0 |
| 2026-12-22 14:00 | 1 | 4.1 | 128.8 |
| 2026-12-22 11:00 | 1 | 4.5 | 10.0 |
| 2026-12-22 10:00 | 1 | 3.7 | 55.3 |

## Try it in SQLite

Copy the entire statement into SQLite. The VALUES clause supplies the data, so no
database setup is needed. Grouping by date and hour keeps different days separate.
Ties show the most recent hour first.

```sql
WITH earthquakes(event_utc, magnitude, depth_km) AS (
  VALUES
    ('2026-12-23 08:41:53', 3.08, 8.250),
    ('2026-12-23 08:28:05', 2.5, 93.800),
    ('2026-12-23 07:10:52', 4.9, 521.751),
    ('2026-12-23 06:42:34', 2.65, 10.340),
    ('2026-12-23 05:42:25', 2.6, 87.700),
    ('2026-12-23 05:31:30', 2.7, 11.800),
    ('2026-12-23 04:33:19', 2.5, 17.600),
    ('2026-12-23 03:07:58', 4.2, 467.245),
    ('2026-12-23 01:49:18', 2.67, 6.120),
    ('2026-12-23 01:01:26', 2.7, 5.000),
    ('2026-12-23 00:45:13', 4.7, 10.000),
    ('2026-12-23 00:05:05', 4.7, 266.679),
    ('2026-12-22 23:23:33', 3.74, 9.140),
    ('2026-12-22 21:07:11', 3.2, 54.900),
    ('2026-12-22 20:39:53', 4.2, 10.000),
    ('2026-12-22 20:21:08', 5.2, 10.000),
    ('2026-12-22 19:56:35', 2.65, 7.740),
    ('2026-12-22 19:55:01', 4.7, 10.000),
    ('2026-12-22 17:43:31', 5.4, 10.000),
    ('2026-12-22 16:37:59', 4.6, 10.000),
    ('2026-12-22 16:32:35', 4.8, 7.412),
    ('2026-12-22 15:08:05', 3.0, 5.000),
    ('2026-12-22 15:00:29', 4.5, 68.056),
    ('2026-12-22 14:26:53', 4.1, 128.800),
    ('2026-12-22 12:58:27', 3.35, 22.530),
    ('2026-12-22 12:48:21', 4.4, 10.000),
    ('2026-12-22 11:33:18', 4.5, 10.000),
    ('2026-12-22 10:18:13', 3.7, 55.300),
    ('2026-12-22 09:36:23', 2.96, 3.630),
    ('2026-12-22 09:30:13', 5.0, 30.820),
    ('2026-12-22 09:13:13', 3.9, 10.000)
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
