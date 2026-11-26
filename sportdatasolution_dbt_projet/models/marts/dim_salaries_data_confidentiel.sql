-- sportdatasolution_dbt_projet/models/marts/dim_salaries_data_confidentiel.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_salarie_data_conf_id
        ON {{this}} (id_salarie)"
    ]        
    )}}
    
SELECT
    id_salarie,
    date_naissance,
    salaire_brut,
    adresse_domicile,
    latitude,
    longitude,
    latitude_travail,
    longitude_travail
FROM {{ref('stg_donnees_rh_confidentiel')}}