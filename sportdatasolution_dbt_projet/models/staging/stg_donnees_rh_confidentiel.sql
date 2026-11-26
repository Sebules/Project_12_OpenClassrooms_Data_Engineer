-- sportdatasolution_dbt_projet/models/staging/stg_donnees_rh_confidentiel.sql
{{config(materialized='view')}}


WITH hr_data_confidentiel AS (
    SELECT
    "ID salarié"::VARCHAR AS id_salarie,
    "Date de naissance"::DATE AS date_naissance,
    "Salaire brut"::NUMERIC AS salaire_brut,
    "Adresse du domicile"::VARCHAR AS adresse_domicile
    FROM {{source('database_dss', 'hr_data')}}
    ),


hr_data_gps_coordinate AS(
    SELECT
    id_salarie::VARCHAR AS id_salarie,
    (coordonnees_gps::jsonb -> 'results' -> 0 -> 'location' ->> 'latitude')::NUMERIC AS latitude,
    (coordonnees_gps::jsonb -> 'results' -> 0 -> 'location' ->> 'longitude')::NUMERIC AS longitude,
    (coordonnees_gps_travail::jsonb -> 'results' -> 0 -> 'location' ->> 'latitude')::NUMERIC AS latitude_travail,
    (coordonnees_gps_travail::jsonb -> 'results' -> 0 -> 'location' ->> 'longitude')::NUMERIC AS longitude_travail
    FROM {{ source('database_dss', 'hr_data_adresses') }}
)

SELECT
    hr_data_confidentiel.id_salarie,
    hr_data_confidentiel.date_naissance,
    hr_data_confidentiel.salaire_brut,
    hr_data_confidentiel.adresse_domicile,
    hr_data_gps_coordinate.latitude,
    hr_data_gps_coordinate.longitude,
    hr_data_gps_coordinate.latitude_travail,
    hr_data_gps_coordinate.longitude_travail
FROM hr_data_confidentiel
JOIN hr_data_gps_coordinate ON hr_data_confidentiel.id_salarie = hr_data_gps_coordinate.id_salarie