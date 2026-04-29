-- Example analytical query
SELECT
    name,
    COUNT(*)    AS record_count,
    MIN(created_at) AS first_seen,
    MAX(created_at) AS last_seen
FROM demo.public.example
GROUP BY 1
ORDER BY 2 DESC;
