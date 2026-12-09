SELECT DISTINCT
  feat_name,
  LOWER(dtype) AS dtype,
  ROUND(AVG(avg_val), 2) AS avg_val,
  ROUND(AVG(null_pct), 2) AS avg_null_pct
FROM ml_features mf1
WHERE source = 'transactions'
  AND NOT EXISTS (
    SELECT 1
    FROM ml_features mf2
    WHERE mf2.feat_name = mf1.feat_name
      AND LOWER(mf2.dtype) = LOWER(mf1.dtype)
      AND mf2.source IN ('page_views', 'ad_impressions')
  )
GROUP BY 
  mf1.feat_name,
  LOWER(mf1.dtype)
ORDER BY 
  mf1.feat_name,
  dtype
