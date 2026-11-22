import os
from dotenv import load_dotenv
import requests
from urllib.parse import quote
import json

load_dotenv()

API_KEY = os.environ["GOOGLE_MAPS_API_KEY"]

def interrogation_api_routes(origin:str,destination:str):
    """
    Cette fonction renvoie, via l'API Routes de Google Maps, la distance en mètres entre deux points et la durée du trajet en secondes.
    
    """   
    
    url = "https://routes.googleapis.com/directions/v2:computeRoutes"

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        "X-Goog-FieldMask": "routes.duration,routes.distanceMeters",
    }

    waypoints = {
        "origin": {"address": origin },
        "destination": {"address": destination},
    }
    
    response = requests.post(url, headers=headers, json=waypoints)
    response.raise_for_status()  # lève une exception si le statut HTTP est une erreur
    
    data = response.json()
    routes = data["routes"][0]
    return routes['distanceMeters'], routes['duration']


# Adaptation python du code curl: curl -H "X-Goog-Api-Key: API_KEY" \
#"https://geocode.googleapis.com/v4/geocode/address/1600+Amphitheatre+Parkway,+Mountain+View,+CA">'
# source: https://developers.google.com/maps/documentation/geocoding/get-api-key-v4?hl=fr#enable-the-api
def interrogation_api_geocoding(adresse:str):
    """
    Sert à avoir les données GPS d'une adresse

    """

    url = f"https://geocode.googleapis.com/v4/geocode/address/{quote(adresse)}"
    
    headers = {        
        "X-Goog-Api-Key": API_KEY
    }

    response = requests.get(url, headers=headers)
    data = response.json()
    results = json.dumps(data, ensure_ascii=False)
    return results
    