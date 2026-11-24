--sportdatasolution_dbt_projet/models/marts/dim_sports.sql
{{ config(materialized='table')}}
SELECT
    sport_declare
FROM {{ref('stg_donnees_sportive')}}