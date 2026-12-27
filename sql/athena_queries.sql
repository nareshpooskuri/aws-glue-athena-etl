-- Amazon Athena queries over curated Parquet in S3
CREATE EXTERNAL TABLE IF NOT EXISTS analytics.events_curated (
    event_id STRING,
    user_id STRING,
    event_type STRING
)
PARTITIONED BY (event_date STRING)
STORED AS PARQUET
LOCATION 's3://<curated-bucket>/events/';

MSCK REPAIR TABLE analytics.events_curated;

-- Daily event counts by type
SELECT event_date, event_type, COUNT(*) AS events, COUNT(DISTINCT user_id) AS users
FROM analytics.events_curated
WHERE event_date >= '2026-01-01'
GROUP BY event_date, event_type
ORDER BY event_date, event_type;
