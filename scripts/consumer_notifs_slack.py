import pandas as pd
import os
import json
import sys
sys.path.insert(0, ".")
from confluent_kafka import Consumer
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from functions.llm_message_slack import prompt_llm, llm_ollama_model
from functions.formatage_texte import formater_donnees

# Chargement des variables environnement
load_dotenv()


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
        donnee_formatee = formater_donnees(donnee)
        print(donnee_formatee)
        llm = llm_ollama_model("qwen2.5:3b")
        chaine = prompt_llm() | llm | StrOutputParser()
        rep = chaine.invoke({"data": donnee_formatee , "nom_complet": "non complété","commentaire": "optionnel"})
        
        print(rep)
        
        
except Exception as e:
    print(f"Error occurred while consuming messages: {e}")
except KeyboardInterrupt:
    print("Arrêt du consumer")
finally:
    consumer.close()

