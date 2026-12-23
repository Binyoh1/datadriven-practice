WITH mentor_reviews AS (
  SELECT
    review_id,
    repo_name,
    author AS most_tenured_author,
    opened_at
  FROM code_reviews
  QUALIFY ROW_NUMBER() OVER (
    PARTITION BY repo_name 
    ORDER BY opened_at, review_id
  ) = 1
  )
 SELECT
   DISTINCT
   cr.review_id,
   cr.repo_name,
   cr.author,
   mr.most_tenured_author
 FROM code_reviews cr
 JOIN mentor_reviews mr ON cr.repo_name = mr.repo_name
ORDER BY 
  cr.repo_name,
  cr.author,
  cr.review_id
