-- sportdatasolution_dbt_projet/models/staging/stg_donnees_strava.sql

{{config(materialized='view')}}

SELECT 
     id::VARCHAR AS id_activite,
    (athlete::jsonb ->> 'id')::VARCHAR AS id_athlete,
    sport_type::VARCHAR,
    distance::DECIMAL AS distance_parcourue,
    start_date::TIMESTAMP AS date_debut,
    elapsed_time::INTEGER AS temps_ecoule_secondes,
    LOWER(unaccent(name::VARCHAR)) AS sport, -- Attention, l'extension unaccent est à créer dans la base de données en exécutant CREATE EXTENSION IF NOT EXISTS unaccent;
    description::VARCHAR AS commentaire_sportif  

FROM {{source('database_dss','donnees_strava_raw')}}
