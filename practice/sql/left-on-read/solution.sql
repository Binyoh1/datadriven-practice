SELECT 
  campaign,
  SUM(CASE WHEN opened THEN 1 ELSE 0 END) AS open_count
FROM push_notifs
WHERE campaign IS NOT NULL
GROUP BY campaign
HAVING SUM(CASE WHEN opened THEN 1 ELSE 0 END) > (
  SELECT AVG(CASE WHEN opened THEN 1 ELSE 0 END)
  FROM push_notifs
)
ORDER BY open_count DESC
