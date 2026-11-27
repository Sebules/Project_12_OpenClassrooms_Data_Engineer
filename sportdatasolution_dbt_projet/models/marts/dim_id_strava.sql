--sportdatasolution_dbt_projet/models/marts/dim_id_strava.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_id_strava_id
        ON {{this}} (id_strava)",
            
    ])}}
SELECT
    id_strava,
    id_salarie
FROM {{ref('stg_id_salarie_id_strava')}}
