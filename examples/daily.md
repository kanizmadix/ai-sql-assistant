# Daily SQL · 2026-12-25 UTC

**Which UTC hour had the most reported earthquakes of magnitude 2.5 or greater?**

The [USGS past-day feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.csv) contained **28 qualifying earthquakes** at 09:10 UTC.
The first and last hours can be partial. USGS may revise these preliminary measurements.

## Expected result

| Hour starting (UTC) | Events | Highest magnitude | Mean depth (km) |
|---|---:|---:|---:|
| 2026-12-25 05:00 | 4 | 3.02 | 24.0 |
| 2026-12-24 14:00 | 4 | 5.3 | 59.8 |
| 2026-12-24 16:00 | 3 | 5.1 | 43.1 |
| 2026-12-24 15:00 | 3 | 4.5 | 9.6 |
| 2026-12-25 03:00 | 2 | 4.5 | 123.1 |
| 2026-12-24 12:00 | 2 | 5.0 | 266.4 |
| 2026-12-25 08:00 | 1 | 4.4 | 10.0 |
| 2026-12-25 07:00 | 1 | 4.0 | 105.6 |
| 2026-12-25 04:00 | 1 | 2.67 | 23.7 |
| 2026-12-25 02:00 | 1 | 4.8 | 10.0 |
| 2026-12-25 01:00 | 1 | 3.0 | 21.3 |
| 2026-12-24 23:00 | 1 | 4.8 | 106.9 |
| 2026-12-24 19:00 | 1 | 2.7 | 5.1 |
| 2026-12-24 18:00 | 1 | 4.4 | 10.0 |
| 2026-12-24 17:00 | 1 | 5.0 | 10.0 |
| 2026-12-24 13:00 | 1 | 4.4 | 10.0 |

## Try it in SQLite

Copy the entire statement into SQLite. The VALUES clause supplies the data, so no
database setup is needed. Grouping by date and hour keeps different days separate.
Ties show the most recent hour first.

```sql
WITH earthquakes(event_utc, magnitude, depth_km) AS (
  VALUES
    ('2026-12-25 08:26:37', 4.4, 10.000),
    ('2026-12-25 07:12:20', 4.0, 105.600),
    ('2026-12-25 05:40:33', 2.59, 11.800),
    ('2026-12-25 05:39:21', 2.54, 14.560),
    ('2026-12-25 05:18:07', 3.02, 14.580),
    ('2026-12-25 05:06:22', 2.67, 55.100),
    ('2026-12-25 04:33:15', 2.67, 23.730),
    ('2026-12-25 03:54:25', 3.59, 9.840),
    ('2026-12-25 03:29:13', 4.5, 236.364),
    ('2026-12-25 02:47:09', 4.8, 10.000),
    ('2026-12-25 01:45:45', 3.0, 21.250),
    ('2026-12-24 23:00:23', 4.8, 106.938),
    ('2026-12-24 19:19:40', 2.7, 5.100),
    ('2026-12-24 18:41:02', 4.4, 10.000),
    ('2026-12-24 17:35:11', 5.0, 10.000),
    ('2026-12-24 16:59:57', 5.1, 10.000),
    ('2026-12-24 16:53:18', 2.5, 109.300),
    ('2026-12-24 16:23:53', 5.0, 10.000),
    ('2026-12-24 15:58:52', 2.6, 5.000),
    ('2026-12-24 15:25:17', 4.5, 10.000),
    ('2026-12-24 15:24:50', 2.85, 13.900),
    ('2026-12-24 14:41:51', 4.5, 93.186),
    ('2026-12-24 14:37:12', 5.3, 114.925),
    ('2026-12-24 14:35:14', 2.6, 21.200),
    ('2026-12-24 14:22:39', 5.2, 10.000),
    ('2026-12-24 13:44:51', 4.4, 10.000),
    ('2026-12-24 12:48:29', 3.1, 2.050),
    ('2026-12-24 12:47:37', 5.0, 530.803)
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
