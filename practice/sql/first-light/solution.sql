WITH valid_builds AS (
  SELECT 
    repo_name,
    MIN(built_at) as first_success_at
  FROM ci_builds
  WHERE status = 'success'
  GROUP BY repo_name
)
SELECT 
  rc.author,
  AVG(added) AS avg_lines_added,
  AVG(removed) AS avg_lines_removed
FROM repo_commits rc
JOIN valid_builds vb ON rc.repo_name = vb.repo_name
  AND rc.commit_at < vb.first_success_at
GROUP BY rc.author
ORDER BY avg_lines_added DESC
