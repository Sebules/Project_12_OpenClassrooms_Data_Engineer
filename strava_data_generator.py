from confluent-kafka import Producer
import json
import time


conf = {"bootstrap.servers": "localhost:19092"} # lien externe vers le broker kafka indiqué dans le fichier docker-compose.yml
producer = Producer(conf) # création d'un producteur Kafka avec la configuration spécifiée

def delivery_report(err, msg): # fonction pour signaler la livraison des messages
    if err is not None:
        print(f"Echec de l'envoi dans Redpanda: {err}") # indique l'erreur si le message n'a pas été envoyé dans Redpanda       
    else:
        print(f"Message envoyé dans Redpanda: topic={msg.topic()} partition={msg.partition()} offset={msg.offset()}") # indique le topic, la partition et l'offset du message envoyé dans Redpanda

topic = "import_donnees_strava" # nom du topic dans lequel on va envoyer les messages


