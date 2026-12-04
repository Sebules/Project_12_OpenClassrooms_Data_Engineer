--sportdatasolution_dbt_projet/models/marts/fact_activites_sport_salaries.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_id_activite
        ON {{this}} (id_activite)",

        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_id_salarie
        ON {{this}} (id_salarie)",
    
        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_id_athlete
        ON {{this}} (id_athlete)",
    
        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_sport_declare
        ON {{this}} (sport_declare)",

        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_sport_type
        ON {{this}} (sport_type)",

        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_date_debut
        ON {{this}} (date_debut)",

    ]
    )}}

SELECT
    id_activite,
    id_salarie,
    id_athlete,
    sport_declare,
    sport_type,
    sport_info_dans_strava,
    distance_parcourue,
    date_debut,
    date_et_heure_debut,
    temps_ecoule_secondes,
    commentaire_sportif
FROM {{ref('int_activites_sport_salaries_unified')}}
WHERE id_activite IN (SELECT id_activite FROM {{ ref('dim_donnees_strava') }})

-- avec le where la table des faits ne garde que les activités qui existent déjà dans dim_donnees_strava. Une activité arrivée après la construction de la dimension est ignorée pour ce run et sera prise au suivant, ce qui évite la violation de clé étrangère.