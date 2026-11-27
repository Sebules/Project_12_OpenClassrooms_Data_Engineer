-- sportdatasolution_dbt_projet/models/staging/stg_donnees_rh_non_confidentiel.sql
{{config(materialized='view')}}

WITH hr_data AS (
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
    ),

    distances AS (
    SELECT
    id_salarie,
    (distance_duration.value ->> 'distanceMeters')::NUMERIC AS distance_meters,
    TRIM(TRAILING 's' FROM distance_duration.value ->> 'duration')::INTEGER AS duration_seconds
    FROM {{source('database_dss','hr_data_adresses')}} a
    CROSS JOIN LATERAL jsonb_array_elements(a."distance_meters_duration_seconds_dt"::jsonb -> 'routes') AS distance_duration(value) -- -> 'routes' permet d'accéder à la clé 'routes' du JSON, qui contient un tableau. jsonb_array_elements permet de récupérer chaque élément du tableau routes.
)
    
SELECT
    hr_data.*,
    distances.distance_meters,
    distances.duration_seconds,
    LOWER(unaccent("Pratique d'un sport"::VARCHAR)) AS sport_declare
    FROM {{source('database_dss', 'sportive_data')}} sportive_data
    JOIN hr_data ON sportive_data."ID salarié"::VARCHAR = hr_data.id_salarie
    JOIN distances ON distances.id_salarie = hr_data.id_salarie 