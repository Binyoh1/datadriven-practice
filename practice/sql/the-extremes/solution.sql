WITH svc_ranking AS (
  SELECT
    svc_name,
    SUM(amount) AS total_amount,
    DENSE_RANK() OVER (ORDER BY SUM(amount)) AS svc_rank_top,
    DENSE_RANK() OVER (ORDER BY SUM(amount) DESC) AS svc_rank_bottom
  FROM cloud_costs
  WHERE amount >= 0
  GROUP BY svc_name
)
SELECT
  svc_name,
  total_amount
FROM svc_ranking
WHERE svc_rank_top <= 3
  OR svc_rank_bottom <= 3
ORDER BY total_amount
