import pandas as pd
import os
import json
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from functions.load_data_postgres import load_data_psql
from functions.google_maps_interrogation import interrogation_api_routes, interrogation_api_geocoding
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Chargement des variables environnement
load_dotenv()

# Configuration de la connexion à PostgreSQL
PGDATABASE = os.getenv("POSTGRES_DB")
PGUSER = os.getenv("POSTGRES_USER")
PGPASSWORD = os.getenv("POSTGRES_PASSWORD")
PGHOST = os.getenv("POSTGRES_HOST")
PGPORT = os.getenv("POSTGRES_PORT")

# Format: postgresql+driver://username:password@host:port/database_name
url_postgres = f"postgresql://{PGUSER}:{PGPASSWORD}@{PGHOST}:{PGPORT}/{PGDATABASE}"

try:
    engine = create_engine(url_postgres)
    print("Connexion PostgreSQL réussie!")
except Exception as e:
    print("Pas de connexion PostgreSQL, vérifier les éléments de configuration")
    print("Erreur:", e)

# Lecture de la base de données pour récupérer les données RH et sportives nécessaires
def charger_donnees_references():    
    with engine.connect() as conn:
        df_adresse = pd.read_sql(text("""
        SELECT 
        "ID salarié"::VARCHAR AS id_salarie,
        "Adresse du domicile"::VARCHAR AS adresse
        FROM raw.hr_data"""), conn)

    return df_adresse


ADRESSE_TRAVAIL = os.environ["ADRESSE_TRAVAIL"]

df_adresse = charger_donnees_references()

df_adresse["distance_meters_dt"]= df_adresse["adresse"].apply(lambda x: interrogation_api_routes(x,ADRESSE_TRAVAIL)[0])
df_adresse["duration_seconds_dt"]= df_adresse["adresse"].apply(lambda x: interrogation_api_routes(x,ADRESSE_TRAVAIL)[1])

df_adresse["coordonnees_gps"]= df_adresse["adresse"].apply(lambda x:interrogation_api_geocoding(x))
df_adresse["coordonnees_gps_travail"]= interrogation_api_geocoding(ADRESSE_TRAVAIL)

load_data_psql(df_adresse,url_postgres,'raw','hr_data_adresses')

