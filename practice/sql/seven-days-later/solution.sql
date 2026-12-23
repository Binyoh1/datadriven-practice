WITH impression_summary AS (
  SELECT 
    ad_campaign,
    COUNT(impression_id) AS impressions,
    SUM(clicked) AS clicks,
    ROUND(SUM(clicked) * 100.0 / COUNT(impression_id), 2) AS ctr_pct,
    COUNT(DISTINCT CASE WHEN clicked = 1 THEN user_id END) AS clickers
  FROM ad_impressions
  WHERE user_id IS NOT NULL
  GROUP BY ad_campaign
  HAVING SUM(clicked) >= 4
),
conversion_summary AS (
  SELECT 
    ai.ad_campaign,
    COUNT(DISTINCT ai.user_id) AS conversions
  FROM ad_impressions ai
  JOIN transactions t ON ai.user_id = t.user_id
    AND ai.clicked = 1
    AND t.total_amount > 0
  WHERE t.transaction_date BETWEEN ai.impression_time AND ai.impression_time + INTERVAL '7 days'
  GROUP BY ai.ad_campaign
)
SELECT
  i.ad_campaign,
  i.impressions,
  i.clicks,
  i.ctr_pct,
  COALESCE(c.conversions, 0) AS conversions,
  NULLIF(conversions * 100.0 / clickers, 0) AS conversion_rate_pct
FROM impression_summary i
LEFT JOIN conversion_summary c ON i.ad_campaign = c.ad_campaign
