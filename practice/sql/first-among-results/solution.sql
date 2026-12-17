SELECT 
  LENGTH(search_term) AS term_length,
  COUNT(query_id) AS query_count,
  SUM(CASE WHEN clicked_result = 1 THEN 1 ELSE 0 END) AS top_click_count
FROM search_queries
WHERE clicked_result IS NOT NULL
GROUP BY term_length
