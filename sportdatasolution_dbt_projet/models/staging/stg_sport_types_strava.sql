-- sportdatasolution_dbt_projet/models/staging/stg_sport_types_strava.sql

{{config(materialized='view')}}

SELECT
    LOWER(unaccent(libelle_francais)) AS sport_declare,
    sport_type_strava,
    distance_min_m,
    distance_max_m,
    duree_min_s,
    duree_max_s    
FROM {{ref('sport_types_strava')}}
ORDER BY libelle_francais 