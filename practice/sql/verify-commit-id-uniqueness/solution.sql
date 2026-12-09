SELECT
  COUNT(commit_id) AS total_commits,
  COUNT(DISTINCT LOWER(TRIM(author))) AS distinct_authors
FROM repo_commits;
