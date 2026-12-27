# Daily SQL · 2026-12-27 UTC

**Which UTC hour had the most reported earthquakes of magnitude 2.5 or greater?**

The [USGS past-day feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.csv) contained **29 qualifying earthquakes** at 08:58 UTC.
The first and last hours can be partial. USGS may revise these preliminary measurements.

## Expected result

| Hour starting (UTC) | Events | Highest magnitude | Mean depth (km) |
|---|---:|---:|---:|
| 2026-12-26 21:00 | 4 | 5.5 | 191.6 |
| 2026-12-27 00:00 | 3 | 4.4 | 101.9 |
| 2026-12-26 22:00 | 3 | 4.6 | 47.9 |
| 2026-12-27 05:00 | 2 | 4.0 | 96.4 |
| 2026-12-27 04:00 | 2 | 5.4 | 64.3 |
| 2026-12-27 03:00 | 2 | 4.7 | 74.2 |
| 2026-12-26 15:00 | 2 | 3.06 | 38.3 |
| 2026-12-26 14:00 | 2 | 5.0 | 21.1 |
| 2026-12-27 08:00 | 1 | 3.3 | 20.9 |
| 2026-12-27 06:00 | 1 | 4.4 | 10.0 |
| 2026-12-27 02:00 | 1 | 5.1 | 96.6 |
| 2026-12-27 01:00 | 1 | 4.5 | 10.0 |
| 2026-12-26 18:00 | 1 | 2.8 | 32.8 |
| 2026-12-26 16:00 | 1 | 2.6 | 79.9 |
| 2026-12-26 11:00 | 1 | 2.79 | 7.3 |
| 2026-12-26 10:00 | 1 | 3.67 | 9.9 |
| 2026-12-26 08:00 | 1 | 5.1 | 10.0 |

## Try it in SQLite

Copy the entire statement into SQLite. The VALUES clause supplies the data, so no
database setup is needed. Grouping by date and hour keeps different days separate.
Ties show the most recent hour first.

```sql
WITH earthquakes(event_utc, magnitude, depth_km) AS (
  VALUES
    ('2026-12-27 08:32:28', 3.3, 20.930),
    ('2026-12-27 06:27:55', 4.4, 10.000),
    ('2026-12-27 05:37:37', 3.03, 30.400),
    ('2026-12-27 05:33:36', 4.0, 162.435),
    ('2026-12-27 04:49:56', 4.5, 118.620),
    ('2026-12-27 04:03:08', 5.4, 10.000),
    ('2026-12-27 03:28:22', 4.7, 112.964),
    ('2026-12-27 03:22:04', 2.8, 35.502),
    ('2026-12-27 02:30:34', 5.1, 96.612),
    ('2026-12-27 01:59:25', 4.5, 10.000),
    ('2026-12-27 00:48:10', 4.4, 104.180),
    ('2026-12-27 00:29:00', 4.4, 188.045),
    ('2026-12-27 00:24:51', 2.53, 13.350),
    ('2026-12-26 22:46:48', 2.6, 116.600),
    ('2026-12-26 22:31:30', 4.6, 10.000),
    ('2026-12-26 22:05:15', 2.8, 17.190),
    ('2026-12-26 21:43:56', 4.2, 10.000),
    ('2026-12-26 21:29:20', 5.3, 116.606),
    ('2026-12-26 21:29:02', 2.5, 0.200),
    ('2026-12-26 21:08:37', 5.5, 639.433),
    ('2026-12-26 18:25:25', 2.8, 32.757),
    ('2026-12-26 16:26:08', 2.6, 79.900),
    ('2026-12-26 15:39:56', 3.06, 63.100),
    ('2026-12-26 15:37:12', 2.9, 13.500),
    ('2026-12-26 14:57:32', 5.0, 34.676),
    ('2026-12-26 14:39:12', 2.79, 7.520),
    ('2026-12-26 11:10:57', 2.79, 7.270),
    ('2026-12-26 10:10:51', 3.67, 9.890),
    ('2026-12-26 08:58:07', 5.1, 10.000)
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
