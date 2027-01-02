# Daily SQL · 2027-01-02 UTC

**Which UTC hour had the most reported earthquakes of magnitude 2.5 or greater?**

The [USGS past-day feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.csv) contained **36 qualifying earthquakes** at 09:19 UTC.
The first and last hours can be partial. USGS may revise these preliminary measurements.

## Expected result

| Hour starting (UTC) | Events | Highest magnitude | Mean depth (km) |
|---|---:|---:|---:|
| 2027-01-01 21:00 | 6 | 4.9 | 55.2 |
| 2027-01-02 08:00 | 4 | 4.9 | 115.0 |
| 2027-01-01 22:00 | 4 | 5.4 | 29.0 |
| 2027-01-01 20:00 | 3 | 5.2 | 24.2 |
| 2027-01-01 19:00 | 3 | 4.5 | 59.6 |
| 2027-01-01 14:00 | 3 | 3.1 | 57.2 |
| 2027-01-02 06:00 | 2 | 3.75 | 29.9 |
| 2027-01-02 05:00 | 2 | 4.6 | 10.0 |
| 2027-01-01 23:00 | 2 | 4.9 | 64.2 |
| 2027-01-01 13:00 | 2 | 2.5 | 92.1 |
| 2027-01-02 04:00 | 1 | 5.1 | 10.0 |
| 2027-01-02 02:00 | 1 | 3.5 | 5.0 |
| 2027-01-01 17:00 | 1 | 4.5 | 543.1 |
| 2027-01-01 16:00 | 1 | 2.7 | 21.9 |
| 2027-01-01 10:00 | 1 | 3.42 | 54.6 |

## Try it in SQLite

Copy the entire statement into SQLite. The VALUES clause supplies the data, so no
database setup is needed. Grouping by date and hour keeps different days separate.
Ties show the most recent hour first.

```sql
WITH earthquakes(event_utc, magnitude, depth_km) AS (
  VALUES
    ('2027-01-02 08:59:41', 4.9, 94.134),
    ('2027-01-02 08:51:57', 2.7, 19.900),
    ('2027-01-02 08:48:07', 4.6, 10.000),
    ('2027-01-02 08:02:35', 4.1, 336.051),
    ('2027-01-02 06:54:56', 2.8, 53.600),
    ('2027-01-02 06:38:09', 3.75, 6.293),
    ('2027-01-02 05:47:48', 2.9, 10.000),
    ('2027-01-02 05:03:53', 4.6, 10.000),
    ('2027-01-02 04:35:58', 5.1, 10.000),
    ('2027-01-02 02:20:37', 3.5, 5.000),
    ('2027-01-01 23:45:11', 4.9, 10.000),
    ('2027-01-01 23:33:59', 2.7, 118.300),
    ('2027-01-01 22:45:01', 2.96, 9.840),
    ('2027-01-01 22:44:09', 3.07, 37.290),
    ('2027-01-01 22:43:33', 5.4, 48.880),
    ('2027-01-01 22:01:56', 3.3, 20.000),
    ('2027-01-01 21:47:52', 4.9, 10.000),
    ('2027-01-01 21:43:52', 3.86, 25.000),
    ('2027-01-01 21:38:02', 3.9, 71.300),
    ('2027-01-01 21:31:38', 2.8, 77.900),
    ('2027-01-01 21:16:51', 4.5, 142.272),
    ('2027-01-01 21:12:11', 3.4, 4.800),
    ('2027-01-01 20:49:30', 4.0, 42.340),
    ('2027-01-01 20:35:32', 5.2, 10.000),
    ('2027-01-01 20:29:21', 3.13, 20.300),
    ('2027-01-01 19:55:14', 4.5, 82.156),
    ('2027-01-01 19:53:08', 4.0, 22.000),
    ('2027-01-01 19:43:41', 4.5, 74.549),
    ('2027-01-01 17:39:09', 4.5, 543.112),
    ('2027-01-01 16:35:07', 2.7, 21.900),
    ('2027-01-01 14:44:47', 2.6, 1.300),
    ('2027-01-01 14:35:00', 2.8, 6.100),
    ('2027-01-01 14:19:26', 3.1, 164.300),
    ('2027-01-01 13:58:39', 2.5, 109.400),
    ('2027-01-01 13:47:24', 2.5, 74.800),
    ('2027-01-01 10:33:55', 3.42, 54.590)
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
