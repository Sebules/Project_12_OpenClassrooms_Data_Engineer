-- setup_roles.sql : à exécuter en superuser (ex. "postgres"),
-- sur la base qui contient le schéma raw, AVANT le prochain `dbt run`.

--
-- Deux notions à ne pas confondre :
--   * un PROFIL = un rôle SANS connexion (NOLOGIN) qui porte les droits
--                 (db_admin, db_lecteur, db_lecteur_restreint)
--   * un COMPTE = un rôle AVEC connexion (LOGIN + mot de passe), membre d'un profil,
--                 dont il reçoit automatiquement les droits

-- 1) Les 3 profils (personne ne se connecte avec)
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'db_admin') THEN
        CREATE ROLE db_admin NOLOGIN;
    END IF; 

    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'db_lecteur') THEN
        CREATE ROLE db_lecteur NOLOGIN;
    END IF;

    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'db_lecteur_restreint') THEN
        CREATE ROLE db_lecteur_restreint NOLOGIN;
    END IF;
END
$$;
-- 2) Les droits des profils
--    Admin : propriétaire des schémas, donc peut tout lire, créer et modifier
GRANT CREATE ON DATABASE database_dss TO db_admin;
ALTER SCHEMA raw OWNER TO db_admin;
GRANT ALL ON ALL TABLES IN SCHEMA raw TO db_admin;
CREATE SCHEMA IF NOT EXISTS analytics AUTHORIZATION db_admin;
ALTER SCHEMA analytics OWNER TO db_admin;
GRANT ALL ON ALL TABLES IN SCHEMA analytics TO db_admin;
GRANT USAGE, CREATE ON SCHEMA analytics TO db_admin;

--    Lecteurs : peuvent entrer dans analytics. C'est tout :
--    le droit de lire chaque table est donné par dbt (config `grants`).
GRANT USAGE ON SCHEMA analytics TO db_lecteur, db_lecteur_restreint;

-- 3) Les comptes techniques (utilisés par l'administrateur et comme exemple)
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'admin_dbt') THEN
        CREATE ROLE admin_dbt LOGIN PASSWORD 'CHANGER_MOI';
    END IF;

    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'profil_powerbi_complet') THEN
        CREATE ROLE profil_powerbi_complet LOGIN PASSWORD 'CHANGER_MOI';
    END IF;

    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'profil_powerbi_restreint') THEN
        CREATE ROLE profil_powerbi_restreint LOGIN PASSWORD 'CHANGER_MOI';
    END IF;
END
$$;

GRANT db_admin TO admin_dbt;                    -- dbt : profil admin

GRANT db_lecteur TO profil_powerbi_complet;      -- modèle Power BI "complet"

GRANT db_lecteur_restreint TO profil_powerbi_restreint;  -- modèle Power BI "restreint"

-- 4) Comptes personnels : autant que nécessaire par profil.
--    Décommenter et répéter pour chaque personne :
-- CREATE ROLE sebastien LOGIN PASSWORD 'CHANGER_MOI';
-- GRANT db_admin TO sebastien;                   -- sebastien est administrateur
-- CREATE ROLE bob LOGIN PASSWORD 'CHANGER_MOI';
-- GRANT db_lecteur_restreint TO bob;         -- bob est lecteur restreint
-- Pour retirer un accès : REVOKE db_lecteur_restreint FROM bob;

