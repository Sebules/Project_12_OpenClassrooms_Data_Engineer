--sportdatasolution_dbt_projet/models/marts/dim_sports.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_sport_sport_declare
        ON {{this}} (sport_declare)",
            
    ])}}
SELECT
    libelle_francais AS sport_declare,
    sport_type_strava
FROM {{ref('sport_types_strava')}}
ORDER BY libelle_francais 