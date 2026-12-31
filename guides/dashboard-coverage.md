# Four branches, four rows. Why are only two branches current?

*Inside Malygin Dynamics · 31 December 2026 · Data quality*

At 09:00 UTC a regional manager opens a dashboard. The refresh succeeded, the newest observation is ten minutes old and the file has four rows for four expected branches. Can the manager compare all four sites?

| Branch | Latest observation (UTC) | Status at 09:00 on 31 December |
|---|---|---|
| North | 31 Dec, 08:50 | Current, sent twice |
| East | 31 Dec, 08:45 | Current, exactly at the limit |
| South | 30 Dec, 09:00 | Stale by the team's rule |
| West | No record | Missing |

The team accepts observations up to 15 minutes old. **Three of four branches are represented, but only two of four are current.** A useful dashboard label would read “Refreshed 09:00 UTC · 2/4 current · South stale · West missing.” Keep West blank until someone confirms whether it had zero activity.

## Reproduce the check in SQLite

Run this self-contained query in SQLite. It reads fictional values and creates no tables. The expected branch list is the starting point because West has no row in the incoming file.

```sql
-- SQLite 3. Fictional daily branch snapshot. All times are UTC.
WITH expected(branch) AS (VALUES ('North'), ('East'), ('South'), ('West')),
received(branch, observed_at) AS (VALUES
  ('North', '2026-12-31 08:50:00'),
  ('North', '2026-12-31 08:50:00'),
  ('East',  '2026-12-31 08:45:00'),
  ('South', '2026-12-30 09:00:00')
),
latest AS (
  SELECT branch, MAX(observed_at) AS last_seen
  FROM received GROUP BY branch
)
SELECT e.branch, l.last_seen,
  CASE WHEN l.branch IS NULL THEN 'missing'
       WHEN l.last_seen IS NULL THEN 'unknown'
       WHEN l.last_seen > '2026-12-31 09:00:00' THEN 'future'
       WHEN l.last_seen < '2026-12-31 08:45:00' THEN 'stale'
       ELSE 'current' END AS status
FROM expected AS e LEFT JOIN latest AS l ON e.branch = l.branch
ORDER BY e.branch;
```

Move East back one second to 08:44:59 in the input. The newest timestamp in the file stays at 08:50, but only one branch now meets the threshold.

For your own data, use consistent UTC timestamps in the format shown, validate dates before comparing them and match stable branch IDs. The query checks the latest observation per branch. It cannot tell whether every transaction arrived. For that, compare expected batches or source totals as a separate step.

## Where to start with a CSV export

If your problem is repeated rows like North’s, [watch the CSV import demonstration](https://www.youtube.com/shorts/gavPQEyiT2o). [Malygin Dynamics CSV Data Quality Studio v0.1 · $25](https://malyginyuriy.gumroad.com/l/qbwmb?utm_source=github&utm_medium=organic&utm_campaign=dashboard_coverage&utm_content=four_branches_31dec) lets you preview exact duplicates and empty fields before export. Check that repeated records are genuinely duplicates before removing them.

If your problem is a missing branch like West, use the free query above with an independent list of expected sites. The desktop CSV tool does not run this SQL or monitor live dashboards.
