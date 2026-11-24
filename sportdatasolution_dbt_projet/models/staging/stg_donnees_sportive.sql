-- sportdatasolution_dbt_projet/models/staging/stg_donnees_sportive.sql
{{config(materialized='view')}}

SELECT DISTINCT
    "Pratique d'un sport"::VARCHAR AS sport_declare
    FROM {{source('database_dss', 'sportive_data')}}
    WHERE "Pratique d'un sport" IS NOT NULL