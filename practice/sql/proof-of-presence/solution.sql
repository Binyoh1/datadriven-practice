SELECT 
  platform,
  ROUND(
    SUM(CASE WHEN opened THEN 1 END) * 1.0 / COUNT(notif_id),
    2
  ) AS confirmation_rate,
  ROUND(
    SUM(CASE WHEN NOT opened THEN 1 END) * 1.0 / COUNT(notif_id),
    2
  ) AS ignored_rate
FROM push_notifs_2fa
WHERE status = 'delivered'
GROUP BY platform
ORDER BY confirmation_rate DESC
