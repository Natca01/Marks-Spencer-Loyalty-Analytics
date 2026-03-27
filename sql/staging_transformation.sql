-- Creating a partitioned and clustered staging table for M&S Sparks
CREATE OR REPLACE TABLE `ms-analytics-project.m_and_s_analytics.stg_sparks_loyalty`
PARTITION BY signup_date
CLUSTER BY loyalty_tier, preferred_department AS
SELECT
    customer_id,
    INITCAP(name) AS customer_name,
    LOWER(email) AS email_address,
    SAFE.PARSE_DATE('%Y-%m-%d', signup_date) AS signup_date,
    loyalty_tier,
    preferred_department,
    CAST(total_points_earned AS INT64) AS total_points,
    is_active_sparks_user,
    last_store_visited
FROM `ms-analytics-project.m_and_s_analytics.raw_sparks_loyalty`;