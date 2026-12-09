SELECT
  DATE_PART('year', CAST(bill_date AS DATE)) AS fiscal_year,
  SUM(amount) AS total_spend,
  COUNT(DISTINCT svc_name) AS service_count
FROM cloud_costs
GROUP BY fiscal_year;
