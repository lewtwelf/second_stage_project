
-- Use Case 3: Sherpa
-- Snowflake SQL Implementation Plan (Design Only)


-- RAW table
-- Purpose: Store full REST API payload for audit & replay

CREATE OR REPLACE TABLE raw_sherpa_people_biography_json (
    ingested_at TIMESTAMP,
    payload_json VARIANT
);


-- STAGING table (full refresh)
-- Purpose: Flatten nested JSON into reporting-friendly rows

CREATE OR REPLACE TABLE stg_sherpa_people AS
SELECT
    p.value:id::STRING                AS id,
    p.value:name::STRING              AS name,
    p.value:updated_at::TIMESTAMP     AS updated_at,
    p.value:biography.age::INT        AS age,
    p.value:biography.notes::STRING   AS notes
FROM raw_sherpa_people_biography_json,
     LATERAL FLATTEN(input => payload_json:data) p;


-- Data Quality (dbt-style checks)

-- dbt tests that would be applied:
-- 1. unique:
--      column_name: id
-- 2. not_null:
--      column_name: id
-- 3. not_null:
--      column_name: name
-- 4. not_null:
--      column_name: updated_at
-- 5. row_count_expectation:s
--      row_count > 0
