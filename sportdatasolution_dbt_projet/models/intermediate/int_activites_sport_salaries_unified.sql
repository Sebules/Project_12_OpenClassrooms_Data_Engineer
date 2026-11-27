--sportdatasolution_dbt_projet/models/intermediate/int_activites_sport_salaries_unified.sql

WITH donnees_strava AS (
    SELECT 
    id_activite,
    id_athlete,
    sport_type,
    sport,
    distance_parcourue,
    date_debut,
    temps_ecoule_secondes,
    commentaire_sportif
    FROM {{ref('stg_donnees_strava')}}
    ),

donnees_non_confidentiel AS (
    SELECT
    a.id_salarie,
    b.id_strava AS id_athlete,
    a.sport_declare
    FROM {{ref('stg_donnees_rh_non_confidentiel')}} a
    INNER JOIN {{ref('stg_id_salarie_id_strava')}} b ON a.id_salarie = b.id_salarie
    ),

sport_strava AS (
    SELECT
    sport_declare,
    sport_type_strava AS sport_type
    FROM {{ref('stg_sport_types_strava')}}
    ),
    
-- Pour chaque salarié : son sport déclaré et le sport_type Strava correspondant
donnees_non_confidentiel_sport_strava AS (
    SELECT
    donnees_non_confidentiel.id_salarie,
    donnees_non_confidentiel.id_athlete,
    donnees_non_confidentiel.sport_declare,
    sport_strava.sport_type
    FROM donnees_non_confidentiel
    INNER JOIN sport_strava ON donnees_non_confidentiel.sport_declare = sport_strava.sport_declare
    )

-- On ne garde que les activités Strava dont le salarié est connu côté RH
-- et dont le sport_type correspond au sport déclaré par ce salarié
SELECT
    donnees_strava.id_activite,
    donnees_non_confidentiel_sport_strava.id_salarie,
    donnees_non_confidentiel_sport_strava.id_athlete,
    donnees_non_confidentiel_sport_strava.sport_declare,
    donnees_non_confidentiel_sport_strava.sport_type,
    donnees_strava.sport AS sport_info_dans_strava,
    ROUND(donnees_strava.distance_parcourue,2) AS distance_parcourue,
    donnees_strava.date_debut::DATE AS date_debut,
    donnees_strava.date_debut AS date_et_heure_debut,    
    donnees_strava.temps_ecoule_secondes,
    donnees_strava.commentaire_sportif
FROM donnees_strava
INNER JOIN donnees_non_confidentiel_sport_strava
    ON donnees_strava.id_athlete = donnees_non_confidentiel_sport_strava.id_athlete
    AND donnees_strava.sport_type = donnees_non_confidentiel_sport_strava.sport_type



    


