--sportdatasolution_dbt_projet/models/marts/dim_business_units.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_business_type
        ON {{this}} (business_unit)",
            
    ])}}
SELECT
    business_unit,
    signification
FROM {{ref('business_units')}}
