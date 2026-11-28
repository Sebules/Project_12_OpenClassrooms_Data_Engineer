from confluent_kafka import Producer
import json
import time
import random
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Chargement des variables environnement
load_dotenv()

conf = {
    # Liste des brokers de départ. Le client se connecte à l'un d'eux, récupère
    # la liste complète du cluster, puis choisit le bon broker pour chaque message.
    # Ce sont les ports "external" du docker-compose.yml (un par broker).
    "bootstrap.servers": os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:19092,localhost:29092,localhost:39092"),

    # Protocole de sécurité : SASL_PLAINTEXT = authentification par identifiant et mot de passe (SASL),
    # mais sans chiffrement TLS. Il correspond au docker-compose.yml, où il n'y a pas de TLS.
    # Avec TLS, il faudrait SASL_SSL.
    "security.protocol": "SASL_PLAINTEXT",

    # Mécanisme d'authentification SASL. SCRAM-SHA-256 est celui qu'utilise Redpanda
    # pour le superuser créé par RP_BOOTSTRAP_USER (le service "connect" l'utilise aussi).
    "sasl.mechanism": "SCRAM-SHA-256",

    # Nom d'utilisateur : lit la variable d'environnement REDPANDA_USER,
    # et prend "superuser" par défaut si elle n'existe pas.
    "sasl.username": os.environ["REDPANDA_USER"],

    # Mot de passe : même principe avec REDPANDA_PASSWORD.
    # La valeur par défaut est celle du docker-compose.yml (valeur de démo locale).
    "sasl.password": os.environ["REDPANDA_PASSWORD"],

    # Fonction appelée quand le producteur rencontre une erreur globale
    # (connexion perdue, authentification refusée, broker injoignable...).
    # Ici, elle affiche simplement l'erreur. Elle est déclenchée pendant poll() et flush().
    "error_cb": lambda err: print(f"Erreur Kafka : {err}"),
}
producer = Producer(conf) # création d'un producteur Kafka avec la configuration spécifiée

def delivery_report(err, msg): # fonction pour signaler la livraison des messages
    if err is not None:
        print(f"Echec de l'envoi dans Redpanda: {err}") # indique l'erreur si le message n'a pas été envoyé dans Redpanda       
    else:
        print(f"Message envoyé dans Redpanda: topic={msg.topic()} partition={msg.partition()} offset={msg.offset()}") # indique le topic, la partition et l'offset du message envoyé dans Redpanda

topic = "import_donnees_strava" # nom du topic dans lequel on va envoyer les messages


DEV = os.getenv("DEV")

