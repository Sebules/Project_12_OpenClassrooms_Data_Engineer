-- sportdatasolution_dbt_projet/models/staging/stg_donnees_sportive.sql
{{config(materialized='view')}}

SELECT
    "ID salarié"::VARCHAR AS id_salarie,
    "Pratique d'un sport"::VARCHAR AS sport_declare
    FROM {{source('database_dss', 'sportive_data')}}