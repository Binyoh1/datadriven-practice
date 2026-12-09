WITH valid_feat_flags AS (
  SELECT 
    flag_id,
    flag_name,
    owner
  FROM feat_flags
  WHERE rollout IS NOT NULL
),
vote_fractions AS (
  SELECT
    owner,
    COUNT(flag_id) AS flag_votes,
    CAST(1.0/COUNT(flag_id) AS DECIMAL) AS vote_fraction
  FROM valid_feat_flags
  GROUP BY owner
)
SELECT
  f.flag_name,
  SUM(v.vote_fraction) AS effective_votes,
  (
    SUM(v.vote_fraction) * 100.0 / MAX(SUM(v.vote_fraction)) OVER ()
  ) AS pct_of_leader
FROM valid_feat_flags f
JOIN vote_fractions v ON f.owner = v.owner
GROUP BY f.flag_name
