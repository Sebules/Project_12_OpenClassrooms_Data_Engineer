--sportdatasolution_dbt_projet/models/marts/dim_donnees_strava.sql

{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_donnees_strava_id_activite_
        ON {{this}} (id_activite)",
            
    ])}}

SELECT
    id_activite,
    id_athlete,
    sport_type,
    distance_parcourue,
    date_debut,
    temps_ecoule_secondes,
    commentaire_sportif  
FROM {{ref('stg_donnees_strava')}}