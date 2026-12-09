SELECT 
  svc_name,
  MAX(amount) AS max_amount,
  AVG(amount) AS avg_amount
FROM cloud_costs
WHERE LOWER(provider) IN ('aws', 'gcp')
  AND svc_name NOT IN (
    SELECT DISTINCT
      svc_name
    FROM cloud_costs
    WHERE region = 'ap-southeast-1'
  )
GROUP BY svc_name
HAVING AVG(amount) >= 800
