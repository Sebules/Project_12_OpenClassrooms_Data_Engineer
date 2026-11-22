-- sportdatasolution_dbt_projet/models/staging/stg_donnees_rh_non_confidentiel.sql
{{config(materialized='view')}}

SELECT
    "ID salarié"::VARCHAR AS id_salarie,
    "Nom"::VARCHAR AS nom,
    "Prénom"::VARCHAR AS prenom,
    "BU"::VARCHAR AS business_unit,
    "Date d'embauche"::DATE AS date_embauche,
    "Type de contrat"::VARCHAR AS contrat,
    "Nombre de jours de CP"::INTEGER AS nb_conges_payes,
    "Moyen de déplacement"::VARCHAR AS moyen_deplacement
    FROM {{source('database_dss', 'hr_data')}}