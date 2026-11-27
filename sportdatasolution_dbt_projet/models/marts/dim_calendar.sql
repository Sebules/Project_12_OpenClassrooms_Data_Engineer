--sportdatasolution_dbt_projet/models/marts/dim_calendar.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_calendar_activity_date
        ON {{this}} (activity_date)",
            
    ])}}
SELECT
    activity_date,
    "year",
    "month",
    "day",
    "trimester",
    "semester"
FROM {{ref('calendar')}}