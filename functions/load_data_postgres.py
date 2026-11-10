import pandas as pd
import os
from sqlalchemy import create_engine, text

def load_data_psql(fichier_excel:str,url_postgres,schema:str,name_table:str, if_exists='replace'):

    # Lecture du fichier Excel
    df = pd.read_excel(fichier_excel)
    print(f"Nombre de lignes : {len(df)}")
    print(f"Colonnes : {list(df.columns)}")
    # Connexion à PostgreSQL
    engine = create_engine(url_postgres)
    # Création du schéma si nécessaire
    with engine.begin() as conn:
      conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema}"))
    # Création de la table dans PostgreSQL
    df.to_sql(
    name=name_table,
    con=engine,
    schema=schema,
    if_exists=if_exists,
    index=False
    )
    print("Chargement PostgreSQL terminé avec succès !")
    print(f"{len(df)} lignes importées dans {schema}.{name_table}")