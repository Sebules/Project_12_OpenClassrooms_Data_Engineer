import pandas as pd
import os
import json
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from confluent_kafka import Consumer
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from functions.llm_message_slack import prompt_llm, llm_ollama_model
from functions.formatage_texte import formater_donnees
from sqlalchemy import create_engine, text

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

# Connexion à PostgreSQL
engine = create_engine(url_postgres)
if engine:
    print("Connexion PostgreSQL réussie!")
else:
    print("Pas de connexion PostgreSQL, vérifier les éléments de configuration")
    
# Lecture de la base de données pour récupérer les données RH et sportives nécessaires
with engine.connect() as conn:
    df_hr = pd.read_sql(text("""
    SELECT 
    "ID salarié" AS id_salarie,
    "Nom" AS nom,
    "Prénom" AS prenom
    FROM raw.hr_data"""), conn)

    df_sport = pd.read_sql(text("""
    SELECT 
    "ID salarié" AS id_salarie,
    "Pratique d'un sport" AS sport_declare
    FROM raw.sportive_data"""), conn)

df_hr.info()
print(df_hr.head())
df_sport.info()
print(df_sport.head())
df_sport['id_salarie'] = df_sport['id_salarie'].apply(lambda x: str(x).strip())
df_hr['id_salarie'] = df_hr['id_salarie'].apply(lambda x: str(x).strip())

# Création du consumer
# https://docs.confluent.io/platform/current/clients/confluent-kafka-python/html/index.html#pyclient-error-consumer
# https://www.redpanda.com/blog/python-redpanda-kafka-api-tutorial
consumer = Consumer({
    "bootstrap.servers": "localhost:19092,localhost:29092,localhost:39092",
    "security.protocol": "SASL_PLAINTEXT",
    "sasl.mechanism": "SCRAM-SHA-256",
    "sasl.username": os.getenv("REDPANDA_USER", "superuser"),
    "sasl.password": os.getenv("REDPANDA_PASSWORD", "secretpassword"),
    "group.id": "groupe_slack",
    "auto.offset.reset":"earliest",
    "error_cb": lambda err: print(f"Erreur Kafka : {err}"),
})

topic = "import_donnees_strava"
consumer.subscribe([topic])
lignes = []

# LLM pour la génération des messages Slack
llm = llm_ollama_model("qwen2.5:3b")
chaine = prompt_llm() | llm | StrOutputParser()

try:
    print(f"En attente de messages sur le topic {topic}...")
    while True:   # le service tourne en continu
        message = consumer.poll(1.0) # on attend 1 seconde max
        
        if message is None:          # rien reçu pendant 1 seconde, on réessaie
            continue
        if message.error():          # erreur côté Kafka, on l'affiche
            print(f"Erreur : {message.error()}")
            continue
        topic_info = f"topic: {message.partition()}|{message.offset()})"
        message_info = f"key: {message.key()}, {message.value()}"
        print(f"{topic_info}, {message_info}")
    
        donnee = json.loads(message.value().decode('utf-8'))
        print(donnee['ID Salarié'])
        print(donnee['Type de sport'])
        donnee_formatee = formater_donnees(donnee)
        print(donnee_formatee)
        id_salarie = str(donnee['ID Salarié']).strip()
        sport = donnee['Type de sport']   
        
        if id_salarie in df_sport['id_salarie'].values:
        
            # Récupération du sport déclaré
            sport_declare = df_sport.loc[df_sport['id_salarie'] == id_salarie,'sport_declare'].iloc[0]
        
            if pd.notna(sport_declare) and sport_declare == sport:
        
                # Récupération des informations RH
                salarie = df_hr.loc[df_hr['id_salarie'] == id_salarie,['nom', 'prenom']]
                
                if not salarie.empty:
                    nom = salarie.iloc[0]['nom']
                    prenom = salarie.iloc[0]['prenom']
                    nom_complet = f"{prenom} {nom}"  
                    rep = chaine.invoke({"data": donnee_formatee , "nom_complet": nom_complet,"commentaire": "optionnel"}) # La réponse est générée uniquement si le salarié a déclaré au RH le sport.
                    print(rep)
                    lignes.append([id_salarie,sport,rep]) # Il s'agit de récupérer les informations qui seront utiles pour le message Slack.
            else:
                print("Le salarié n'a pas déclaré ce sport.")
        else:
            print("Salarié inconnu")
                
        print(lignes)  

    consumer.commit()
        
except Exception as e:
    print(f"Error occurred while consuming messages: {e}")
except KeyboardInterrupt:
    print(lignes)
    print("Arrêt du consumer")
finally:
    consumer.close()

