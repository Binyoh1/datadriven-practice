SELECT 
  svc_name,
  FLOOR(
    SUM(CASE WHEN MONTH(checked) = 3 THEN 1 ELSE 0 END) * 100
    / (
      SUM(CASE WHEN MONTH(checked) = 3 THEN 1 ELSE 0 END)
      + SUM(CASE WHEN MONTH(checked) = 2 THEN 1 END)
    )
  ) AS march_share_pct
FROM svc_health
WHERE checked >= '2026-02-01'
  AND checked < '2026-04-01'
GROUP BY svc_name
