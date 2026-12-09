WITH repo_dates AS (
  SELECT
    repo_name,
    CAST(commit_at AS TIMESTAMP) AS commit_date,
    LAG(CAST(commit_at AS TIMESTAMP), 1) OVER (
      PARTITION BY repo_name
      ORDER BY commit_at
    ) AS prev_commit_date
  FROM repo_commits
),
silence_ranking AS (
  SELECT
    repo_name,
    (STRFTIME('%s', commit_date) - STRFTIME('%s', prev_commit_date)) / 86400.0 AS longest_silence,
    DENSE_RANK() OVER (
      PARTITION BY repo_name
      ORDER BY (commit_date - prev_commit_date) DESC
    ) AS repo_rank,
    COUNT(*) OVER (PARTITION BY repo_name) AS commit_count
  FROM repo_dates
)
SELECT 
  repo_name,
  longest_silence,
  DENSE_RANK() OVER (
    ORDER BY longest_silence DESC
  ) AS silence_rank
FROM silence_ranking
WHERE repo_rank = 1
  AND commit_count > 32
