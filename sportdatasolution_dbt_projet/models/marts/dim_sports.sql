--sportdatasolution_dbt_projet/models/marts/dim_sports.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_sport_sport_declare
        ON {{this}} (sport_declare)",
            
    ])}}
SELECT
    sport_declare,
    sport_type_strava,
    distance_min_m,
    distance_max_m,
    duree_min_s,
    duree_max_s    
FROM {{ref('stg_sport_types_strava')}}
