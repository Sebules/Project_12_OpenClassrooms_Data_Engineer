import pandas as pd
import os
import json
import time
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from confluent_kafka import Consumer
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from functions.llm_message_slack import prompt_llm, llm_ollama_model
from functions.formatage_texte import formater_donnees
from functions.message_slack import send_message_slack
from sqlalchemy import create_engine, text
from functions.load_data_postgres import load_data_psql

# Chargement des variables environnement
load_dotenv()

# Configuration de la connexion à PostgreSQL
PGDATABASE = os.environ["POSTGRES_DB"]
PGUSER = os.environ["POSTGRES_USER"]
PGPASSWORD = os.environ["POSTGRES_PASSWORD"]
PGHOST = os.environ["POSTGRES_HOST"]
PGPORT = os.environ["POSTGRES_PORT"]

# Format: postgresql+driver://username:password@host:port/database_name
url_postgres = f"postgresql://{PGUSER}:{PGPASSWORD}@{PGHOST}:{PGPORT}/{PGDATABASE}"

# Connexion à PostgreSQL
try:
    engine = create_engine(url_postgres)
    print("Connexion PostgreSQL réussie!")
except Exception as e:
    print("Pas de connexion PostgreSQL, vérifier les éléments de configuration")
    print("Erreur:", e)

# sert à déclencher des envois de notifications individuelles sur l'identifiant Slack des salariés complétés.
ID_SLACK_STATUS = os.getenv("ID_SLACK_STATUS", "FALSE")

# Lecture de la base de données pour récupérer les données RH et sportives nécessaires
def charger_donnees_references():    
    with engine.connect() as conn:
        df_hr = pd.read_sql(text("""
        SELECT 
        a."ID salarié"::VARCHAR AS id_salarie,
        b."ID strava"::VARCHAR AS id_strava,
        a."Nom" AS nom,
        a."Prénom" AS prenom
        FROM raw.hr_data a
        JOIN analytics.id_salarie_id_strava b ON a."ID salarié"::VARCHAR = b."ID salarié"::VARCHAR """), conn)
    
        if ID_SLACK_STATUS == "TRUE":
            df_sport = pd.read_sql(text("""
        SELECT 
        a."ID salarié"::VARCHAR AS id_salarie,
        LOWER(unaccent(a."Pratique d'un sport"::VARCHAR)) AS sport_declare,
        b.sport_type_strava,
        a."ID Slack" AS id_slack
        FROM raw.sportive_data a
        JOIN analytics.sport_types_strava b ON LOWER(unaccent(b."libelle_francais"::VARCHAR)) = LOWER(unaccent(a."Pratique d'un sport"::VARCHAR))"""), conn)
        else: 
            df_sport = pd.read_sql(text("""
            SELECT 
            a."ID salarié"::VARCHAR AS id_salarie,
            LOWER(unaccent(a."Pratique d'un sport"::VARCHAR)) AS sport_declare,
            b.sport_type_strava
            FROM raw.sportive_data a
            JOIN analytics.sport_types_strava b ON LOWER(unaccent(b."libelle_francais"::VARCHAR)) = LOWER(unaccent(a."Pratique d'un sport"::VARCHAR))
            """), conn)

        
    
    df_hr.info()
    print(df_hr.head())
    df_sport.info()
    print(df_sport.head())

    return df_hr, df_sport


# Création du consumer
# https://docs.confluent.io/platform/current/clients/confluent-kafka-python/html/index.html#pyclient-error-consumer
# https://www.redpanda.com/blog/python-redpanda-kafka-api-tutorial
consumer = Consumer({
    "bootstrap.servers": os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:19092,localhost:29092,localhost:39092"),
    "security.protocol": "SASL_PLAINTEXT",
    "sasl.mechanism": "SCRAM-SHA-256",
    "sasl.username": os.environ["REDPANDA_USER"],
    "sasl.password": os.environ["REDPANDA_PASSWORD"],
    "group.id": "groupe_slack",
    "auto.offset.reset":"earliest",
    "error_cb": lambda err: print(f"Erreur Kafka : {err}"),
})

topic = "import_donnees_strava"
consumer.subscribe([topic])

