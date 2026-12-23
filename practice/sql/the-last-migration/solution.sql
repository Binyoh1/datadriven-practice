SELECT 
  *
FROM migrations
WHERE version = (
  SELECT version
  FROM migrations
  WHERE migr_id = (
    SELECT MAX(migr_id)
    FROM migrations
  )
)
