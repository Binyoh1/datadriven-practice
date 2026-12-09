WITH first_migrations AS (
  SELECT 
    db_name,
    MIN(migr_id) AS first_migration
  FROM migrations
  GROUP BY db_name
)
SELECT
  m.*
FROM migrations m
JOIN first_migrations fm ON m.migr_id = fm.first_migration
