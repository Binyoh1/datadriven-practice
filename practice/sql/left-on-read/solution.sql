SELECT 
  campaign,
  SUM(opened) AS open_count
FROM push_notifs
WHERE campaign IS NOT NULL
GROUP BY campaign
HAVING SUM(opened) > (
  SELECT SUM(opened) * 1.0 / COUNT(DISTINCT campaign)
  FROM push_notifs
  WHERE campaign IS NOT NULL
)
ORDER BY open_count DESC
