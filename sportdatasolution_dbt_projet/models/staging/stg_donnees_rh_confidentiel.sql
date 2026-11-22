-- sportdatasolution_dbt_projet/models/staging/stg_donnees_rh_confidentiel.sql
{{config(materialized='view')}}

SELECT
    "ID salarié"::VARCHAR AS id_salarie,
    "Date de naissance"::DATE AS date_naissance,
    "Salaire brut"::NUMERIC AS salaire_brut,
    "Adresse du domicile"::VARCHAR AS adresse_domicile
    FROM {{source('database_dss', 'hr_data')}}