# LLM pour la génération des messages Slack
llm = llm_ollama_model(base_url=os.getenv("OLLAMA_HOST",None),modele="qwen2.5:3b")
chaine = prompt_llm() | llm | StrOutputParser()

# Pour le rafraîchissement des données RH et sportives pendant que le consumer tourne
REFRESH_INTERVAL = 3600  # secondes
derniere_maj = 0

try:
    print(f"En attente de messages sur le topic {topic}...")
    while True:   # le service tourne en continu
        if time.time() - derniere_maj > REFRESH_INTERVAL:
            try:
                df_hr, df_sport = charger_donnees_references()
                derniere_maj = time.time()
            except Exception as e:
                print(e)
        message = consumer.poll(1.0) # on attend 1 seconde max
        
        if message is None:          # rien reçu pendant 1 seconde, on réessaie
            continue
        if message.error():          # erreur côté Kafka, on l'affiche
            print(f"Erreur : {message.error()}")
            continue
        topic_info = f"topic: {message.partition()}|{message.offset()})"
        message_info = f"key: {message.key()}, {message.value().decode('utf-8')}"
        print(f"{topic_info}, {message_info}")
    
        donnee = json.loads(message.value().decode('utf-8'))
        donnee_athlete = donnee['athlete']
        id_athlete = str(donnee_athlete['id']).strip()

        comment = donnee['description']
        print(id_athlete)
        print(donnee['sport_type'])
        
        sport = donnee['sport_type']

        
        
        if id_athlete in df_hr['id_strava'].values:
            
            id_salarie = df_hr.loc[df_hr['id_strava'] == id_athlete,'id_salarie'].iloc[0]
            # Récupération du sport déclaré
            sport_declare = df_sport.loc[df_sport['id_salarie'] == id_salarie,'sport_declare'].iloc[0]
            
            donnee_up = donnee.copy()
            donnee_up.update({"sport_declare": sport_declare})
            donnee_formatee = formater_donnees(donnee_up)
            print(donnee_formatee)

            sport_type_strava = df_sport.loc[df_sport['id_salarie'] == id_salarie,'sport_type_strava'].iloc[0]
            
            if pd.notna(sport_declare) and sport_type_strava == sport:
        
                # Récupération des informations RH
                salarie = df_hr.loc[df_hr['id_salarie'] == id_salarie,['nom', 'prenom']]
                
                if not salarie.empty:
                    nom = salarie.iloc[0]['nom']
                    prenom = salarie.iloc[0]['prenom']
                    nom_complet = f"{prenom} {nom}"  
                    rep = chaine.invoke({"data": donnee_formatee , "nom_complet": nom_complet,"commentaire": comment}) # La réponse est générée uniquement si le salarié a déclaré au RH le sport.
                    print(rep)

                    # Envoie des notifications Slack.
                    # À noter qu'il faudrait remplacer le paramètre "slack_channel" de la fonction send_message_slack par l'identifiant utilisateur Slack du salarié afin que la notification lui soit uniquement envoyée.
                    if ID_SLACK_STATUS == "TRUE":
                        id_slack_salarie = df_sport.loc[df_sport['id_salarie'] == id_salarie,'id_slack'].iloc[0]
                        send_message_slack(text_to_send=rep,slack_channel=id_slack_salarie)
                    else:
                        send_message_slack(text_to_send=rep)
                    
                    # Il s'agit de récupérer les informations pour la sauvegarde dans la base de données.
                    row = [id_salarie,sport_declare,sport,topic_info,message_info,json.dumps(donnee_formatee,ensure_ascii=False),rep]
                    # json.dumps() pour convertir le dictionnaire donnee_formatee en JSON avant envoi dans SQL
                    df = pd.DataFrame([row],columns=["id_salarie","sport_declare","sport_type","topic_info","message_info","donnee_formatee","reponse_llm"])
                    # Chargement des données dans PostgreSQL
                    load_data_psql(df,url_postgres=url_postgres,schema="raw",name_table="messages_slack",if_exists="append")

            else:
                print("Le salarié n'a pas déclaré ce sport.")
        else:
            print("Salarié inconnu")
                
     
except Exception as e:
    print(f"Error occurred while consuming messages: {e}")
except KeyboardInterrupt:
    print("Arrêt du consumer")
finally:
    consumer.close()

