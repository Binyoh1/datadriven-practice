WITH user_campaigns AS (
  SELECT 
    user_id,
    ad_campaign,
    RANK() OVER (
      PARTITION BY user_id
      ORDER BY SUM(revenue) DESC
    ) AS campaign_rank
  FROM ad_impressions
  WHERE clicked
  GROUP BY 
    user_id,
    ad_campaign
)
SELECT 
  user_id,
  ad_campaign
FROM user_campaigns
WHERE campaign_rank = 1
