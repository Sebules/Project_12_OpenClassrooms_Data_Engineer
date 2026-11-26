--sportdatasolution_dbt_projet/models/marts/fact_salaries_sportdatasolution.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_fact_salaries_sportdatasolution_id_salarie
        ON {{this}} (id_salarie)",

        "CREATE INDEX IF NOT EXISTS idx_fact_salaries_sportdatasolution_business_unit
        ON {{this}} (business_unit)",
    
        "CREATE INDEX IF NOT EXISTS idx_fact_salaries_sportdatasolution_contrat
        ON {{this}} (contrat)",
    
        "CREATE INDEX IF NOT EXISTS idx_fact_salaries_sportdatasolution_sport
        ON {{this}} (sport_declare)",

        "ALTER TABLE {{this}} DROP CONSTRAINT IF EXISTS chk_moyen_deplacement",
        "ALTER TABLE {{this}}
        ADD CONSTRAINT chk_moyen_deplacement
        CHECK (moyen_deplacement IN ('Transports en commun','véhicule thermique/électrique','Marche/running','Vélo/Trottinette/Autres'))",
    ]
    )}}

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