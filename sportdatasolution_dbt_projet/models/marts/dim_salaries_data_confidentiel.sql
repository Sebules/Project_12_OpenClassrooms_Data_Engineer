-- sportdatasolution_dbt_projet/models/marts/dim_salaries_data_confidentiel.sql
{{ config(materialized='table')}}
SELECT
    id_salarie,
    date_naissance,
    salaire_brut,
    adresse_domicile
    latitude,
    longitude,
    latitude_travail,
    longitude_travail
FROM {{ref('stg_donnees_rh_confidentiel')}}