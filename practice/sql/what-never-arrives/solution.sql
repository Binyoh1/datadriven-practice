SELECT 
  pipe_name,
  SUM(rows_in) - SUM(rows_out) AS records_dropped
FROM data_pipes
WHERE LOWER(status) = 'success'
  AND rows_in IS NOT NULL
GROUP BY pipe_name
ORDER BY records_dropped DESC