if DEV == "TRUE":

    # Dictionnaire avec type de sport et intervalle de distance en m
    SPORT_TYPE_DIST_M = {
        "Tennis":[0,0],
        "Badminton":[0,0],
        "Escalade":[0,0],
        "Randonnee":[9100, 21100],
        "Triathlon":[100000, 226000],
        "Running":[21200, 42195],
        "Équitation":[4100, 9000],
        "Voile": [42300, 95000],
        "Tennis de table":[0,0],
        "Football":[0,0],
        "Natation":[200, 4000],
        "Judo":[0,0],
        "Basketball":[0,0],
        "Rugby":[0,0],
        "Boxe":[0,0]
    }
    # Dictionnaire avec la durée moyenne des sports sans distance en m
    DUREE_MOYENNE_S = {
        "Tennis": 5400,
        "Badminton": 3600,
        "Escalade": 7200,
        "Tennis de table": 3600,
        "Football": 5400,
        "Judo": 5400,
        "Basketball": 5400,
        "Rugby": 6000,
        "Boxe": 4500,
    }
    
    # Dictionnaire avec les vitesses moyennes en m/s des sports
    VITESSE_MOYENNE_MS = {
        "Natation": 1.0,
        "Équitation": 2.0,
        "Randonnee": 1.1,
        "Running": 2.8,
        "Voile": 2.5,
        "Triathlon": 4.8,
    }

    # Dictionnaire avec des exemples de commentaires de sportifs
    SPORT_COMMENTS = {
        "Tennis": [
            "Super match, de belles sensations !",
            "Bon entraînement, encore du travail à faire.",
            "Match intense, ça fait du bien !"
        ],
        "Badminton": [
            "Belle session, des échanges incroyables !",
            "Bon cardio aujourd'hui !",
            "Quelques beaux smashs, ça progresse !"
        ],
        "Escalade": [
            "Un nouveau niveau passé, trop content !",
            "Belle session, les bras ont bien travaillé !",
            "Enfin réussi cette voie !"
        ],
        "Randonnee": [
            "Magnifique randonnée, les paysages étaient incroyables !",
            "Une belle sortie pour prendre l'air.",
            "Des kilomètres et du dénivelé, ça fait du bien !"
        ],
        "Triathlon": [
            "Grosse séance, les trois disciplines au rendez-vous !",
            "Enchaînement difficile mais très satisfait !",
            "Une belle étape dans la préparation !"
        ],
        "Running": [
            "Bonne sortie, de bonnes sensations !",
            "Un peu dur au début, mais fier d'être allé au bout !",
            "Petit run pour se vider la tête !"
        ],
        "Équitation": [
            "Super séance, une belle complicité aujourd'hui !",
            "Beaucoup de progrès, très content du travail !",
            "Une magnifique balade à cheval !"
        ],
        "Voile": [
            "Super navigation, les conditions étaient parfaites !",
            "Belle sortie en mer aujourd'hui !",
            "Du vent, des vagues et de bonnes sensations !"
        ],
        "Tennis de table": [
            "Belle séance, des échanges bien disputés !",
            "Un bon entraînement, ça progresse !",
            "Match intense, vivement la revanche !"
        ],
        "Football": [
            "Belle victoire en équipe !",
            "Gros match, on n'a rien lâché !",
            "Bonne séance, ça fait du bien de retrouver le terrain !"
        ],
        "Natation": [
            "Bonne séance, de belles sensations dans l'eau !",
            "Quelques longueurs de plus au compteur !",
            "Dur mais efficace, très satisfait !"
        ],
        "Judo": [
            "Super entraînement, beaucoup de travail au sol !",
            "Des combats intenses aujourd'hui !",
            "Toujours autant de plaisir sur le tatami !"
        ],
        "Basketball": [
            "Belle session, quelques beaux shoots !",
            "Gros match, on s'est bien battus !",
            "Bon entraînement collectif aujourd'hui !"
        ],
        "Rugby": [
            "Grosse séance, ça a bien tapé !",
            "Fier de l'équipe, on n'a rien lâché !",
            "Un bon match avec beaucoup d'engagement !"
        ],
        "Boxe": [
            "Bonne séance, les poings ont chauffé !",
            "Gros travail au sac aujourd'hui !",
            "Un entraînement intense, ça fait du bien !"
        ]
    }


    # https://developers.strava.com/docs/reference/#api-models-SportType
    # Valeurs possibles pour le champ sport_type
    # AlpineSki, BackcountrySki, Badminton, Basketball, Canoeing, Cricket, Crossfit, Dance, EBikeRide, Elliptical, EMountainBikeRide, Golf, GravelRide, Handcycle, HighIntensityIntervalTraining, Hike, IceSkate, InlineSkate, Kayaking, Kitesurf, MountainBikeRide, NordicSki, Padel, PhysicalTherapy, Pickleball, Pilates, Racquetball, Ride, RockClimbing, RollerSki, Rowing, Run, Sail, Skateboard, Snowboard, Snowshoe, Soccer, Squash, StairStepper, StandUpPaddling, Surfing, Swim, TableTennis, Tennis, TrailRun, Velomobile, VirtualRide, VirtualRow, VirtualRun, Volleyball, Walk, WeightTraining, Wheelchair, Windsurf, Workout, Yoga
    # Tous les sports qui n'ont pas d'équivalent arrivent en Workout
    STRAVA_SPORT_TYPE = {
        "Tennis":"Tennis",
        "Badminton":"Badminton",
        "Escalade":"RockClimbing",
        "Randonnee":"Hike",
        "Triathlon":"Workout",
        "Running":"Run",
        "Équitation":"Workout",
        "Voile": "Sail",
        "Tennis de table":"TableTennis",
        "Football":"Soccer",
        "Natation":"Swim",
        "Judo":"Workout",
        "Basketball":"Basketball",
        "Rugby":"Workout",
        "Boxe":"Workout",    
    }
    
    # le champ name est complété par le salarié dans Strava et correspond à l'ID salarié
    
    SALARIE_ID = [
        59019, 19841, 56482, 21886, 81001, 17757, 17036, 36913, 79006, 62296,
        90284, 83440, 18246, 33386, 19773, 70643, 25701, 99514, 43124, 56632,
        28160, 15493, 84233, 17997, 48589, 76341, 89943, 46253, 17376, 22426,
        34413, 44472, 97309, 39874, 92736, 43015, 71502, 16872, 76771, 50408,
        49804, 20083, 37866, 71190, 57202, 27620, 36981, 89328, 50309, 32690,
        43861, 17027, 99401, 86847, 58045, 53673, 13064, 18918, 51328, 86633,
        29200, 43542, 64886, 45140, 44927, 79837, 76903, 30351, 20697, 37830,
        34678, 54625, 70575, 66882, 35719, 28529, 60358, 50504, 56530, 45221,
        86948, 34899, 36827, 66425, 77789, 46158, 34382, 60141, 68454, 45725,
        67121, 76076, 60437, 33872, 23842, 66386, 75791, 55153, 91916, 50316,
        49419, 30945, 29793, 41293, 96902, 42472, 69938, 70933, 46903, 93699,
        78962, 90813, 31222, 12497, 90207, 48260, 46304, 73367, 42328, 59804,
        84603, 57589, 92368, 20157, 49571, 41377, 22092, 20377, 29456, 88193,
        60948, 92440, 86486, 56263, 59040, 29450, 74171, 31453, 53944, 27483,
        48154, 79919, 71657, 34922, 42234, 96558, 86692, 50866, 35731, 51866,
        19260, 82858, 50955, 43965, 42960, 13780, 18941, 81676, 27069, 30256,
        94680,
    ]

    
    
    # Pour figer les données aléatoires
    #random.seed(42)
    
    # Liste des sports tirée du dictionnaire
    sports = list(SPORT_TYPE_DIST_M.keys())

    def generation_activites(nb,debut,fin):     
        
        # Base d'identifiant propre à ce lancement : timestamp en millisecondes × 1000
        base_id = int(time.time() * 1000) * 1000
        
        for i in range(1,nb+1):
            id_activite = base_id+i
            id_salarie = random.choice(SALARIE_ID)
            id_athlete = id_salarie + 100000000
            sport = random.choice(sports)
            distance = random.randint(*SPORT_TYPE_DIST_M[sport])
            
            if sport in DUREE_MOYENNE_S:
                temps_ecoule = int(DUREE_MOYENNE_S[sport])
            else:
                temps_ecoule = int(distance/VITESSE_MOYENNE_MS[sport])
                
            # Génération de la date de début
            jour = debut + timedelta(days=random.randint(0, (fin - debut).days - 1))
            heure = random.randint(5,23)
            minute = random.randint(0,59)
            seconde = random.randint(0,59)
            date = jour.replace(hour=heure, minute=minute, second=seconde)
            date_format = date.strftime("%Y-%m-%dT%H:%M:%SZ") # Strava met aussi un Z ici
    
            
            # Création du message
            # Avec l'API Strava les données sont récupérées via le champ (getLoggedInAthleteActivities) https://developers.strava.com/docs/reference/#api-Activities-getLoggedInAthleteActivities. Les données ici sont volontairement réduites aux données utiles pour le projet.
            data = [{
                
                "athlete" : {"id" : id_athlete,"resource_state" : 1}, # Ici pour simplifier, id de l'athlete est égale à l'id_salarie mais dans la vraie vie, le salarie devra donner son id athlete à l'entreprise qui l'inclura dans sa base de données.
                "name": sport,  # name est un champ libre dans Strava; ici utile pour les sports qui sont inconnus de Strava et qui auront un sport_type égale à Workout.
                "elapsed_time": temps_ecoule,
                "distance": distance,
                "sport_type": STRAVA_SPORT_TYPE[sport],
                "id":id_activite,
                "start_date": date_format,
                            
            }]
    
            #Avec l'API Strava, le champ description se récupère via (getActivityById) https://developers.strava.com/docs/reference/#api-Activities-getActivityById
    
            comment = random.choice([None] + SPORT_COMMENTS[sport])
            
            comments = {
                "id": id_activite,
                "description": comment,  # champ libre pour permettre au sportif de faire ses commentaires.
            }
            
            
            merged_data = data[0].copy()
            merged_data.update(comments)
            # print(merged_data)
            
            producer.produce(
                topic=topic, # topic dans lequel on va envoyer le message
                key=str(id_activite)+"-"+time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()), # clé du message (ici l'id du ticket et l'id du client et la date et l'heure de la demande)
                value=json.dumps(merged_data).encode('utf-8'), # valeur du message (ici data en format JSON) et encodé en UTF-8
                callback=delivery_report # fonction de rappel pour signaler la livraison du message
            )
            producer.poll(0) # permet de traiter les messages en attente dans le buffer du producteur sinon, les messages ne seront pas envoyés tant que le buffer n'est pas plein
            #time.sleep(1) # pause d'une seconde entre chaque envoi de message sinon, les messages seront envoyés trop rapidement et le producteur risque de saturer le buffer et de perdre des messages
            
        restants = producer.flush(15) # permet de vider le buffer du producteur et d'attendre que tous les messages en attente soient envoyés avant de quitter le programme
        if restants > 0:
            print(f"{restants} messages non livrés")

    # 1) Historique sur un an 
    # Période temporelle de génération des données               
    aujourdhui = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    debut = aujourdhui - timedelta(days=365)
    
    generation_activites(nb=10000, debut=debut, fin=aujourdhui)

    # 2) Flux quotidien : le programme reste actif et génère des données chaque jour
    NB_PAR_JOUR = 100   # nombre d'activités générées par jour, à ajuster

    while True:
        aujourdhui = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        generation_activites(NB_PAR_JOUR, aujourdhui, aujourdhui + timedelta(days=1))
        print("Données du jour envoyées, prochaine génération dans 24h")
        time.sleep(24 * 3600)   # attend 24h avant le prochain envoi
else:
    print("Lancement du chargement de données depuis l'API Strava")
    