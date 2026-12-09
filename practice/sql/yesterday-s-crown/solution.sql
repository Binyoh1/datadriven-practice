WITH svc_daily AS (
  SELECT
    bill_date AS bill_day,
    svc_name,
    SUM(amount) AS total_amount,
    RANK() OVER (
      PARTITION BY bill_date
      ORDER BY SUM(amount) DESC
    ) AS svc_rank
  FROM cloud_costs
  WHERE acct_id IS NOT NULL
  GROUP BY 
    bill_date,
    svc_name
),
daily_spend AS (
  SELECT
    bill_day,
    SUM(total_amount) AS day_total
  FROM svc_daily
  GROUP BY bill_day
),
svc_ranking AS (
  SELECT
    sd.bill_day,
    LAG(sd.svc_name, 1) OVER (ORDER BY sd.bill_day) AS svc_name,
    LAG(sd.total_amount, 1) OVER (ORDER BY sd.bill_day) AS total_amount,
    LAG(ds.day_total, 1) OVER (ORDER BY sd.bill_day) AS prior_day_total
  FROM svc_daily sd
  JOIN daily_spend ds ON sd.bill_day = ds.bill_day
    AND sd.svc_rank = 1
)
SELECT
  *
FROM svc_ranking
WHERE svc_name IS NOT NULL
