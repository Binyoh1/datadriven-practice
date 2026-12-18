WITH user_avgs AS (
  SELECT 
    user_id,
    AVG(total_amount) AS avg_amount
  FROM transactions
  GROUP BY user_id
),
ovr_avg AS (
  SELECT AVG(total_amount) AS ovr_avg
  FROM transactions
)
SELECT 
  ua.user_id,
  CASE 
    WHEN (ua.avg_amount - oa.ovr_avg) * 100.0 / oa.ovr_avg > 5.0 THEN 'high'
    WHEN (avg_amount - oa.ovr_avg) * 100.0 / oa.ovr_avg < -5.0 THEN 'low'
    ELSE 'medium'
  END AS tier
FROM user_avgs ua
CROSS JOIN ovr_avg oa
