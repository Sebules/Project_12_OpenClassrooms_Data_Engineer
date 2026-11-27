import pandas as pd
import os
import json
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from functions.load_data_postgres import load_data_psql
from sqlalchemy import create_engine, text
from confluent_kafka import Consumer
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

# Connexion à PostgreSQL
try:
    engine = create_engine(url_postgres)
    print("Connexion PostgreSQL réussie!")
except Exception as e:
    print("Pas de connexion PostgreSQL, vérifier les éléments de configuration")
    print("Erreur:", e)


# Création du consumer
# https://docs.confluent.io/platform/current/clients/confluent-kafka-python/html/index.html#pyclient-error-consumer
# https://www.redpanda.com/blog/python-redpanda-kafka-api-tutorial
consumer = Consumer({
    "bootstrap.servers": os.getenv("KAFTKA_BOOTSTRAP_SERVERS","localhost:19092,localhost:29092,localhost:39092"),
    "security.protocol": "SASL_PLAINTEXT",
    "sasl.mechanism": "SCRAM-SHA-256",
    "sasl.username": os.environ["REDPANDA_USER"],
    "sasl.password": os.environ["REDPANDA_PASSWORD"],
    "group.id": "groupe_postgres",
    "auto.offset.reset":"earliest",
    "error_cb": lambda err: print(f"Erreur Kafka : {err}"),
})

topic = "import_donnees_strava"
consumer.subscribe([topic])

try:
    print(f"En attente de messages sur le topic {topic}...")
    lignes = []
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
        
        lignes.append(json.loads(message.value().decode('utf-8')))
        df = pd.DataFrame(lignes)
        df["athlete"] = df["athlete"].apply(json.dumps) # nécessaire à cause du format: "athlete": {"id": 18246,"resource_state": 1}
        load_data_psql(df,url_postgres,'raw','donnees_strava_raw',if_exists="append")
        lignes = []
        
        
except Exception as e:
    print(f"Error occurred while consuming messages: {e}")
except KeyboardInterrupt:
    print("Arrêt du consumer")
finally:
    consumer.close()

