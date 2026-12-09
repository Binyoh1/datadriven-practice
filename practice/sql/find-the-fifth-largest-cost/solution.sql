WITH cloud_tiers AS (
  SELECT 
    *,
    DENSE_RANK() OVER (ORDER BY amount DESC) AS amount_tier
  FROM cloud_costs
)
SELECT 
  cost_id,
  provider,
  svc_name,
  region,
  amount,
  acct_id,
  bill_date
FROM cloud_tiers
WHERE amount_tier <= 5
