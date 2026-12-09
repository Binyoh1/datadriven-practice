WITH cost_tiers AS (
  SELECT
    amount,
    DENSE_RANK() OVER (ORDER BY amount DESC) as cost_tier
  FROM cloud_costs
)
SELECT DISTINCT amount
FROM cost_tiers
WHERE cost_tier <= 3
ORDER BY amount DESC;
