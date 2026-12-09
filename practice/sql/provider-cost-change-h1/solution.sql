SELECT 
  UPPER(provider) AS provider,
  (
    AVG(CASE WHEN  EXTRACT(MONTH FROM bill_date) = 7 THEN amount END) 
    - AVG(CASE WHEN EXTRACT(MONTH FROM bill_date) = 1 THEN amount END)
  ) AS amount_change
FROM cloud_costs
GROUP BY UPPER(provider)
ORDER BY provider
