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

hr_data_gps_distance AS(
    SELECT
    a.id_salarie::VARCHAR AS id_salarie,
    (distance_duration.value ->> 'distanceMeters')::NUMERIC AS distance_meters,
    TRIM(TRAILING 's' FROM distance_duration.value ->> 'duration')::INTEGER AS duration_seconds,
    (gps_data.value ->'location' ->> 'latitude')::NUMERIC AS latitude, -- -> location est une clé du dictionnaire JSON qui contient un autre dictionnaire avec les clés 'latitude' et 'longitude'. On utilise ->> pour récupérer la valeur de la clé 'latitude' sous forme de texte, puis on la convertit en NUMERIC.
    (gps_data.value ->'location' ->> 'longitude')::NUMERIC AS longitude,
    (gps_data_travail.value ->'location' ->> 'latitude')::NUMERIC AS latitude_travail,
    (gps_data_travail.value ->'location' ->> 'longitude')::NUMERIC AS longitude_travail
    FROM {{source('database_dss','hr_data_adresses')}} a
    CROSS JOIN LATERAL jsonb_array_elements(a."distance_meters_duration_seconds_dt"::jsonb -> 'routes') AS distance_duration(value) -- -> 'routes' permet d'accéder à la clé 'routes' du JSON, qui contient un tableau. jsonb_array_elements permet de récupérer chaque élément du tableau routes.
    CROSS JOIN LATERAL jsonb_array_elements(a."coordonnees_gps"::jsonb ->'results') AS gps_data(value)
    CROSS JOIN LATERAL jsonb_array_elements(a."coordonnees_gps_travail"::jsonb ->'results') AS gps_data_travail(value)
)

SELECT
    hr_data_confidentiel.id_salarie,
    hr_data_confidentiel.date_naissance,
    hr_data_confidentiel.salaire_brut,
    hr_data_confidentiel.adresse_domicile,
    hr_data_gps_distance.distance_meters,
    hr_data_gps_distance.duration_seconds,
    hr_data_gps_distance.latitude,
    hr_data_gps_distance.longitude,
    hr_data_gps_distance.latitude_travail,
    hr_data_gps_distance.longitude_travail

FROM hr_data_confidentiel
LEFT JOIN hr_data_gps_distance ON hr_data_confidentiel.id_salarie = hr_data_gps_distance.id_salarie