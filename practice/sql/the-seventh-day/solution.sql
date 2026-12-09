WITH valid_views AS (
  SELECT
    u.user_id,
    TO_CHAR(u.signup_date, 'yyyy-MM') AS cohort_month,
    u.signup_date,
    CAST(pv.viewed_at AS DATE) AS viewed_at
  FROM users u
  LEFT JOIN page_views pv ON u.user_id = pv.user_id
  WHERE u.account_status <> 'pending_verification'
),
retention_summary AS (
  SELECT
    cohort_month,
    COUNT(DISTINCT user_id) AS total_signups,
    COUNT(DISTINCT 
      CASE WHEN viewed_at >= signup_date + INTERVAL '7 days' THEN user_id END
      ) AS retained_users
  FROM valid_views
  GROUP BY cohort_month
)
SELECT
  cohort_month,
  total_signups,
  retained_users,
  ROUND(retained_users * 100.0 / total_signups, 1) AS retention_pct
FROM retention_summary
