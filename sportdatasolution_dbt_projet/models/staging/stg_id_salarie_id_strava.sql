-- sportdatasolution_dbt_projet/models/staging/stg_id_salarie_id_strava.sql

{{config(materialized='view')}}


SELECT
    "ID strava"::VARCHAR AS id_strava,
    "ID salarié"::VARCHAR AS id_salarie
FROM {{ref('id_salarie_id_strava')}}
