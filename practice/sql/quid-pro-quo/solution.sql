SELECT DISTINCT
  cr1.repo_name,
  cr1.reviewer AS first_engineer,
  cr2.reviewer AS second_engineer
FROM code_reviews cr1
JOIN code_reviews cr2 ON cr1.repo_name = cr2.repo_name
  AND cr1.reviewer < cr2.reviewer
