--sportdatasolution_dbt_projet/models/marts/fact_salaries_sportdatasolution.sql
{{ config(materialized='table')}}

SELECT
    id_salarie,
    nom,
    prenom,
    business_unit,
    date_embauche,
    contrat,
    nb_conges_payes,
    moyen_deplacement,
    distance_meters,
    duration_seconds,
    sport_declare

FROM {{ref('stg_donnees_rh_non_confidentiel')}}