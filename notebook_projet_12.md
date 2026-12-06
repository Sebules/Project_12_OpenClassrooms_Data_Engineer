# Créez et automatisez une architecture de données

Vous êtes data engineer chez Sport Data Solution qui est une start-up fondée par 2 sportifs :

Alexandre : Leader du groupe de vélo de route “les semis croustillants” et cofondateur de l’entreprise.

Juliette : Marathonienne convaincue et cofondatrice de l’entreprise.

L’activité de l’entreprise se concentre sur le développement de solutions de monitoring et d’analyse de performance, pour des sportifs amateurs et semi-professionnels.

 

Juliette, la cofondatrice de l’entreprise, est fermement convaincue que l’adoption d’un mode de vie actif et sain est un atout non seulement pour la performance individuelle mais aussi pour la dynamique collective au sein de l’entreprise. 

 

Elle souhaite ainsi intégrer davantage l’aspect sportif dans la culture d'entreprise, en incitant tous les employés à pratiquer une activité physique régulière. 

 

Dans cette optique, elle envisage de mettre en place un système d’avantages et de récompenses pour les salariés qui s'engagent dans des pratiques sportives régulières. L’objectif est de créer un environnement de travail qui valorise l’équilibre entre performance professionnelle et bien-être personnel, tout en renforçant l’esprit d’équipe et la santé de chacun.

 

Étant vous aussi un grand fan de sport, vous vous êtes proposé pour mener à bien cette mission. Vous êtes maintenant en charge du POC du projet avec la mise en place du pipeline de bout en bout : création, extraction, transformation, chargement, tests de qualité et monitoring continu.

 

Vous recevez un e-mail de Juliette, qui cadre la mission :

 

De : Juliette

À :  Moi 

Objet : Avantages sportifs

Bonjour !

 

J’espère que tu vas bien ! Comme discuté tout à l’heure, après avoir mis en place un système de récompense pour les employés qui prennent des actions concrètes pour l'environnement, nous souhaitons maintenant récompenser les sportifs et encourager la pratique du sport par tous. Je souhaite proposer à l’ensemble des collaborateurs des avantages s'ils ont une pratique du sport régulière. Je t’ai ajouté les fichiers en pièces jointes. 

Pour cela, je souhaite qu’on lance un POC de la solution avant de l’annoncer.

 

Ce POC vise à : 

* Tester la faisabilité de la solution

* Comprendre quelles données nous allons recueillir chez les salariés

* Calculer l’impact financier pour l’entreprise de ces avantages supplémentaires. 

 

Dans un premier temps, j’ai pensé a 2 avantages possibles : 

* Une prime : Chaque salarié venant au bureau en faisant du sport (vélo, trottinette, course à pied, marche, etc.) bénéficiera d’une prime de 5% sur son salaire annuel brut. 

* 5 journées “bien-être” par an : Tous les salariés qui ont une activité physique soutenue à côté de leur travail peuvent prétendre à 5 jours de “bien-être” pour la pratique de leur sport et améliorer leur récupération. 

 

Nous souhaitons que chaque activité physique crée automatiquement une publication dans le channel slack associé pour favoriser l’émulation entre les salariés.

 

Pour les deux options ci-dessus, les salariés doivent remplir certaines conditions détaillées dans la note de cadrage également en pièce jointe. 

 

Pour la partie technique, tu es libre d’utiliser les outils que tu préfères, l’essentiel c’est que l’ensemble du projet soit robuste, sécurisé et fonctionnel. 

 

Concernant la restitution du projet, pourras-tu : 

* présenter à l’aide d’un support, l’ensemble de ta solution (architecture, pipeline des données, monitoring, etc.) en justifiant tes choix ? 

* réaliser une démonstration live de ta solution. 

* présenter un rapport PowerBI avec les principaux indicateurs. Pense à permettre de relancer l’historique des indicateurs si jamais une source est modifiée (nous ne sommes pas à l’abri d’une modification du taux ou des données entrantes).

 

N’hésite pas à me tenir au courant de ton avancement ou à me poser des questions si tu bloques sur certains points. 

 

Merci et bon courage !

 

Juliette

Co-Fondatrice – Sport Data Solution

Ps : Comme d’habitude, si tu vois des choses pertinentes à ajouter tu es également libre de le faire.

Données RH
Données sportives

Note de cadrage

## 1. Résumé de la note de cadrage



**Objectif du POC**

Il s’agit de tester la faisabilité technique de la solution, de déterminer quelles données collecter pour évaluer l’activité physique des salariés, et de chiffrer l’impact financier des avantages proposés pour l’entreprise.

**Avantages envisagés**

Deux avantages sont prévus :

* Une prime sportive de 5 % du salaire annuel brut pour les salariés qui viennent au travail de façon sportive (vélo, trottinette, course, marche…) la majorité du temps. L’information est déclarative et se trouve dans le fichier RH.
* 5 journées bien-être pour les salariés ayant au moins 15 activités physiques dans l’année en dehors du travail. Les activités seront d’abord déclarées dans un Google Doc, puis récupérées via une application comme Strava.

Les paramètres (seuils, montants) pourront évoluer au fil du projet.

**Périmètre technique**

Le POC couvre six chantiers :

* une base de données sécurisée ;
* la génération de données de type Strava, pour alimenter des messages Slack ;
* des tests de qualité des données (Great Expectations ou Soda), par exemple distances non négatives et dates valides ;
* un pipeline ETL ;
* un outil de monitoring (volumétrie, état d’exécution) ;
* une restitution dans PowerBI (coût, jours supplémentaires, pratique sportive).

**Contraintes:** Le choix des technologies est libre. Les données RH étant sensibles, leur intégrité et leur protection sont exigées. Le code doit être livré sur un dépôt GitHub avec un ReadMe détaillé.

**Points spécifiques au POC**

* Contrôle des déclarations de trajet. Il faut calculer, avec l’API Google Maps, la distance entre le domicile de chaque salarié et l’entreprise (Lattes, 34970), puis la comparer à des plafonds : 15 km maximum pour la marche et la course, 25 km pour le vélo, la trottinette et les autres modes. Les incohérences, comme un salarié qui dit marcher mais habite à 50 km, doivent être signalées.
* Simulation de données sportives. Il faut générer plusieurs milliers de lignes couvrant les 12 derniers mois, cohérentes avec les fichiers RH, et les stocker en base pour pouvoir injecter des données « live ». Chaque enregistrement comprend l’ID, l’ID salarié, la date de début, le type d’activité, la distance en mètres (vide si non pertinente, comme pour l’escalade), la date de fin et un commentaire.
* Messages Slack. Chaque activité déclenche un message d’encouragement personnalisé, par exemple : « Bravo Juliette Mendes ! Tu viens de courir 10,8 km en 46 min ! »

**Architecture proposée (à titre d’exemple)**

Un générateur Python alimente une base PostgreSQL. Debezium capte les changements et les publie dans un topic Redpanda. Ce topic est lu par un script Python, qui envoie les messages sur Slack, et par Spark, qui écrit dans Delta Lake. Un second traitement Spark enrichit les données avec les référentiels entreprise et sportif, puis les stocke de nouveau dans Delta Lake avant leur restitution dans Power BI.

## 2. Choix des technologies

### 2.1 Redpanda
Redpanda est le bus d’événements du POC. Il reçoit en temps réel les activités sportives, simulées aujourd’hui et issues de Strava demain. 

Il les distribue à deux consommateurs indépendants : l’un envoie les messages sur Slack, l’autre les enregistre dans PostgreSQL. 

Redpanda est compatible avec l’API Kafka : les applications et les outils de l’écosystème Kafka fonctionnent sans changement de code, ce qui permet d’utiliser le client Python standard (`confluent-kafka`) et de migrer plus tard vers Kafka ou un service managé sans réécriture. 

Il se déploie sous forme d’un binaire unique, et tourne dans un conteneur ou sur un poste de développement. Le POC reste donc léger et reproductible avec Docker depuis GitHub.

Redpanda Console et les métriques Prometheus intégrées permettent de surveiller la volumétrie des topics et le retard des consommateurs, ce qui répond à l’exigence de monitoring de la note de cadrage. 

La réplication de Redpanda repose sur Raft, qui vise à éviter toute perte de données. 

Le chiffrement TLS, l’authentification et les ACL, compatibles Kafka, sont configurés dans le déploiement du POC. Les volumes étant modestes, ce choix repose sur la simplicité d’installation et la compatibilité, pas sur la performance brute.

Source : https://www.redpanda.com/data-streaming/platform-capabilities

### 2.2. PostgreSQL pour une base de données sécurisée
PostgreSQL est la base de données retenue pour ce POC.

C’est un système open source, gratuit et éprouvé, largement suffisant pour les volumes du POC (quelques milliers de lignes). 

Il offre les mécanismes de sécurité attendus pour des données RH sensibles : chiffrement des connexions (SSL/TLS), authentification SCRAM, rôles et droits par schéma, journalisation des accès. 

Il se connecte à Redpanda via Kafka et à Power BI, et se déploie avec Docker, ce qui rend le projet reproductible depuis GitHub. 

### 2.3 DBT pour les transformations
Les transformations du POC (contrôle des déclarations de trajet, éligibilité à la prime sportive et aux journées bien-être, calcul du coût pour l’entreprise) sont des règles métier exprimables en SQL, appliquées à quelques milliers de lignes dans PostgreSQL. 

dbt les exécute directement dans la base, sans déplacer les données ni déployer de cluster. Il apporte nativement des tests de données, une documentation et un graphe de dépendances générés automatiquement, ainsi que des seeds pour paramétrer les seuils (5 %, 15 activités, 5 jours, plafonds de distance), qui doivent pouvoir évoluer sans modifier le code. 

Le projet est versionné sur GitHub et lisible par des profils non spécialistes de Spark. Spark, conçu pour le calcul distribué sur de gros volumes, ajouterait une infrastructure lourde sans bénéfice à cette échelle. En cas de montée en charge, les modèles dbt restent réutilisables grâce à l’adaptateur dbt-spark.

### 2.4 Kestra pour le workflow

Kestra orchestre le pipeline du POC : il enchaîne le contrôle qualité (Soda) et les transformations (dbt), planifie les exécutions et alerte en cas d’échec. 

Les workflows s’écrivent en YAML : ils sont versionnés dans le dépôt GitHub avec le reste du code, sans DAG Python à écrire. Les tâches de commandes et de scripts, comme dbt, s’exécutent par défaut dans un conteneur Docker, avec une image adaptée à chaque outil, ce qui isole les dépendances de chaque brique du pipeline.

Kestra se déploie avec Docker Compose, comme le reste de l’infrastructure du POC. Son plugin Kafka permet de publier des messages, d’en lire et de déclencher des workflows à partir d’un topic. Redpanda étant compatible avec l’API Kafka, il s’y connecte sans adaptation.

Côté suivi, Kestra propose un historique des exécutions, une gestion des erreurs avec relances automatiques et des métriques exploitables par Prometheus.

Les alertes peuvent partir par e-mail grâce au plugin SMTP dédié, ou sur Slack. 

La gestion fine des accès (rôles, SSO, comptes de service) est réservée aux éditions Enterprise et Cloud. Elle n’est pas utilisée dans ce POC : l’accès à Kestra est limité à un seul compte administrateur, protégé par identifiant et mot de passe.

source: https://kestra.io/docs/enterprise/auth


## 3. Dictionnaire des données

Les **données RH** contiennent les informations suivantes:

| Code | Signification | Type | Nature | Règle de gestion|
|---|---|---|---|---|
|ID salarié|Identifiant du salarié|Varchar|élémentaire|Ne doit pas être nul|
|Nom|Nom de famille du salarié|Varchar|élémentaire|Ne doit pas être nul.|
|Prénom| Prénom du salarié|Varchar|élémentaire|Ne doit pas être nul.|
|Date de naissance|Date de naissance du salarié|Date|élémentaire|non nul. Donnée confidentielle|
|BU|Business Unit. Service auquel appartient le salarié|Varchar|élémentaire|Ne doit pas être nul|
|Date d'embauche|Date d'embauche du salarié|Date|élémentaire|A garder, peut servir si calcul du nombre de jours de congés en fonction de l'ancienneté|
|Salaire brut|Salaire brut du salarié|Float|élémentaire|Donnée confidentielle. Non nul. Nécessaire pour le calcul de la prime|
|Type de contrat|Type du contrat du salarié (CDD, CDI...)|Varchar|élémentaire|Non nul. pas confidentiel. A garder pour une évolution possible des critères|
|Nombre de jours de CP|Nombre de jours de congé du salarié|Integer|élémentaire|peut être nul (ex: en cas de début de contrat). A garder.|
|Adresse du domicile|Adresse domicile du salarié|Varchar|élémentaire|Non nul, Donnée confidentielle. L'adresse n'est utile que pour valider la déclaration du mode de transport du salarié pour venir au travail. Accès limité.|
|Moyen de déplacement|Moyen de déplacement du salarié pour venir travailler|Varchar|élémentaire|Non nul car utile pour le calcul de la prime.|

Les données RH contiennent des données confidentielles qu'il est indispensable de protéger.

Les **données sportives** contiennent les informations suivantes:

| Code | Signification | Type | Nature | Règle de gestion|
|---|---|---|---|---|
|ID salarié|Identifiant du salarié|Varchar|élémentaire|Ne doit pas être nul|
|Pratique d'un sport|Sport déclaré par le salarié|Varchar|élémentaire|Déclaratif. Peut être nul|

## 4. Architecture du POC

![Architecture du POC](screenshots\Architecture_du_POC.drawio.png)


## 5. Préparation de l'environnement de travail

### 5.1 Environnement virtuel

Il s'agit de créer l'environnement virtuel du projet `venv_projet`.

```
(base) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12>python -m venv venv_projet

(base) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12>conda deactivate

C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12>venv_projet\Scripts\activate

(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12>

```
### 5.2 Configuration de Redpanda

Avoir Docker installé. L'installation de Redpanda se fait avec Docker via la commande suivante récupérée sur le site de Redpanda (https://docs.redpanda.com/streaming/current/get-started/quick-start/):
```
mkdir redpanda-quickstart && cd redpanda-quickstart && curl -sSL https://docs.redpanda.com/redpanda-quickstart.tar.gz | tar xzf - && cd docker-compose && docker compose up -d

```
Une fois l'installation réalisée, lancer Redpanda via  le navigateur internet `http://localhost:8080/`

La page de login s'affiche et se complète ainsi:

Username: superuser

Password: secretpassword

Garder le SASL mechanism à SCRAM-SHA-256. 

Une fois dans le terminal, pour des raisons de sécurité, créer des comptes utilisateurs. 

### 5.3 Création des topics dans Redpanda

Il s'agit de créer le topic `import_donnees_strava`.

### 5.4.Installation de la base de données PostgreSQL

Afin d'installer dans l'environnement de travail PostgreSQL, j'utilise Docker et lance avec la commande `docker compose --build -d` l'exécution du compose.yml ci-dessous:

```
services:

  postgres:
    image: postgres:18
    container_name: postgres_projet12
    restart: unless-stopped
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}

    ports:
      - "5435:5432" # en local, le port 5432 est déjà utilisé par PostgreSQL
    volumes:
      - "./postgres_data:/var/lib/postgresql:rw"

  pgadmin:
     image: dpage/pgadmin4
     container_name: pgadmin_projet12
     restart: unless-stopped
     environment:
       - PGADMIN_DEFAULT_EMAIL=admin@admin.com
       - PGADMIN_DEFAULT_PASSWORD=root
     ports:
       - "8081:80" # en local, le port 8080 est déjà utilisé par Redpanda
```
**Accéder à PgAdmin 4**

Dans le navigateur :

http://localhost:8081

Identifiants pgAdmin :
- Email : admin@admin.com
- Password : root
  
Puis, dans Register Server :
- General → Name : postgreSQL Projet 12
- Connection → Host : postgres
- Port : 5432
- Maintenance database : postgres
- Username : postgres
- Password : le mot de passe PostgreSQL qui est dans le fichier .env.

### 5.5. Installation de Kestra

Télécharger le docker-compose.yml nécessaire pour l'installation en tapant la commande suivante dans l'invite de commande:
```
curl -o docker-compose.yml https://raw.githubusercontent.com/kestra-io/kestra/refs/heads/develop/docker-compose.yml

```
Il faut modifier le docker-compose pour que Kestra puisse dépendre des autres conteneurs créés.

Récupérer le réseau du conteneur postgres_projet12 avec la commande suivante:
```
docker inspect postgres_projet12

```
Chercher `"NetworkMode": "projet_12_default"`

Dans pdAdmin 4 dans l'outil Query Tool de la database postgres, taper:
```
CREATE USER kestra WITH PASSWORD 'k3str4';

CREATE DATABASE kestra OWNER kestra;
```
Modifier le docker-compose.yml ainsi:

```
volumes:

  kestra-data:
    driver: local

networks:
  postgres-network:
    external: true
    name: projet_12_default  # À remplacer par le réseau trouvé avec docker inspect

services:
  kestra:
    image: kestra/kestra:latest
    pull_policy: always
    restart: unless-stopped
    # Kestra, by default, has a termination grace period of 5m. We need to wait a little more to be sure no active tasks are running.
    stop_grace_period: 6m
    # Note that this setup with a root user is intended for development purpose.
    # Our base image runs without root, but the Docker Compose implementation needs root to access the Docker socket
    user: "root"
    command: server standalone
    volumes:
      - kestra-data:/app/storage
      - /var/run/docker.sock:/var/run/docker.sock
      - /tmp/kestra-wd:/tmp/kestra-wd
    environment:
      KESTRA_CONFIGURATION: |
        datasources:
          postgres:
            url: jdbc:postgresql://postgres:5432/kestra
            driverClassName: org.postgresql.Driver
            username: kestra
            password: k3str4
        kestra:
          # server:
          #   basic-auth:
          #     username: admin@kestra.io # it must be a valid email address
          #     password: Admin1234! # it must be at least 8 characters long with uppercase letter and a number
          repository:
            type: postgres
          storage:
            type: local
            local:
              base-path: "/app/storage"
          queue:
            type: postgres
          tasks:
            tmp-dir:
              path: /tmp/kestra-wd/tmp
          url: http://localhost:8090/
    ports:
      - "8090:8080" #Le port en local 8080 est déjà occupé par redpanda
      # The following is the management port, not exposed by default.
      # Note that exposing the management port is intended for development purpose as this port is un-authenticated by default
      # and expose sensitive information and actions.
      # - "8081:8081" 
    networks:
      - postgres-network
```
Lancer Kestra en tapant l'url http://localhost:8090/. La page d'accueil invite à compléter les identifiants admin user.

### 5.6. Configuration de Slack

Afin de configurer Slack, se rendre sur le site de l'API https://api.slack.com/apps 

Créer un espace Slack qui sert à recueillir des notifications.

![espace_slack.png](screenshots\espace_slack.png)

Retourner sur le site de l'API et créer une App

![creation_app_slack.png](screenshots\creation_app_slack.png)

Choisir de créer une app from scratch

![creation_newapp_slack.png](screenshots\creation_newapp_slack.png)

Choisir un nom pour l'app et sélectionner l'espace déjà créé

![nom_app_slack.png](screenshots\nom_app_slack.png)


Ajout des bot scopes:

![bot_scope_app_slack.png](screenshots\bot_scope_app_slack.png)

Vérifier la configuration:

![verif_bot_scope_app_slack.png](screenshots\verif_bot_scope_app_slack.png)

Cliquer sur create and install.

Autoriser l'accès à l'app à l'espace créé.
![autorisation_acces_espace.png](screenshots\autorisation_acces_espace.png)

Télécharger les fichiers de l'app et sauvegarder les token dans le .env. 

![app_files_credentials_slack.png](screenshots\app_files_credentials_slack.png)

Se rendre dans l'espace Slack et vérifier que l'appli existe bien, elle doit apparaître dans le bandeau à gauche.

![appli_dans_espace_slack.png](screenshots\appli_dans_espace_slack.png)

Dans Slack, cliquez sur le canal dans lequel l'application enverra des messages, allez dans les informations du canal et récupérer son identifiant et placez le dans le fichier .env.

Inviter l'application à rejoindre le canal en tapant /invite @<NOM_APPLICATION>

![invitation_appli_sport_slack.png](screenshots\invitation_appli_sport_slack.png)

Slackbot indique de l'opération a bien eu lieu.

![appli_dans_canal_slack.png](screenshots\appli_dans_canal_slack.png)

Tester l'envoi de message dans le canal par l'application avec la commande suivante:
```
(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12> curl.exe -X POST -H "Authorization: Bearer xoxb-LE_TOKEN" --data-urlencode "channel=CANAL_NUMERO" --data-urlencode "text=Test depuis curl" https://slack.com/api/chat.postMessage

{"ok":true,"channel":"C0CHYRRJKDF","ts":"1794925625.604149","message":{"user":"U0CJRHTC0BA","type":"message","ts":"1794925625.604149","bot_id":"B0CHV7T99GW","app_id":"A0CJRHJQ4UQ","text":"Test depuis curl","team":"T0CJRAJ9W9W","bot_profile":{"id":"B0CHV7T99GW","deleted":false,"name":"sport agent","updated":1794924869,"app_id":"A0CJRHJQ4UQ","user_id":"U0CJRHTC0BA","icons":{"image_36":"https:\/\/a.slack-edge.com\/80588\/img\/plugins\/app\/bot_36.png","image_48":"https:\/\/a.slack-edge.com\/80588\/img\/plugins\/app\/bot_48.png","image_72":"https:\/\/a.slack-edge.com\/80588\/img\/plugins\/app\/service_72.png"},"team_id":"T0CJRAJ9W9W"},"blocks":[{"type":"rich_text","block_id":"hDXhV","elements":[{"type":"rich_text_section","elements":[{"type":"text","text":"Test depuis curl"}]}]}]}}

```
Le message a bien été envoyé. On le retrouve dans l'interface Slack:

![test_envoi_message_slack.png](screenshots\test_envoi_message_slack.png)

Il devient alors possible d'utiliser cette application pour envoyer des messages dans le canal Slack. Cette application sera utilisée dans le flow Kestra pour l'envoi des notifications.

### 5.7 Installation d'Ollama

Il s'agit de créer un conteneur Docker contenant Ollama et le modèle de LLM qui servira à générer des notifications Slack. Le conteneur doit être accessible à Kestra, du coup, il doit être sur le même network.

Voici le docker-compose.yml utilisé pour créer le conteneur:

```
 
 volumes:
  ollama_projet_12: null

 networks:
  redpanda-network:
    external: true
    name: redpanda-quickstart-multi-broker_redpanda_network 
    # correspond au réseau du conteneur redpanda. Ce réseau doit être le même que celui indiqué dans le flow Kestra. 
    # Le flow Kestra doit être configuré pour se connecter à ce réseau afin de communiquer avec le conteneur Ollama.

 services:

  ollama_projet_12:
    image: ollama/ollama:latest
    container_name: ollama_projet_12
    restart: unless-stopped # redémarre le conteneur s'il est arrêté.
    networks:
      -  redpanda-network
    volumes:
      - ollama_projet_12:/root/.ollama      # conserve les modèles entre redémarrages    
    ports:
      - "11434:11434"  # expose le port 11434 pour accéder à l'API Ollama depuis l'extérieur du conteneur
    healthcheck:
      test: ["CMD", "ollama", "list"]
      interval: 10s
      timeout: 10s
      retries: 10

  # Télécharge le modèle une fois, puis s'arrête
  ollama-pull:
    image: ollama/ollama:latest
    container_name: ollama_pull_qwen2_5_3b
    networks:
      - redpanda-network 
    environment:
      OLLAMA_HOST: http://ollama_projet_12:11434        # correspond à l'adresse du conteneur ollama. Le port 11434 est celui par défaut pour le serveur Ollama.
    entrypoint: ["ollama", "pull", "qwen2.5:3b"]
    depends_on:
      ollama_projet_12:
        condition: service_healthy
```



Ce fichier Docker Compose lance un serveur Ollama (pour faire tourner des modèles de langage en local) et télécharge automatiquement un modèle dessus.

**Volumes**

- `ollama_projet_12` : un volume Docker qui conserve les modèles téléchargés, même si le conteneur est supprimé ou redémarré.

**Réseau**

- `redpanda-network` : un réseau externe, déjà créé par le conteneur Redpanda. Ollama le rejoint pour pouvoir communiquer avec Redpanda et avec Kestra, qui doit être sur le même réseau.

**Services**

- `ollama_projet_12` : le serveur Ollama.
    - Il redémarre automatiquement sauf si on l’arrête volontairement (unless-stopped).
    - Il expose l’API sur le port 11434.
    - Un healthcheck exécute ollama list toutes les 10 secondes pour vérifier que le serveur est prêt (10 essais maximum).
- `ollama-pull` : un conteneur « jetable » qui télécharge le modèle qwen2.5:3b sur le serveur, puis s’arrête.
    - OLLAMA_HOST lui indique l’adresse du serveur Ollama où envoyer le modèle.
    - depends_on avec service_healthy l’oblige à attendre que le serveur soit opérationnel avant de démarrer.

**En résumé** : docker compose up démarre Ollama, attend qu’il soit prêt, y télécharge qwen2.5:3b, et le tout est accessible sur le réseau Redpanda (par exemple depuis un flow Kestra) via http://ollama_projet_12:11434

### 5.8 Installation de dbt

dbt s'installe avec la commande `pip install dbt-core`. La commande installe le package `dbt-postgres` pour pouvoir connecter PostgreSQL à dbt.

Vérifier l'installation avec la commande `dbt --version`:

```
(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12>dbt --version
Core:
  - installed: 1.12.7
  - latest:    1.12.7 - Up to date!

Plugins:
  - postgres: 1.11.0 - Up to date!


16:36:13  dbt v2 is available, and is the default for new installations. This is dbt Core v1.
          New project - install v2: https://docs.getdbt.com/docs/local/install-dbt?utm_source=dbt-cli
          Existing v1 project - upgrade guide: https://docs.getdbt.com/docs/dbt-versions/dbt-upgrade/upgrading-to-v2?utm_source=dbt-cli

```


### 5.9. Configuration API Google Maps

source: 

https://googleapis.dev/python/routing/latest/

https://pypi.org/project/google-maps-routing/



#### 5.9.1. Création Google Cloud Platform

Il est nécessaire d'avoir un compte Google pour cette étape. Se rendre au lien https://console.cloud.google.com/project.

* La page suivante apparaît et cliquer sur `Créer un projet`

![google_cloud_ressource_manager.png](screenshots\google_cloud_ressource_manager.png)

* Entrer le nom du projet et choisir l'organisation et cliquer sur `créer`

![google_cloud_nouveau_projet.png](screenshots\google_cloud_nouveau_projet.png)

* Le projet apparaît ensuite dans les ressources

![google_cloud_nouveau_projet_cree.png](screenshots\google_cloud_nouveau_projet_cree.png)

#### 5.9.2. Activation de la facturation pour un projet

L'activation de la facturation est nécessaire.

Cliquer sur les trois petits points à droit du projet dans la table des ressources, puis sur `Facturation`. Le projet ne comporte aucun compte de facturation, du coup, cliquer sur `Associer un compte de facturation` et suivre les étapes. A noter que Google Cloud offre une période d'essai de 90 jours avec 300$ de crédit sans frais.

S'assurer que le projet est bien associé au compte de facturation.

![google_cloud_facturation.png](screenshots\google_cloud_facturation.png)

#### 5.9.3. Permettre Routes

Il s'agit d'activer l'API Compute Routes Matrix
(https://mapsplatform.google.com/maps-products/#routes) qui permet de calculer les temps de trajet et les distances selon plusieurs destinations (jusqu'à 625 éléments d'itinéraire).

Suivre les étapes et activer l'API Routes. Faire attention à être sur le bon projet.

![activer_Routes_API_google.png](screenshots\activer_Routes_API_google.png)

La clé API apparaît, la copier et la sauvegarder dans le fichier .env. A noter que des restrictions peuvent être appliquées à la clé. Il suffit à partir de la console Google Cloud de se rendre sur `Google Maps Platform` puis `Clés et identifiants` et dans la table des `Clés API` cliquer sur le 3 petits points de `Actions` puis `Modifier clé API`. 

#### 5.9.4 Tester l'API

Sources:<br>
https://developers.google.com/maps/documentation/routes/client-libraries?hl=fr#python<br>
https://developers.google.com/maps/documentation/routes/get-api-key?hl=fr&setupProd=configure

Adaptation en python du code curl suivant:  
```
curl -X POST -d '{
  "origin":{
    "address": "1600 Amphitheatre Parkway, Mountain View, CA"
  },
  "destination":{
    "address": "450 Serra Mall, Stanford, CA"
  }
}' \
-H 'Content-Type: application/json' -H 'X-Goog-Api-Key: API_KEY' \
-H 'X-Goog-FieldMask: routes.duration,routes.distanceMeters' \
'https://routes.googleapis.com/directions/v2:computeRoutes'
```


```python
from dotenv import load_dotenv
import requests
import os

load_dotenv()



API_KEY = os.environ["GOOGLE_MAPS_API_KEY"]
url = "https://routes.googleapis.com/directions/v2:computeRoutes"

headers = {
    "Content-Type": "application/json",
    "X-Goog-Api-Key": API_KEY,
    "X-Goog-FieldMask": "routes.duration,routes.distanceMeters",
}

payload = {
    "origin": {"address": "1600 Amphitheatre Parkway, Mountain View, CA"},
    "destination": {"address": "450 Serra Mall, Stanford, CA"},
}

response = requests.post(url, headers=headers, json=payload)
response.raise_for_status()  # lève une exception si le statut HTTP est une erreur

data = response.json()
print(data)
routes = data["routes"][0]
print(routes)

```

    python-dotenv could not parse statement starting at line 12
    python-dotenv could not parse statement starting at line 21
    python-dotenv could not parse statement starting at line 22
    

    {'routes': [{'distanceMeters': 10497, 'duration': '1014s'}]}
    {'distanceMeters': 10497, 'duration': '1014s'}
    

l'API fonctionne bien, le résultat correspond à la réponse attendue.

### 5.10 Installation de SODA

Soda Core a été retenu plutôt que Great Expectations pour quatre raisons :

* Intégration native avec Kestra : le plugin officiel `io.kestra.plugin.soda.Scan` permet de déclarer les contrôles directement dans le flow, sans script Python intermédiaire. Un check en échec interrompt le workflow et sert ainsi de quality gate avant les étapes en aval.
* Lisibilité des règles : les contrôles sont écrits en YAML déclaratif (SodaCL). Ils sont concis, versionnables et compréhensibles par un profil non développeur, ce qui facilite la revue et la maintenance.
* Adéquation au besoin : les contrôles nécessaires ici (valeurs manquantes, doublons, valeurs autorisées) sont couverts nativement. Les cas plus spécifiques restent possibles via des requêtes SQL personnalisées sur PostgreSQL.
* Rapidité de mise en œuvre : la configuration est légère, ce qui convient au périmètre.

Great Expectations resterait pertinent si le besoin évoluait vers des validations complexes en Python, du profilage avancé ou la génération automatique de documentation HTML (Data Docs).

Soda s'installe via le package python `soda-core-postgres` qui est open source.

source: https://docs.soda.io/soda-documentation/connect/deployment-options/soda-python-libraries

https://github.com/sodadata/soda-core/blob/main/README.md

### 5.11. Installation de Prometheus

Prometheus est compatible avec Kestra.

source: https://kestra.io/docs/how-to-guides/monitoring

Il suffit de créer le fichier `prometheus.yml` suivant:

```

global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'kestra'
    metrics_path: '/prometheus'
    static_configs:
      # Remplacez par l'IP de votre serveur Kestra (ou 'host.docker.internal' en local sur Docker) et le bon port
      - targets: ['kestra:8081']

```
Puis dans le répertoire où se situe `prometheus.yml` lancer Prometheus via la commande suivante:

```
docker run -d --name prometheus -p 9090:9090 --network projet_12_default -v ./prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus

```
Le réseau de Kestra est projet_12_default. il faut connecter prometheus au réseau de Kestra afin qu'ils puissent communiquer entre eux.

résultat:
```
(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\prometheus>docker run -d --name prometheus -p 9090:9090 --network projet_12_default -v ./prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus
Unable to find image 'prom/prometheus:latest' locally
latest: Pulling from prom/prometheus
Digest: sha256:e04987641b57704f408e31f6373ba4138ecf27cb4a165d24aabb6c38fddd0f06
Status: Downloaded newer image for prom/prometheus:latest
765e3cab3ed4a9f7d78b545a997ceb501544a91daf240a18cf2b48150d5923d3
```
taper dans la barre du navigateur internet `http://localhost:9090`

Affichage de la page d'accueil Prometheus:

![accueil_prometheus.png](screenshots\accueil_prometheus.png)

test de Prometheus avec la query `kestra_executor_execution_started_count_total`:

![test_prometheus.png](screenshots\test_prometheus.png)




### 5.12. Installation de Grafana

source: https://kestra.io/docs/how-to-guides/monitoring

Lancer l'installation de Grafana en tapant la commande suivante: `docker run -d -p 3000:3000 --name=grafana grafana/grafana-enterprise`

```
(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12>docker run -d -p 3000:3000 --name=grafana grafana/grafana-enterprise
Unable to find image 'grafana/grafana-enterprise:latest' locally
latest: Pulling from grafana/grafana-enterprise
1852dbe34288: Pull complete
1fe2c85cf7a7: Pull complete
10905de0a978: Pull complete
881fc932939e: Pull complete
c6b93ad5979a: Pull complete
7c40244e044d: Pull complete
b7e7a06300b2: Pull complete
68bc385fe873: Pull complete
ebf1132adb62: Pull complete
aa7349023e9a: Pull complete
4f4fb700ef54: Pull complete
Digest: sha256:dbaedd1c24b184e4e2cb3838a6da6b0d6800df7b5c7e5314b7ebdf144f8a9f14
Status: Downloaded newer image for grafana/grafana-enterprise:latest
07c157ecb23aad7e050c79b0f948d4dcbc3bb390fae749c74e0e00cdc59cd264
```
Taper dans la barre du navigateur internet `http://localhost:3000`

La page d'accueil suivante s'affiche:

![accueil_grafana.png](screenshots\accueil_grafana.png)


Taper l'identifiant et le mot de passe par défaut admin/admin. Le mot de passe sera à changer dès la première connexion.

![accueil_grafana_2.png](screenshots\accueil_grafana_2.png)

Faire la connexion avec Prometheus en allant dans Connections -> Data Sources:

![connexion_grafana_prometheus.png](screenshots\connexion_grafana_prometheus.png)

Note: mettre host.docker.internal lorsque Grafana et Prometheus sont lancés via Docker.

Cliquer ensuite sur `Save & test`

## 6. Génération de données de type Strava

### 6.1 Exemple du format des données Strava

Exemple de données tiré du site de Strava: https://developers.strava.com/docs/reference/#api-Activities-getActivityById

```
{
  "id" : 12345678987654321,
  "resource_state" : 3,
  "external_id" : "garmin_push_12345678987654321",
  "upload_id" : 98765432123456789,
  "athlete" : {
    "id" : 134815,
    "resource_state" : 1
  },
  "name" : "Happy Friday",
  "distance" : 28099,
  "moving_time" : 4207,
  "elapsed_time" : 4410,
  "total_elevation_gain" : 516,
  "type" : "Ride",
  "sport_type" : "MountainBikeRide",
  "start_date" : "2018-02-16T14:52:54Z",
  "start_date_local" : "2018-02-16T06:52:54Z",
  "timezone" : "(GMT-08:00) America/Los_Angeles",
  "utc_offset" : -28800,
  "start_latlng" : [ 37.83, -122.26 ],
  "end_latlng" : [ 37.83, -122.26 ],
  "achievement_count" : 0,
  "kudos_count" : 19,
  "comment_count" : 0,
  "athlete_count" : 1,
  "photo_count" : 0,
  "map" : {
    "id" : "a1410355832",
    "polyline" : "ki{eFvqfiVqAWQIGEEKAYJgBVqDJ{BHa@jAkNJw@Pw@V{APs@^aABQAOEQGKoJ_FuJkFqAo@{A}@sH{DiAs@Q]?WVy@`@oBt@_CB]KYMMkB{AQEI@WT{BlE{@zAQPI@ICsCqA_BcAeCmAaFmCqIoEcLeG}KcG}A}@cDaBiDsByAkAuBqBi@y@_@o@o@kB}BgIoA_EUkAMcACa@BeBBq@LaAJe@b@uA`@_AdBcD`@iAPq@RgALqAB{@EqAyAoOCy@AmCBmANqBLqAZkB\\iCPiBJwCCsASiCq@iD]eA]y@[i@w@mAa@i@k@g@kAw@i@Ya@Q]EWFMLa@~BYpAFNpA`Aj@n@X`@V`AHh@JfB@xAMvAGZGHIDIAWOEQNcC@sACYK[MSOMe@QKKKYOs@UYQISCQ?Q@WNo@r@OHGAGCKOQ_BU}@MQGG]Io@@c@FYNg@d@s@d@ODQAMOMaASs@_@a@SESAQDqBn@a@RO?KK?UBU\\kA@Y?WMo@Iy@GWQ_@WSSGg@AkABQB_Ap@_A^o@b@Q@o@IS@OHi@n@OFS?OI}@iAQMQGQC}@DOIIUK{@IUOMyBo@kASOKIQCa@L[|AgATWN[He@?QKw@FOPCh@Fx@l@TDLELKl@aAHIJEX@r@ZTDV@LENQVg@RkA@c@MeA?WFOPMf@Ej@Fj@@LGHKDM?_@_@iC?a@HKRIl@NT?FCHMFW?YEYGWQa@GYBiAIq@Gq@L_BHSHK|@WJETSLQZs@z@_A~@uA^U`@G\\CRB\\Tl@p@Th@JZ^bB`@lAHLXVLDP?LGFSKiDBo@d@wBVi@R]VYVE\\@`@Lh@Fh@CzAk@RSDQA]GYe@eAGWSiBAWBWBIJORK`@KPOPSTg@h@}Ad@o@F[E_@EGMKUGmAEYGMIMYKs@?a@J}@@_BD_@HQJMx@e@LKHKHWAo@UoAAWFmAH}@?w@C[YwAAc@HSNM|Ao@rA}@zAq@`@a@j@eAxAuBXQj@MXSR[b@gAFg@?YISOGaAHi@Xw@v@_@d@WRSFqARUHQJc@d@m@`A[VSFUBcAEU@WFULUPa@v@Y~@UrBc@dBI~@?l@P~ABt@N`HEjA]zAEp@@p@TrBCl@CTQb@k@dAg@jAU^KJYLK@k@A[Js@d@a@b@]RgBl@[FMAw@[]G]?m@D_@F]P[Vu@t@[TMF_@Do@E_@@q@P]PWZUZw@vAkAlAGJOj@IlAMd@OR{@p@a@d@sBpD]v@a@`Aa@n@]TODgBVk@Pe@^cBfBc@Rs@La@RSPm@|@wCpDS^Wp@QZML{@l@qBbCYd@k@lAIVCZBZNTr@`@RRHZANIZQPKDW@e@CaASU?I@YTKRQx@@\\VmALYRQLCL?v@P|@D\\GJEFKDM@OCa@COOYIGm@YMUCM@]JYr@uAx@kAt@}@jAeAPWbAkBj@s@bAiAz@oAj@m@VQlAc@VQ~@aA`Au@p@Q`AIv@MZORUV_@p@iB|AoCh@q@dAaANUNWH[N{AJ[^m@t@_Av@wA\\a@`@W`@In@Al@B^E`@Wl@u@\\[VQ\\K`@Eb@?R@dAZP@d@CRExAs@\\Yt@{@LG\\MjAATINOXo@d@kAl@_AHYBOCe@QiBCm@Fq@\\wADo@AyGEeBWuB@YHu@Tu@Lk@VcCTo@d@aA\\WJE`@G~@FP?VI\\U~@sANO`@SfAMj@U\\WjAsAXS`@UNENALBHFFL?^Ml@Uj@]b@q@RUJSPkChEc@XcAb@sA|@]PaA\\OJKNER?TDTNj@Jn@?p@OfC@ZR`B@VCV_@n@{@l@WbACv@OlABnAPl@LNNHbBBNBLFFJ@^GLg@x@i@|AMP[X}@XOJKPET?l@LhAFXp@fBDRCd@S\\_@Ps@PQ@}A]S?QDe@V]b@MR[fAKt@ErAF~CANILYDKGIKe@{@Yy@e@sB[gA[c@e@YUCU?WBUHUNQPq@`AiArAMV[^e@Zc@JQJKNMz@?r@Bb@PfAAfA@VVbADn@E`@KHSEe@SMAKDKFM\\^dDCh@m@LoAQ_@@MFOZLfBEl@QbASd@KLQBOAaAc@QAQ@QHc@v@ONMJOBOCg@c@]O[EMBKFGL?RHv@ARERGNe@h@{@h@WVGNDt@JLNFPFz@LdBf@f@PJNHPF`ADPJJJDl@I`@B^Tp@bALJNDNALIf@i@PGPCt@DNE`@Uv@[dAw@RITGRCtAARBPJLPJRZxB?VEX_@vAAR?RDNHJJBh@UnBm@h@IRDRJNNJPNbBFRJLLBLCzAmAd@Uf@Gf@?P@PFJNHPFTH`BDTHNJJJ@LG`@m@^YPER@RDPHNNJRLn@HRLN^VNPHTFX@\\UlDFb@FHh@NP@HKPsB?}ASkCQ{@[y@q@}@cA{@KOCQDa@t@{CFGJCf@Nl@ZtA~@r@p@`@h@rAxBd@rA\\fARdAPjANrB?f@AtBCd@QfBkAjJOlBChA?rBFrBNlBdAfKFzAC~@Iz@Mz@Sv@s@jBmAxBi@hAWt@Sv@Qx@O`BA`@?dAPfBVpAd@`BfBlFf@fBdA~Cr@pAz@fApBhBjAt@H?IL?FBFJLx@^lHvDvh@~XnElCbAd@pGhDbAb@nAr@`Ad@`GhDnBbAxCbBrWhNJJDPARGP_@t@Qh@]pAUtAoA`Ny@jJApBBNFLJFJBv@Hb@HBF?\\",
    "resource_state" : 3,
    "summary_polyline" : "ki{eFvqfiVsBmA`Feh@qg@iX`B}JeCcCqGjIq~@kf@cM{KeHeX`@_GdGkSeBiXtB}YuEkPwFyDeAzAe@pC~DfGc@bIOsGmCcEiD~@oBuEkFhBcBmDiEfAVuDiAuD}NnDaNiIlCyDD_CtJKv@wGhD]YyEzBo@g@uKxGmHpCGtEtI~AuLrHkAcAaIvEgH_EaDR_FpBuBg@sNxHqEtHgLoTpIiCzKNr[sB|Es\\`JyObYeMbGsMnPsAfDxAnD}DBu@bCx@{BbEEyAoD`AmChNoQzMoGhOwX|[yIzBeFKg[zAkIdU_LiHxK}HzEh@vM_BtBg@xGzDbCcF~GhArHaIfByAhLsDiJuC?_HbHd@nL_Cz@ZnEkDDy@hHwJLiCbIrNrIvN_EfAjDWlEnEiAfBxDlFkBfBtEfDaAzBvDKdFx@|@XgJmDsHhAgD`GfElEzOwBnYdBxXgGlSc@bGdHpW|HdJztBnhAgFxc@HnCvBdA"
  },
  "trainer" : false,
  "commute" : false,
  "manual" : false,
  "private" : false,
  "flagged" : false,
  "gear_id" : "b12345678987654321",
  "from_accepted_tag" : false,
  "average_speed" : 6.679,
  "max_speed" : 18.5,
  "average_cadence" : 78.5,
  "average_temp" : 4,
  "average_watts" : 185.5,
  "weighted_average_watts" : 230,
  "kilojoules" : 780.5,
  "device_watts" : true,
  "has_heartrate" : false,
  "max_watts" : 743,
  "elev_high" : 446.6,
  "elev_low" : 17.2,
  "pr_count" : 0,
  "total_photo_count" : 2,
  "has_kudoed" : false,
  "workout_type" : 10,
  "suffer_score" : null,
  "description" : "",
  "calories" : 870.2,
  "segment_efforts" : [ {
    "id" : 12345678987654321,
    "resource_state" : 2,
    "name" : "Tunnel Rd.",
    "activity" : {
      "id" : 12345678987654321,
      "resource_state" : 1
    },
    "athlete" : {
      "id" : 134815,
      "resource_state" : 1
    },
    "elapsed_time" : 2038,
    "moving_time" : 2038,
    "start_date" : "2018-02-16T14:56:25Z",
    "start_date_local" : "2018-02-16T06:56:25Z",
    "distance" : 9434.8,
    "start_index" : 211,
    "end_index" : 2246,
    "average_cadence" : 78.6,
    "device_watts" : true,
    "average_watts" : 237.6,
    "segment" : {
      "id" : 673683,
      "resource_state" : 2,
      "name" : "Tunnel Rd.",
      "activity_type" : "Ride",
      "distance" : 9220.7,
      "average_grade" : 4.2,
      "maximum_grade" : 25.8,
      "elevation_high" : 426.5,
      "elevation_low" : 43.4,
      "start_latlng" : [ 37.8346153, -122.2520872 ],
      "end_latlng" : [ 37.8476261, -122.2008944 ],
      "climb_category" : 3,
      "city" : "Oakland",
      "state" : "CA",
      "country" : "United States",
      "private" : false,
      "hazardous" : false,
      "starred" : false
    },
    .......

```

https://developers.strava.com/docs/reference/#api-Activities-getLoggedInAthleteActivities

```
from __future__ import print_statement
import time
import swagger_client
from swagger_client.rest import ApiException
from pprint import pprint

# Configure OAuth2 access token for authorization: strava_oauth
swagger_client.configuration.access_token = 'YOUR_ACCESS_TOKEN'

# create an instance of the API class
api_instance = swagger_client.ActivitiesApi()
before = 56 # Integer | An epoch timestamp to use for filtering activities that have taken place before a certain time. (optional)
after = 56 # Integer | An epoch timestamp to use for filtering activities that have taken place after a certain time. (optional)
page = 56 # Integer | Page number. Defaults to 1. (optional)
perPage = 56 # Integer | Number of items per page. Defaults to 30. (optional) (default to 30)

try: 
    # List Athlete Activities
    api_response = api_instance.getLoggedInAthleteActivities(before=before, after=after, page=page, perPage=perPage)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling ActivitiesApi->getLoggedInAthleteActivities: %s\n" % e)
Sample Response
[ {
  "resource_state" : 2,
  "athlete" : {
    "id" : 134815,
    "resource_state" : 1
  },
  "name" : "Happy Friday",
  "distance" : 24931.4,
  "moving_time" : 4500,
  "elapsed_time" : 4500,
  "total_elevation_gain" : 0,
  "type" : "Ride",
  "sport_type" : "MountainBikeRide",
  "workout_type" : null,
  "id" : 154504250376823,
  "id_str" : "154504250376823",
  "external_id" : "garmin_push_12345678987654321",
  "upload_id" : 987654321234567891234,
  "start_date" : "2018-05-02T12:15:09Z",
  "start_date_local" : "2018-05-02T05:15:09Z",
  "timezone" : "(GMT-08:00) America/Los_Angeles",
  "utc_offset" : -25200,
  "start_latlng" : null,
  "end_latlng" : null,
  "location_city" : null,
  "location_state" : null,
  "location_country" : "United States",
  "achievement_count" : 0,
  "kudos_count" : 3,
  "comment_count" : 1,
  "athlete_count" : 1,
  "photo_count" : 0,
  "map" : {
    "id" : "a12345678987654321",
    "summary_polyline" : null,
    "resource_state" : 2
  },
  "device_name" : "Garmin Edge 1030",
  "trainer" : true,
  "commute" : false,
  "manual" : false,
  "private" : false,
  "flagged" : false,
  "gear_id" : "b12345678987654321",
  "from_accepted_tag" : false,
  "average_speed" : 5.54,
  "max_speed" : 11,
  "average_cadence" : 67.1,
  "average_watts" : 175.3,
  "weighted_average_watts" : 210,
  "kilojoules" : 788.7,
  "device_watts" : true,
  "has_heartrate" : true,
  "average_heartrate" : 140.3,
  "max_heartrate" : 178,
  "max_watts" : 406,
  "pr_count" : 0,
  "total_photo_count" : 1,
  "has_kudoed" : false,
  "suffer_score" : 82
}, {
  "resource_state" : 2,
  "athlete" : {
    "id" : 167560,
    "resource_state" : 1
  },
  "name" : "Bondcliff",
  "distance" : 23676.5,
  "moving_time" : 5400,
  "elapsed_time" : 5400,
  "total_elevation_gain" : 0,
  "type" : "Ride",
  "sport_type" : "MountainBikeRide",
  "workout_type" : null,
  "id" : 1234567809,
  "id_str" : "1234567809",
  "external_id" : "garmin_push_12345678987654321",
  "upload_id" : 1234567819,
  "start_date" : "2018-04-30T12:35:51Z",
  "start_date_local" : "2018-04-30T05:35:51Z",
  "timezone" : "(GMT-08:00) America/Los_Angeles",
  "utc_offset" : -25200,
  "start_latlng" : null,
  "end_latlng" : null,
  "location_city" : null,
  "location_state" : null,
  "location_country" : "United States",
  "achievement_count" : 0,
  "kudos_count" : 4,
  "comment_count" : 0,
  "athlete_count" : 1,
  "photo_count" : 0,
  "map" : {
    "id" : "a12345689",
    "summary_polyline" : null,
    "resource_state" : 2
  },
  "device_name" : "Garmin Edge 1030",
  "trainer" : true,
  "commute" : false,
  "manual" : false,
  "private" : false,
  "flagged" : false,
  "gear_id" : "b12345678912343",
  "from_accepted_tag" : false,
  "average_speed" : 4.385,
  "max_speed" : 8.8,
  "average_cadence" : 69.8,
  "average_watts" : 200,
  "weighted_average_watts" : 214,
  "kilojoules" : 1080,
  "device_watts" : true,
  "has_heartrate" : true,
  "average_heartrate" : 152.4,
  "max_heartrate" : 183,
  "max_watts" : 403,
  "pr_count" : 0,
  "total_photo_count" : 1,
  "has_kudoed" : false,
  "suffer_score" : 162
} ]

```

Description des champs des données Strava.

**DetailedActivity**

| Champ | Type | Description |
|---|---|---|
| id | long | L'identifiant unique de l'activité |
| external_id | string | L'identifiant fourni lors du téléversement |
| upload_id | long | L'identifiant du téléversement ayant donné lieu à cette activité |
| athlete | MetaAthlete | Une instance de MetaAthlete. |
| name | string | Le nom de l'activité |
| distance | float | La distance de l'activité, en mètres |
| moving_time | integer | Le temps en mouvement de l'activité, en secondes |
| elapsed_time | integer | Le temps écoulé de l'activité, en secondes |
| total_elevation_gain | float | Le dénivelé positif total de l'activité. |
| elev_high | float | L'altitude maximale de l'activité, en mètres |
| elev_low | float | L'altitude minimale de l'activité, en mètres |
| type | ActivityType | Obsolète. Préférer l'utilisation de sport_type |
| sport_type | SportType | Une instance de SportType. |
| start_date | DateTime | La date et l'heure de début de l'activité. |
| start_date_local | DateTime | La date et l'heure de début de l'activité, dans le fuseau horaire local. |
| timezone | string | Le fuseau horaire de l'activité |
| start_latlng | LatLng | Une instance de LatLng. |
| end_latlng | LatLng | Une instance de LatLng. |
| achievement_count | integer | Le nombre de succès obtenus pendant cette activité |
| kudos_count | integer | Le nombre de kudos donnés pour cette activité |
| comment_count | integer | Le nombre de commentaires sur cette activité |
| athlete_count | integer | Le nombre d'athlètes ayant participé à une activité de groupe |
| photo_count | integer | Le nombre de photos Instagram pour cette activité |
| total_photo_count | integer | Le nombre de photos Instagram et Strava pour cette activité |
| map | PolylineMap | Une instance de PolylineMap. |
| device_name | string | Le nom de l'appareil utilisé pour enregistrer l'activité |
| trainer | boolean | Indique si l'activité a été enregistrée sur une machine d'entraînement |
| commute | boolean | Indique si l'activité est un trajet domicile-travail |
| tags | string | Les tags actuellement appliqués à cette activité. Peut prendre l'une des valeurs suivantes : |
| manual | boolean | Indique si l'activité a été créée manuellement |
| private | boolean | Indique si l'activité est privée |
| flagged | boolean | Indique si l'activité est signalée |
| workout_type | integer | Le type d'entraînement de l'activité |
| upload_id_str | string | L'identifiant unique du téléversement au format chaîne de caractères |
| average_speed | float | La vitesse moyenne de l'activité, en mètres par seconde |
| max_speed | float | La vitesse maximale de l'activité, en mètres par seconde |
| has_kudoed | boolean | Indique si l'athlète connecté a donné un kudos à cette activité |
| hide_from_home | boolean | Indique si l'activité est masquée (mise en sourdine) |
| gear_id | string | L'identifiant de l'équipement utilisé pour l'activité |
| kilojoules | float | Le travail total effectué, en kilojoules, pendant cette activité. Sorties à vélo uniquement |
| average_watts | float | La puissance moyenne développée, en watts, pendant cette activité. Sorties à vélo uniquement |
| device_watts | boolean | Indique si les watts proviennent d'un capteur de puissance (false s'ils sont estimés) |
| max_watts | integer | Sorties avec données de capteur de puissance uniquement |
| weighted_average_watts | integer | Similaire à la puissance normalisée. Sorties avec données de capteur de puissance uniquement |
| description | string | La description de l'activité |
| photos | PhotosSummary | Une instance de PhotosSummary. |
| gear | SummaryGear | Une instance de SummaryGear. |
| calories | float | Le nombre de kilocalories consommées pendant cette activité |
| segment_efforts | DetailedSegmentEffort | Une collection d'objets DetailedSegmentEffort. |
| embed_token | string | Le jeton utilisé pour intégrer une activité Strava |
| splits_metric | Split | Les temps intermédiaires de cette activité en unités métriques (pour les courses à pied) |
| splits_standard | Split | Les temps intermédiaires de cette activité en unités impériales (pour les courses à pied) |
| laps | Lap | Une collection d'objets Lap. |
| best_efforts | DetailedSegmentEffort | Une collection d'objets DetailedSegmentEffort. |


### 6.2 Script de génération de données Strava artificielles

Le script suivant est créé pour pouvoir générer des données Strava artificielles.

```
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
    
```
Ce script est un producteur Kafka qui envoie des messages vers un cluster Redpanda (compatible Kafka). Il simule l’import de données d’activités sportives issues de Strava, déclarées par des salariés.

**Connexion:** La configuration utilise trois brokers locaux, avec une authentification SASL (SCRAM-SHA-256) sans chiffrement TLS. L’identifiant et le mot de passe sont lus dans les variables d’environnement (fichier .env), avec des valeurs de démo par défaut. Un callback error_cb affiche les erreurs globales, et delivery_report indique, pour chaque message, s’il a bien été livré (topic, partition, offset) ou non.

**Mode développement:** Si la variable DEV vaut TRUE, le script génère 100 activités fictives. Pour chacune, il tire au hasard :

* un identifiant salarié, parmi une liste prédéfinie ;
* un sport, parmi 15 (tennis, running, natation, judo, etc.) ;
* une distance, comprise dans l’intervalle propre au sport (0 pour les sports sans distance) ;
* une date de début, entre le 1er et le 11 novembre 2026, avec une heure aléatoire entre 5h et 23h.

La durée est ensuite calculée de deux façons : une durée moyenne fixe pour les sports sans distance, ou distance ÷ vitesse moyenne pour les autres. On en déduit la date de fin.

**Envoi:** Chaque activité est transformée en JSON puis publiée dans le topic import_donnees_strava. La clé du message combine l’ID de l’activité et l’horodatage d’envoi. poll(0) permet de traiter les callbacks au fil de l’eau, et flush(15) attend jusqu’à 15 secondes que tous les messages soient livrés, puis signale ceux qui ne l’ont pas été.

**Mode production:** Si DEV n’est pas TRUE, le script se contente d’afficher un message : la partie qui récupérera les vraies données depuis l’API Strava reste à écrire.

### 6.3 Transfert des données Strava vers PostgreSQL

Le script suivant permet de transférer les données Strava vers PostgreSQL.

```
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
    "bootstrap.servers": os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:19092,localhost:29092,localhost:39092"),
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
```
Ce script est un consumer Kafka/Redpanda qui récupère en continu des activités Strava et les enregistre dans une base PostgreSQL.

Il charge d'abord les identifiants depuis un fichier .env, puis prépare la connexion à PostgreSQL. Il se connecte ensuite au cluster Redpanda de manière sécurisée et s'abonne au topic import_donnees_strava.

Le programme tourne ensuite en boucle. Chaque seconde, il vérifie si un nouveau message est arrivé. Quand c'est le cas, il le décode depuis le JSON et le transforme en DataFrame. Le champ athlete, qui est un objet imbriqué, est reconverti en texte. La ligne est enfin ajoutée à la table raw.donnees_strava_raw.

En cas d'erreur ou d'arrêt manuel (Ctrl+C), le consumer se ferme proprement.

## 7. Récupération des données RH

Les données RH et sportives sont récupérées avec Kestra pour être chargées directement dans PostgreSQL dans le schéma raw. La fonction `load_data_psql` a été créée pour faire le chargement des données dans la base. Voici le workflow:
```
id: flow_sportdatasolution
namespace: data_engineer.team

tasks:
  - id: download_hr_data
    type: io.kestra.plugin.core.http.Download
    uri: "https://s3.eu-west-1.amazonaws.com/course.oc-static.com/projects/922_Data+Engineer/1039_P12/Donne%CC%81es+RH.xlsx"

  - id: hr_data_present
    type: io.kestra.plugin.core.log.Log
    message: "Données RH récupérées avec succès : {{ outputs.download_hr_data.uri }}"

  - id: download_sportive_data
    type: io.kestra.plugin.core.http.Download
    uri: "https://s3.eu-west-1.amazonaws.com/course.oc-static.com/projects/922_Data+Engineer/1039_P12/Donne%CC%81es+Sportive.xlsx"

  - id: sportive_data_present
    type: io.kestra.plugin.core.log.Log
    message: "Données sportives récupérées avec succès : {{ outputs.download_sportive_data.uri }}"

  - id: load_data_to_postgresql
    type: io.kestra.plugin.scripts.python.Script
    containerImage: python:3.12
    beforeCommands:
      - pip install pandas openpyxl sqlalchemy psycopg
    inputFiles:
      hr_data.xlsx: "{{ outputs.download_hr_data.uri }}"
      sportive_data.xlsx: "{{ outputs.download_sportive_data.uri }}"
      functions/load_data_postgres.py: "{{ read('functions/load_data_postgres.py') }}"
    env:
      PGHOST: "host.docker.internal"
      PGPORT: "5435"
      PGDATABASE: "database_dss"
      PGUSER: "{{ kv('POSTGRES_USERNAME') }}"
      PGPASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"

    script: |
      import os
      import sys
      sys.path.insert(0, ".")
      from functions.load_data_postgres import load_data_psql
      
      # Format: postgresql+driver://username:password@host:port/database_name
      url = f"postgresql://{os.environ['PGUSER']}:{os.environ['PGPASSWORD']}@{os.environ['PGHOST']}:{os.environ['PGPORT']}/{os.environ['PGDATABASE']}"

      load_data_psql('hr_data.xlsx',url,'raw','hr_data')
      load_data_psql('sportive_data.xlsx',url,'raw','sportive_data')
```
Ces données sont nécessaires pour la création des notifications Slack.

## 8. Création des notifications Slack

Afin de créer les notifications Slack à partir des données Strava, le script ci-dessous a été rédigé:

```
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

```

Ce script est un consumer Kafka/Redpanda qui envoie des messages d'encouragement personnalisés sur Slack aux salariés qui pratiquent une activité sportive.

Il se connecte d'abord à PostgreSQL et charge deux référentiels : les données RH (nom, prénom, lien avec l'identifiant Strava) et les sports déclarés par chaque salarié. Ces données sont rafraîchies toutes les heures. Il s'abonne ensuite au topic import_donnees_strava et prépare un modèle de langage local (Qwen via Ollama) pour rédiger les messages.

Pour chaque activité Strava reçue, il retrouve le salarié correspondant. Il vérifie ensuite que le sport pratiqué est bien celui déclaré aux RH. Si c'est le cas, le LLM génère un message personnalisé à partir des données de l'activité et du commentaire de l'athlète. Ce message est publié sur Slack, soit dans un canal commun, soit directement au salarié si l'option ID_SLACK_STATUS est activée. Le message est aussi archivé dans la table raw.messages_slack.

Les activités de salariés inconnus ou portant sur un sport non déclaré sont simplement ignorées. Le consumer se ferme proprement en cas d'erreur ou d'arrêt manuel.

## 9. Calcul des distances domicile - travail

Le script suivant est utilisé:

```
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

df_adresse["distance_meters_duration_seconds_dt"]= df_adresse["adresse"].apply(lambda x: interrogation_api_routes(x,ADRESSE_TRAVAIL))

df_adresse["coordonnees_gps"]= df_adresse["adresse"].apply(lambda x:interrogation_api_geocoding(x))
df_adresse["coordonnees_gps_travail"]= interrogation_api_geocoding(ADRESSE_TRAVAIL)

load_data_psql(df_adresse,url_postgres,'raw','hr_data_adresses')
```
Ce script calcule la distance domicile-travail de chaque salarié. Il charge d'abord les variables d'environnement (identifiants PostgreSQL et adresse du lieu de travail) et établit la connexion à la base de données. Il récupère ensuite, dans la table `raw.hr_data`, l'identifiant et l'adresse du domicile de chaque salarié. Pour chaque adresse, la fonction `interrogation_api_routes()` interroge l'API Routes de Google Maps et renvoie la distance (en mètres) et la durée du trajet (en secondes) jusqu'au lieu de travail. La fonction `interrogation_api_geocoding()` récupère quant à elle les coordonnées GPS du domicile et du lieu de travail, ce qui pourra servir à de futures évolutions du projet. Le DataFrame ainsi enrichi est enfin enregistré dans la table `raw.hr_data_adresses` grâce à la fonction `load_data_psql()`.

Ces données serviront à vérifier les déclarations des salariés sur leur mode de déplacement.


## 10. Création du projet dbt

Afin de créer le projet dbt, la commande suivante est exécutée (la base de données est postgreSQL et correspond à celle qui a été créée pour un schéma analytics:

```
(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12>dbt init sportdatasolution_dbt_projet
08:14:06  Running with dbt=1.12.7
08:14:06  Setting up your profile.
Which database would you like to use?
[1] postgres

(Don't see the one you want? https://docs.getdbt.com/docs/available-adapters)

Enter a number: 1
host (hostname for the instance): host.docker.internal
port [5432]: 5435
user (dev username): postgres
pass (dev password):
dbname (default database that dbt will build objects in): database_dss
schema (default schema that dbt will build objects in): analytics
threads (1 or more) [1]: 4
08:15:02  Profile sportdatasolution_dbt_projet written to C:\Users\sebas\.dbt\profiles.yml using target's profile_template.yml and your supplied values.
08:15:02  Running dbt debug to validate the project...
08:15:02  dbt version: 1.12.7
08:15:02  python version: 3.12.13
08:15:02  python path: C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\venv_projet\Scripts\python.exe
08:15:02  os info: Windows-11-10.0.26200-SP0
08:15:02  Using profiles dir at C:\Users\sebas\.dbt
08:15:02  Using profiles.yml file at C:\Users\sebas\.dbt\profiles.yml
08:15:02  Using dbt_project.yml file at C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\dbt_project.yml
08:15:02  adapter type: postgres
08:15:02  adapter version: 1.11.0
08:15:02  Configuration:
08:15:02    profiles.yml file [OK found and valid]
08:15:02    dbt_project.yml file [OK found and valid]
08:15:02  Required dependencies:
08:15:02   - git [OK found]

08:15:02  Connection:
08:15:02    host: host.docker.internal
08:15:02    port: 5435
08:15:02    user: postgres
08:15:02    database: database_dss
08:15:02    schema: analytics
08:15:02    connect_timeout: 10
08:15:02    role: None
08:15:02    search_path: None
08:15:02    keepalives_idle: 0
08:15:02    sslmode: None
08:15:02    sslcert: None
08:15:02    sslkey: None
08:15:02    sslrootcert: None
08:15:02    application_name: dbt
08:15:02    autocommit: False
08:15:02    retries: 1
08:15:02  Registered adapter: postgres=1.11.0
08:15:03    Connection test: [OK connection ok]

08:15:03  All checks passed!
08:15:03  Your new dbt project "sportdatasolution_dbt_projet" was created!
Initialized new project in C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\sportdatasolution_dbt_projet

For more information on how to configure the profiles.yml file,
please consult the dbt documentation here:

  https://docs.getdbt.com/docs/configure-your-profile

One more thing:

Need help? Don't hesitate to reach out to us via GitHub issues or on Slack:

  https://community.getdbt.com/

Happy modeling!

```

Déplacer le fichier profiles.yml dans le dossier du projet dbt et tester avec la commande `dbt debug` en se plaçant dans le projet dbt:

```
(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet>dbt debug
08:22:47  Running with dbt=1.12.7
08:22:47  dbt version: 1.12.7
08:22:47  python version: 3.12.13
08:22:47  python path: C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\venv_projet\Scripts\python.exe
08:22:47  os info: Windows-11-10.0.26200-SP0
08:22:47  Using profiles dir at C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet
08:22:47  Using profiles.yml file at C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\profiles.yml
08:22:47  Using dbt_project.yml file at C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\dbt_project.yml
08:22:47  adapter type: postgres
08:22:47  adapter version: 1.11.0
08:22:47  Configuration:
08:22:47    profiles.yml file [OK found and valid]
08:22:47    dbt_project.yml file [OK found and valid]
08:22:47  Required dependencies:
08:22:47   - git [OK found]

08:22:47  Connection:
08:22:47    host: host.docker.internal
08:22:47    port: 5435
08:22:47    user: postgres
08:22:47    database: database_dss
08:22:47    schema: analytics
08:22:47    connect_timeout: 10
08:22:47    role: None
08:22:47    search_path: None
08:22:47    keepalives_idle: 0
08:22:47    sslmode: None
08:22:47    sslcert: None
08:22:47    sslkey: None
08:22:47    sslrootcert: None
08:22:47    application_name: dbt
08:22:47    autocommit: False
08:22:47    retries: 1
08:22:47  Registered adapter: postgres=1.11.0
08:22:48    Connection test: [OK connection ok]

08:22:48  All checks passed!

```
A noter, le fichier profiles.yml peut être modifié afin d'utiliser le .env pour les identifiants.


```
sportdatasolution_dbt_projet:
  outputs:
    dev:
      dbname: "{{ env_var('POSTGRES_DB') }}"
      host: "{{ env_var('POSTGRES_HOST') }}"
      pass: "{{ env_var('POSTGRES_PASSWORD') }}"
      port: "{{ env_var('POSTGRES_PORT') | as_number }}"
      schema: analytics
      threads: 4
      type: postgres
      user: "{{ env_var('POSTGRES_USER') }}"
  target: dev
```

### 10.1. Seeds

#### 10.1.1. Types de sports Strava
https://developers.strava.com/docs/reference/#api-models-SportType

Valeurs possibles pour le champ sport_type:

AlpineSki, BackcountrySki, Badminton, Basketball, Canoeing, Cricket, Crossfit, Dance, EBikeRide, Elliptical, EMountainBikeRide, Golf, GravelRide, Handcycle, HighIntensityIntervalTraining, Hike, IceSkate, InlineSkate, Kayaking, Kitesurf, MountainBikeRide, NordicSki, Padel, PhysicalTherapy, Pickleball, Pilates, Racquetball, Ride, RockClimbing, RollerSki, Rowing, Run, Sail, Skateboard, Snowboard, Snowshoe, Soccer, Squash, StairStepper, StandUpPaddling, Surfing, Swim, TableTennis, Tennis, TrailRun, Velomobile, VirtualRide, VirtualRow, VirtualRun, Volleyball, Walk, WeightTraining, Wheelchair, Windsurf, Workout, Yoga

Les types de sports Strava sont placés dans un .csv afin de faire la correspondance avec les sports enregistrés par l'entreprise. Cette table est placée en `Seeds` car elle ne devrait pas être mise à jour régulièrement.


```python
import pandas as pd

df = pd.read_csv(r"C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\seeds\sport_types_strava.csv",encoding="utf-8")
```


```python
df
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>sport_type_strava</th>
      <th>libelle_francais</th>
      <th>distance_min_m</th>
      <th>distance_max_m</th>
      <th>duree_min_s</th>
      <th>duree_max_s</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>AlpineSki</td>
      <td>Ski alpin</td>
      <td>3000</td>
      <td>80000</td>
      <td>3600</td>
      <td>28800</td>
    </tr>
    <tr>
      <th>1</th>
      <td>BackcountrySki</td>
      <td>Ski de randonnée</td>
      <td>3000</td>
      <td>30000</td>
      <td>5400</td>
      <td>32400</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Badminton</td>
      <td>Badminton</td>
      <td>0</td>
      <td>0</td>
      <td>1800</td>
      <td>7200</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Basketball</td>
      <td>Basketball</td>
      <td>0</td>
      <td>0</td>
      <td>2400</td>
      <td>9000</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Canoeing</td>
      <td>Canoë</td>
      <td>2000</td>
      <td>30000</td>
      <td>1800</td>
      <td>18000</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>57</th>
      <td>Workout</td>
      <td>Équitation</td>
      <td>2000</td>
      <td>30000</td>
      <td>1800</td>
      <td>14400</td>
    </tr>
    <tr>
      <th>58</th>
      <td>Workout</td>
      <td>Judo</td>
      <td>0</td>
      <td>0</td>
      <td>2700</td>
      <td>9000</td>
    </tr>
    <tr>
      <th>59</th>
      <td>Workout</td>
      <td>Rugby</td>
      <td>0</td>
      <td>0</td>
      <td>3000</td>
      <td>9000</td>
    </tr>
    <tr>
      <th>60</th>
      <td>Workout</td>
      <td>Boxe</td>
      <td>0</td>
      <td>0</td>
      <td>1200</td>
      <td>7200</td>
    </tr>
    <tr>
      <th>61</th>
      <td>Yoga</td>
      <td>Yoga</td>
      <td>0</td>
      <td>0</td>
      <td>1200</td>
      <td>7200</td>
    </tr>
  </tbody>
</table>
<p>62 rows × 6 columns</p>
</div>



Avec la commande `dbt seed`est intégrée à la base de données et servira pour les autres modèles.
    
```
C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet> dbt seed
21:26:56  Running with dbt=1.12.7
21:26:57  Registered adapter: postgres=1.11.0
21:26:59  [WARNING]: Configuration paths exist in your dbt_project.yml file which do not apply to any resources.
There are 1 unused configuration paths:
- models.sportdatasolution_dbt_projet.example
21:27:00  Found 6 models, 1 seed, 5 sources, 478 macros
21:27:00  
21:27:00  Concurrency: 4 threads (target='dev')
21:27:00  
21:27:01  1 of 1 START seed file analytics.sport_types_strava ............................ [RUN]
21:27:01  1 of 1 OK loaded seed file analytics.sport_types_strava ........................ [INSERT 56 in 0.40s]
21:27:02  
21:27:02  Finished running 1 seed in 0 hours 0 minutes and 1.62 seconds (1.62s).
21:27:02  
21:27:02  Completed successfully
21:27:02  
21:27:02  Done. PASS=1 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=1
``` 

#### 10.1.2. Types de contrats

Les types de contrats sont des informations qui changent peu et qui peuvent être tirées d'un fichier .csv qui évolue indépendamment. Les exemples de types de contrats possibles sont CDI, CDI, alternance, stage etc.


```python
import pandas as pd

df = pd.read_csv(r"C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\seeds\contract_types.csv",encoding="utf-8")

df
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>contract_type</th>
      <th>signification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>CDI</td>
      <td>Contrat à Durée Indéterminée</td>
    </tr>
    <tr>
      <th>1</th>
      <td>CDD</td>
      <td>Contrat à Durée Déterminée</td>
    </tr>
    <tr>
      <th>2</th>
      <td>ALT</td>
      <td>Alternance</td>
    </tr>
    <tr>
      <th>3</th>
      <td>STG</td>
      <td>Stage</td>
    </tr>
  </tbody>
</table>
</div>



#### 10.1.3. Business Units

Les Business Units de l'entreprise sont des informations qui changent peu et qui peuvent être tirées d'un fichier .csv qui évolue indépendamment. En cas de changement d'organisation, cela permet de voir les données qui ne seraient pas à jour. Les exemples de types BU possibles sont R&D, Marketing, Ventes etc.


```python
import pandas as pd

df = pd.read_csv(r"C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\seeds\business_units.csv",encoding="utf-8")

df
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>business_unit</th>
      <th>signification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>R&amp;D</td>
      <td>département Recherche &amp; Dévelopement</td>
    </tr>
    <tr>
      <th>1</th>
      <td>Marketing</td>
      <td>département Marketing</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Ventes</td>
      <td>département des Ventes</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Support</td>
      <td>département Support</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Finance</td>
      <td>département Finance</td>
    </tr>
    <tr>
      <th>5</th>
      <td>RH</td>
      <td>département Ressources Humaines</td>
    </tr>
    <tr>
      <th>6</th>
      <td>Juridique</td>
      <td>département Juridique</td>
    </tr>
  </tbody>
</table>
</div>



#### 10.1.4. Identifiants Salariés / Strava

Cette table associe à chaque salarié son identifiant Strava. Pour les salariés qui déclareront un sport, cet identifiant Strava est nécessaire pour récupérer et identifier les sportifs de l'entreprise qui sont enregistrés dans Strava.


```python
import pandas as pd

df = pd.read_csv(r"C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\sportdatasolution_dbt_projet\seeds\id_salarie_id_strava.csv",encoding="utf-8")

df
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>ID salarié</th>
      <th>ID strava</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>56482</td>
      <td>100056482</td>
    </tr>
    <tr>
      <th>1</th>
      <td>17757</td>
      <td>100017757</td>
    </tr>
    <tr>
      <th>2</th>
      <td>17036</td>
      <td>100017036</td>
    </tr>
    <tr>
      <th>3</th>
      <td>90284</td>
      <td>100090284</td>
    </tr>
    <tr>
      <th>4</th>
      <td>83440</td>
      <td>100083440</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>90</th>
      <td>42960</td>
      <td>100042960</td>
    </tr>
    <tr>
      <th>91</th>
      <td>18941</td>
      <td>100018941</td>
    </tr>
    <tr>
      <th>92</th>
      <td>81676</td>
      <td>100081676</td>
    </tr>
    <tr>
      <th>93</th>
      <td>27069</td>
      <td>100027069</td>
    </tr>
    <tr>
      <th>94</th>
      <td>94680</td>
      <td>100094680</td>
    </tr>
  </tbody>
</table>
<p>95 rows × 2 columns</p>
</div>



### 10.2. Models

Le dossier dbt projet créé est structuré afin de suivre les bonnes pratiques présentées dans la documentation dbt: https://docs.getdbt.com/best-practices?version=1 ; notamment un partage des modèles en `staging`, `intermediate` et `marts`.

![17682190270109_P1C3-b.png](screenshots\17682190270109_P1C3-b.png)

source: https://docs.getdbt.com/category/project-configs?version=1


#### 10.2.1. Staging

* Dans le dossier staging du projet dbt, on retrouve le fichier **`_sources.yml`** qui indique les sources de données brutes qui seront utilisées:

```
# https://docs.getdbt.com/best-practices/how-we-structure/1-guide-overview?version=1

version: 2

sources:
  - name: database_dss
    description: database for sport data solution
    schema: raw
    tables:
      - name: donnees_strava_raw
        description: raw data from Strava (artificial generation).
      - name: hr_data
        description: Data from HR.
      - name: sportive_data
        description: Sportive data of the employees.
      - name: messages_slack
        description: Messages sent in Slack.
      - name: hr_data_adresses
        description: Employees address GPS coordinates and distance in meters and duration in seconds between home and job.
```
Par ailleurs, les modèles staging suivants ont été créés:

* **`stg_donnees_rh_confidentiel.sql`** pour créer une vue de données rendue propre et cohérente sur les informations rh confidentielles.

```
-- sportdatasolution_dbt_projet/models/staging/stg_donnees_rh_confidentiel.sql
{{config(materialized='view')}}


WITH hr_data_confidentiel AS (
    SELECT
    "ID salarié"::VARCHAR AS id_salarie,
    "Date de naissance"::DATE AS date_naissance,
    "Salaire brut"::NUMERIC AS salaire_brut,
    "Adresse du domicile"::VARCHAR AS adresse_domicile
    FROM {{source('database_dss', 'hr_data')}}
    ),


hr_data_gps_coordinate AS(
    SELECT
    id_salarie::VARCHAR AS id_salarie,
    (coordonnees_gps::jsonb -> 'results' -> 0 -> 'location' ->> 'latitude')::NUMERIC AS latitude,
    (coordonnees_gps::jsonb -> 'results' -> 0 -> 'location' ->> 'longitude')::NUMERIC AS longitude,
    (coordonnees_gps_travail::jsonb -> 'results' -> 0 -> 'location' ->> 'latitude')::NUMERIC AS latitude_travail,
    (coordonnees_gps_travail::jsonb -> 'results' -> 0 -> 'location' ->> 'longitude')::NUMERIC AS longitude_travail
    FROM {{ source('database_dss', 'hr_data_adresses') }}
)

SELECT
    hr_data_confidentiel.id_salarie,
    hr_data_confidentiel.date_naissance,
    hr_data_confidentiel.salaire_brut,
    hr_data_confidentiel.adresse_domicile,
    hr_data_gps_coordinate.latitude,
    hr_data_gps_coordinate.longitude,
    hr_data_gps_coordinate.latitude_travail,
    hr_data_gps_coordinate.longitude_travail
FROM hr_data_confidentiel
JOIN hr_data_gps_coordinate ON hr_data_confidentiel.id_salarie = hr_data_gps_coordinate.id_salarie

```

* **`stg_donnees_rh_non_confidentiel.sql`** pour créer une vue de données rendue propre et cohérente sur les informations rh non confidentielles
```
-- sportdatasolution_dbt_projet/models/staging/stg_donnees_rh_non_confidentiel.sql
{{config(materialized='view')}}

WITH hr_data AS (
    SELECT
    "ID salarié"::VARCHAR AS id_salarie,
    "Nom"::VARCHAR AS nom,
    "Prénom"::VARCHAR AS prenom,
    "BU"::VARCHAR AS business_unit,
    "Date d'embauche"::DATE AS date_embauche,
    "Type de contrat"::VARCHAR AS contrat,
    "Nombre de jours de CP"::INTEGER AS nb_conges_payes,
    "Moyen de déplacement"::VARCHAR AS moyen_deplacement
    FROM {{source('database_dss', 'hr_data')}}
    ),

    distances AS (
    SELECT
    id_salarie,
    (distance_duration.value ->> 'distanceMeters')::NUMERIC AS distance_meters,
    TRIM(TRAILING 's' FROM distance_duration.value ->> 'duration')::INTEGER AS duration_seconds
    FROM {{source('database_dss','hr_data_adresses')}} a
    CROSS JOIN LATERAL jsonb_array_elements(a."distance_meters_duration_seconds_dt"::jsonb -> 'routes') AS distance_duration(value) -- -> 'routes' permet d'accéder à la clé 'routes' du JSON, qui contient un tableau. jsonb_array_elements permet de récupérer chaque élément du tableau routes.
)
    
SELECT
    hr_data.*,
    distances.distance_meters,
    distances.duration_seconds,
    LOWER(unaccent("Pratique d'un sport"::VARCHAR)) AS sport_declare
    FROM {{source('database_dss', 'sportive_data')}} sportive_data
    JOIN hr_data ON sportive_data."ID salarié"::VARCHAR = hr_data.id_salarie
    JOIN distances ON distances.id_salarie = hr_data.id_salarie 
```

* **`stg_donnees_strava.sql`** qui permet d'avoir une vue sur les données Strava récupérées et nettoyées:
```
-- sportdatasolution_dbt_projet/models/staging/stg_donnees_strava.sql

{{config(materialized='view')}}

SELECT 
     id::VARCHAR AS id_activite,
    (athlete::jsonb ->> 'id')::VARCHAR AS id_athlete,
    sport_type::VARCHAR,
    distance::DECIMAL AS distance_parcourue,
    start_date::TIMESTAMP AS date_debut,
    elapsed_time::INTEGER AS temps_ecoule_secondes,
    LOWER(unaccent(name::VARCHAR)) AS sport, -- Attention, l'extension unaccent est à créer dans la base de données en exécutant CREATE EXTENSION IF NOT EXISTS unaccent;
    description::VARCHAR AS commentaire_sportif  

FROM {{source('database_dss','donnees_strava_raw')}}
```

* **`stg_id_salarie_id_strava.sql`** est une vue qui sert à convertir les données de la table seed `id_salarie_id_strava`au bon format:
```
-- sportdatasolution_dbt_projet/models/staging/stg_id_salarie_id_strava.sql

{{config(materialized='view')}}


SELECT
    "ID strava"::VARCHAR AS id_strava,
    "ID salarié"::VARCHAR AS id_salarie
FROM {{ref('id_salarie_id_strava')}}
```
* **`stg_sport_types_strava.sql`** qui sert à formater et à ordonner les données de la table seed `sport_types_strava`:
```
-- sportdatasolution_dbt_projet/models/staging/stg_sport_types_strava.sql

{{config(materialized='view')}}

SELECT
    LOWER(unaccent(libelle_francais)) AS sport_declare,
    sport_type_strava,
    distance_min_m,
    distance_max_m,
    duree_min_s,
    duree_max_s    
FROM {{ref('sport_types_strava')}}
ORDER BY libelle_francais 
```


#### 10.2.2. Intermediate

La table **`int_activites_sport_salaries_unified.sql`** est créée afin de pouvoir joindre données Strava, données RH, sports déclarés ensemble. Le but étant d'avoir les données Strava pour les sports déclarés par les salariés.
```
--sportdatasolution_dbt_projet/models/intermediate/int_activites_sport_salaries_unified.sql

WITH donnees_strava AS (
    SELECT 
    id_activite,
    id_athlete,
    sport_type,
    sport,
    distance_parcourue,
    date_debut,
    temps_ecoule_secondes,
    commentaire_sportif
    FROM {{ref('stg_donnees_strava')}}
    ),

donnees_non_confidentiel AS (
    SELECT
    a.id_salarie,
    b.id_strava AS id_athlete,
    a.sport_declare
    FROM {{ref('stg_donnees_rh_non_confidentiel')}} a
    INNER JOIN {{ref('stg_id_salarie_id_strava')}} b ON a.id_salarie = b.id_salarie
    ),

sport_strava AS (
    SELECT
    sport_declare,
    sport_type_strava AS sport_type
    FROM {{ref('stg_sport_types_strava')}}
    ),
    
-- Pour chaque salarié : son sport déclaré et le sport_type Strava correspondant
donnees_non_confidentiel_sport_strava AS (
    SELECT
    donnees_non_confidentiel.id_salarie,
    donnees_non_confidentiel.id_athlete,
    donnees_non_confidentiel.sport_declare,
    sport_strava.sport_type
    FROM donnees_non_confidentiel
    INNER JOIN sport_strava ON donnees_non_confidentiel.sport_declare = sport_strava.sport_declare
    )

-- On ne garde que les activités Strava dont le salarié est connu côté RH
-- et dont le sport_type correspond au sport déclaré par ce salarié
SELECT
    donnees_strava.id_activite,
    donnees_non_confidentiel_sport_strava.id_salarie,
    donnees_non_confidentiel_sport_strava.id_athlete,
    donnees_non_confidentiel_sport_strava.sport_declare,
    donnees_non_confidentiel_sport_strava.sport_type,
    donnees_strava.sport AS sport_info_dans_strava,
    ROUND(donnees_strava.distance_parcourue,2) AS distance_parcourue,
    donnees_strava.date_debut::DATE AS date_debut,
    donnees_strava.date_debut AS date_et_heure_debut,    
    donnees_strava.temps_ecoule_secondes,
    donnees_strava.commentaire_sportif
FROM donnees_strava
INNER JOIN donnees_non_confidentiel_sport_strava
    ON donnees_strava.id_athlete = donnees_non_confidentiel_sport_strava.id_athlete
    AND donnees_strava.sport_type = donnees_non_confidentiel_sport_strava.sport_type

```


#### 10.2.3. Marts

Ce dossier contient les fichiers suivants:

* **`schema.yml`** qui permet de définir les liens entre les tables de dimensions et la table de faits, c'est-à-dire les tables finales du modèle en étoile utilisées par Power BI.
  
Pour chaque table, il indique à quoi elle sert, liste ses colonnes et précise le type de chaque colonne. Grâce aux contrats activés (`contract: enforced: true`), dbt bloque la création d'une table si sa structure ne correspond pas à ce qui est déclaré.
Le modèle s'organise autour d'une table de faits, `fact_activites_sport_salaries`, qui regroupe les activités sportives des salariés. Elle est reliée à plusieurs dimensions :

- les sports, avec les distances et durées minimales et maximales qui permettent de valider une activité ;
- les business units et les types de contrat ;
- le lien entre l'identifiant du salarié et son identifiant Strava ;
- le calendrier ;
- les activités Strava ;
- les salariés, répartis en deux tables : une pour les données confidentielles (salaire, date de naissance, adresse) et une pour les données non confidentielles. Cette séparation permet de limiter l'accès aux données sensibles.

Le fichier protège aussi la qualité des données. Il définit des clés primaires et étrangères, ainsi que des tests (unique, not_null, relationships) que dbt lance à chaque build. Ces tests vérifient par exemple qu'aucune valeur obligatoire ne manque, qu'il n'y a pas de doublons et que chaque activité renvoie bien à un salarié, un sport et une date qui existent.
```

version: 2

models:
 - name: dim_sports
   description: table that contains declared sports versus sport types in Strava
   config:
    contract:
      enforced: true
   columns:
    - name: sport_declare
      description: Recognised declared sports
      data_type: text
      constraints:
        - type: not_null
        - type: primary_key
      data_tests:
        - unique
        - not_null
    - name: sport_type_strava
      description: "Strava-known sport type as defined here: https://developers.strava.com/docs/reference/#api-models-SportType"
      data_type: text
      data_tests:
        - not_null
    - name: distance_min_m
      description: minimum distance in meters for the sport to be considered as a sport activity
      data_type: integer
    - name: distance_max_m
      description: maximum distance in meters for the sport to be considered as a sport activity
      data_type: integer
    - name: duree_min_s
      description: minimum duration in seconds for the sport to be considered as a sport activity
      data_type: integer
    - name: duree_max_s
      description: maximum duration in seconds for the sport to be considered as a sport activity
      data_type: integer

 - name: dim_business_units
   description: table that contains the business units of the company
   config:
    contract:
      enforced: true
   columns:
     - name: business_unit
       description: business units
       data_type: text
       constraints:
         - type: not_null
         - type: primary_key
       data_tests:
         - unique
         - not_null
     - name: signification
       description: acronyme signification
       data_type: text
       data_tests:
         - not_null

 - name: dim_contracts
   description: table that contains the possible types of contracts in the company
   config:
    contract:
      enforced: true
   columns:
     - name: contract_type
       description: Possible types of contracts in the company
       data_type: text
       constraints:
         - type: not_null
         - type: primary_key
       data_tests:
         - unique
         - not_null
     - name: signification
       description: acronyme signification
       data_type: text
       data_tests:
         - not_null

 - name: dim_id_strava
   description: table that contains the mapping between the employee id in the company and the employee id in Strava
   config:
     contract:
       enforced: true
   columns:
     - name: id_strava
       description: Identification number of the employee in Strava
       data_type: text
       constraints:
         - type: not_null
         - type: primary_key
       data_tests:
         - unique
         - not_null
     - name: id_salarie
       description: Identification number of the employee in the company
       data_type: text
       data_tests:
         - not_null

 - name: dim_calendar
   description: table that contains the calendar
   config:
     contract:
       enforced: true
   columns:
     - name: activity_date
       description: date of the activity
       data_type: date
       constraints:
        - type: not_null
        - type: primary_key
       data_tests:
         - unique
         - not_null
     - name: year
       description: year of the activity
       data_type: integer
       data_tests:
         - not_null
     - name: month
       description: month of the activity
       data_type: integer
       data_tests:
         - not_null
     - name: day
       description: day of the activity
       data_type: integer
       data_tests:
         - not_null
     - name: trimester
       description: trimester of the activity
       data_type: integer
       data_tests:
         - not_null
     - name: semester
       description: semester of the activity
       data_type: integer
       data_tests:
         - not_null
   
 - name: dim_salaries_data_confidentiel
   description: table that contains confidential data on the employees
   config:
    contract:
      enforced: true
   columns:
     - name: id_salarie
       description: Identification number of the employee
       data_type: text
       constraints:
         - type: not_null
         - type: primary_key
       data_tests:
         - unique
         - not_null
     - name: date_naissance
       description: date of birth of the employee
       data_type: date
       data_tests:
         - not_null
     - name: salaire_brut
       description: wage of the employee
       data_type: decimal
       data_tests:
         - not_null
     - name: adresse_domicile
       description: Employee address
       data_type: text
       data_tests:
         - not_null
     - name: latitude
       description: latitude of the employee address
       data_type: decimal
       data_tests:
         - not_null
     - name: longitude
       description: longitude of the employee address
       data_type: decimal
       data_tests:
         - not_null
     - name: latitude_travail
       description: latitude of the job address
       data_type: decimal
       data_tests:
         - not_null
     - name: longitude_travail
       description: longitude of the job address
       data_type: decimal
       data_tests:
         - not_null

 - name: dim_donnees_strava
   description: "table that contains strava data on the employees sport activities"
   config:
    contract:
      enforced: true
   columns:
     - name: id_activite
       description: Identification of the activity in Strava
       data_type: text
       constraints:
         - type: not_null
         - type: primary_key
       data_tests:
         - unique
         - not_null
     - name: id_athlete
       description: Identification number of the athlete in Strava
       data_type: text
     - name: sport_type
       description: sport type in Strava data
       data_type: text
     - name: distance_parcourue
       description: distance in meters of the activity
       data_type: decimal
     - name: date_debut
       description: start date of the activity
       data_type: timestamp
     - name: temps_ecoule_secondes
       description: elapsed time in seconds of the activity
       data_type: integer
       constraints:
         - type: not_null
     - name: commentaire_sportif
       description: comment on the activity
       data_type: text

 - name: dim_salaries_sportdatasolution
   description: "table that contains employees' non-confidential data "
   config:
    contract:
      enforced: true
   constraints:
     - type: primary_key
       columns: [id_salarie]
     - type: foreign_key
       columns: [id_salarie]
       to: ref('dim_salaries_data_confidentiel')
       to_columns: [id_salarie]
     - type: foreign_key
       columns: [business_unit]
       to: ref('dim_business_units')
       to_columns: [business_unit]
     - type: foreign_key
       columns: [contrat]
       to: ref('dim_contracts')
       to_columns: [contract_type]
   columns:
     - name: id_salarie
       description: Identification number of the employee
       data_type: text         
       data_tests:
         - not_null
         - relationships:
             arguments:
               to: ref('dim_salaries_data_confidentiel')
               field: id_salarie
     - name: nom
       description: employee name
       data_type: text
       data_tests:
         - not_null
     - name: prenom
       description: employee first name
       data_type: text
       data_tests:
         - not_null
     - name: business_unit
       description: business unit of the employee
       data_type: text
       data_tests:
         - not_null
         - relationships:
             arguments:
               to: ref('dim_business_units')
               field: business_unit
     - name: date_embauche
       description: employee start date
       data_type: date
       data_tests:
         - not_null
     - name: contrat
       description: employee contract type
       data_type: text
       data_tests:
         - not_null
         - relationships:
             arguments:
               to: ref('dim_contracts')
               field: contract_type         
     - name: nb_conges_payes
       description: employee work break days
       data_type: integer
     - name: moyen_deplacement
       description: employee way to come to work
       data_type: text
     - name: distance_meters
       description: distance in meters between employee house and workplace
       data_type: decimal
     - name: duration_seconds
       description: duration in seconds between employee house and workplace
       data_type: integer
     - name: sport_declare
       description: employee declared sport
       data_type: text
       data_tests:
         - relationships:
            arguments:
                to: ref('dim_sports')
                field: sport_declare

 - name: fact_activites_sport_salaries
   description: table that contains employees' sport activities
   config:
    contract:
      enforced: true
   constraints:
    - type: primary_key
      columns: [id_activite]
    - type: foreign_key
      columns: [id_activite]
      to: ref('dim_donnees_strava')
      to_columns: [id_activite]
    - type: foreign_key
      columns: [id_salarie]
      to: ref('dim_salaries_sportdatasolution')
      to_columns: [id_salarie]
    - type: foreign_key
      columns: [id_athlete]
      to: ref('dim_id_strava')
      to_columns: [id_strava]
    - type: foreign_key
      columns: [sport_declare]
      to: ref('dim_sports')
      to_columns: [sport_declare]
    - type: foreign_key
      columns: [date_debut]
      to: ref('dim_calendar')
      to_columns:  [activity_date]
   columns:
     - name: id_activite
       description: Identification number of the Strava activity
       data_type: text
       data_tests:
         - not_null
         - relationships:
            arguments:
                to: ref('dim_donnees_strava')
                field: id_activite        
     - name: id_salarie
       description: employee identification number
       data_type: text
       data_tests:
         - relationships:
            arguments:
                to: ref('dim_salaries_sportdatasolution')
                field: id_salarie
     - name: id_athlete
       description: employee strava identification number
       data_type: text
       data_tests:
         - relationships:
            arguments:
                to: ref('dim_id_strava')
                field: id_strava
     - name: sport_declare
       description: employee declared sport
       data_type: text
       data_tests:
         - relationships:
            arguments:
                to: ref('dim_sports')
                field: sport_declare
     - name: sport_type
       description: sport type in Strava
       data_type: text
       data_tests:         
         - relationships:
             arguments:
               to: ref('dim_sports')
               field: sport_type_strava
     - name: sport_info_dans_strava
       description: information on the sport entered in Strava by the employee. Useful for sport unknown by Strava (sports clasified as Workout).
       data_type: text
     - name: distance_parcourue
       description: distance in meters of the activity
       data_type: decimal     
     - name: date_debut
       description: start date of the activity
       data_type: date
       data_tests:
         - not_null
         - relationships:
            arguments:
                to: ref('dim_calendar')
                field: activity_date           
     - name: date_et_heure_debut
       description: start date and time of the activity
       data_type: timestamp
       data_tests:
         - not_null
     - name: temps_ecoule_secondes
       description: elapsed time in seconds of the activity       
       data_type: integer
     - name: commentaire_sportif
       description: Employee comment on the activity
       data_type: text
```


* La table des dimensions **`dim_business_units.sql`** pour avoir les différentes BU de l'entreprise:
```
--sportdatasolution_dbt_projet/models/marts/dim_business_units.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_business_type
        ON {{this}} (business_unit)",
            
    ])}}
SELECT
    business_unit,
    signification
FROM {{ref('business_units')}}
```
* La table des dimensions **`dim_calendar.sql`** pour le calendrier qui peut permettre de faire des analyses d'activités par mois, trimestres, jours:
```
--sportdatasolution_dbt_projet/models/marts/dim_calendar.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_calendar_activity_date
        ON {{this}} (activity_date)",
            
    ])}}
SELECT
    activity_date,
    "year",
    "month",
    "day",
    "trimester",
    "semester"
FROM {{ref('calendar')}}
```
* La table des dimensions **`dim_contracts.sql`** pour les contrats possibles:
```
--sportdatasolution_dbt_projet/models/marts/dim_contracts.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_contract_type
        ON {{this}} (contract_type)",
            
    ])}}
SELECT
    contract_type,
    signification
FROM {{ref('contract_types')}}
```
* La table des dimensions **`dim_donnees_strava.sql`** pour les données Strava:

```
  --sportdatasolution_dbt_projet/models/marts/dim_donnees_strava.sql

{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_donnees_strava_id_activite_
        ON {{this}} (id_activite)",
            
    ])}}

SELECT
    id_activite,
    id_athlete,
    sport_type,
    distance_parcourue,
    date_debut,
    temps_ecoule_secondes,
    commentaire_sportif  
FROM {{ref('stg_donnees_strava')}}
```

* La table des dimensions **`dim_id_strava.sql`** pour les identifiants Strava des salariés:
```
--sportdatasolution_dbt_projet/models/marts/dim_id_strava.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_id_strava_id
        ON {{this}} (id_strava)",
            
    ])}}
SELECT
    id_strava,
    id_salarie
FROM {{ref('stg_id_salarie_id_strava')}}
```

* La table des dimensions **`dim_salaries_data_confidentiel.sql`** qui contient des données confidentielles sur les salariés:
```
-- sportdatasolution_dbt_projet/models/marts/dim_salaries_data_confidentiel.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_salarie_data_conf_id
        ON {{this}} (id_salarie)"
    ]        
    )}}
    
SELECT
    id_salarie,
    date_naissance,
    salaire_brut,
    adresse_domicile,
    latitude,
    longitude,
    latitude_travail,
    longitude_travail
FROM {{ref('stg_donnees_rh_confidentiel')}}
```

* La table des dimensions **`dim_salaries_sportdatasolution.sql`** qui contient les informations non confidentielles sur les salariés:
```
--sportdatasolution_dbt_projet/models/marts/dim_salaries_sportdatasolution.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_salaries_sportdatasolution_id_salarie
        ON {{this}} (id_salarie)",

        "CREATE INDEX IF NOT EXISTS idx_dim_salaries_sportdatasolution_business_unit
        ON {{this}} (business_unit)",
    
        "CREATE INDEX IF NOT EXISTS idx_dim_salaries_sportdatasolution_contrat
        ON {{this}} (contrat)",
    
        "CREATE INDEX IF NOT EXISTS idx_dim_salaries_sportdatasolution_sport
        ON {{this}} (sport_declare)",

        "ALTER TABLE {{this}} DROP CONSTRAINT IF EXISTS chk_moyen_deplacement",
        "ALTER TABLE {{this}}
        ADD CONSTRAINT chk_moyen_deplacement
        CHECK (moyen_deplacement IN ('Transports en commun','véhicule thermique/électrique','Marche/running','Vélo/Trottinette/Autres'))",
    ]
    )}}

SELECT
    id_salarie,
    nom,
    prenom,
    business_unit,
    date_embauche,
    contrat,
    nb_conges_payes,
    moyen_deplacement,
    distance_meters,
    duration_seconds,
    sport_declare

FROM {{ref('stg_donnees_rh_non_confidentiel')}}
```

* La table des dimensions **`dim_sports.sql`** qui contient les informations sur les sports:
```
--sportdatasolution_dbt_projet/models/marts/dim_sports.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_sport_sport_declare
        ON {{this}} (sport_declare)",
            
    ])}}
SELECT
    sport_declare,
    sport_type_strava,
    distance_min_m,
    distance_max_m,
    duree_min_s,
    duree_max_s    
FROM {{ref('stg_sport_types_strava')}}
```
* La table des faits **`fact_activites_sport_salaries.sql`** qui contient les activités sportives déclarées par les salariés:
```
--sportdatasolution_dbt_projet/models/marts/fact_activites_sport_salaries.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_id_activite
        ON {{this}} (id_activite)",

        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_id_salarie
        ON {{this}} (id_salarie)",
    
        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_id_athlete
        ON {{this}} (id_athlete)",
    
        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_sport_declare
        ON {{this}} (sport_declare)",

        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_sport_type
        ON {{this}} (sport_type)",

        "CREATE INDEX IF NOT EXISTS idx_fact_activites_sport_salaries_date_debut
        ON {{this}} (date_debut)",

    ]
    )}}

SELECT
    id_activite,
    id_salarie,
    id_athlete,
    sport_declare,
    sport_type,
    sport_info_dans_strava,
    distance_parcourue,
    date_debut,
    date_et_heure_debut,
    temps_ecoule_secondes,
    commentaire_sportif
FROM {{ref('int_activites_sport_salaries_unified')}}
WHERE id_activite IN (SELECT id_activite FROM {{ ref('dim_donnees_strava') }})

-- avec le where la table des faits ne garde que les activités qui existent déjà dans dim_donnees_strava. Une activité arrivée après la construction de la dimension est ignorée pour ce run et sera prise au suivant, ce qui évite la violation de clé étrangère.
```


### 10.3. Autorisations dans la base de données

Pour s'assurer que certaines informations et actions ne soient pas lues et exécutées par tous les utilisateurs, des rôles sont créés dans PostgreSQL.


|Profil|	Rôle PostgreSQL (groupe &rarr; connexion)|	Droits|	Côté Power BI|
|---|---|---|---|
|Administrateur|	db_admin &rarr; "le dbt user" + comptes perso|	Propriétaire de raw et analytics, donc tout|	Admin/Member du workspace|
|Lecteur|	db_lecteur &rarr; pbi_lecteur|	SELECT sur toutes les marts, table confidentielle incluse|	Workspace « Complet », Viewer|
|Lecteur restreint|	db_lecteur_restreint &rarr; pbi_lecteur_restreint|	SELECT sur les marts non confidentielles|	Workspace « Restreint », Viewer|

* Créer les rôles dans PostgreSQL en exécutant dans PG Admin par exemple le script suivant (il doit être lancé avant le dbt build):
```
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
```

* Ajout du rôle db_admin au `profile.yml` après `user`:
```
user: "{{ env_var('POSTGRES_USER') }}"
role: db_admin
```
* dbt : les droits par table via `grants`
  
Dbt applique les GRANT/REVOKE à la fin de chaque build pour que les droits de la table correspondent exactement à la configuration. Les droits sont donc réappliqués à chaque `dbt run`. De plus, dbt ne touche aux droits d'un nœud que si une configuration grants lui est attachée. Les modèles staging et intermediate, sans grants, restent illisibles pour les lecteurs.

Dans `dbt_project.yml`, la valeur par défaut des marts est le lecteur complet seulement. C'est le choix le plus sûr, car une nouvelle mart oubliée reste confidentielle.

```
models:
  sportdatasolution_dbt_projet:
    marts:                          
      +grants:
        select: ['db_lecteur']
```
Dans `schema.yml`, ajouter ensuite les deux rôles sur chaque mart non confidentielle (`dim_sports, dim_business_units, dim_contracts, dim_id_strava, dim_calendar, dim_donnees_strava, dim_salaries_sportdatasolution, fact_activites_sport_salaries`) :
```
- name: dim_sports
   config:
     contract:
       enforced: true
     grants:
       select: ['db_lecteur', 'db_lecteur_restreint']
```
`dim_salaries_data_confidentiel` n'a rien à ajouter, elle hérite du défaut du projet qui est `db_lecteur`. Cela fonctionne parce que la config la plus spécifique remplace la liste de bénéficiaires moins spécifique ("merge and clobber").

source: https://docs.getdbt.com/reference/resource-configs/grants?version=1

* Faire un `dbt build`, en cas d'erreur, faire dans PostgreSQL:
```
  -- Transférer la propriété de toutes les vues et tables du schéma analytics vers db_admin

DO $$
DECLARE
    obj RECORD;
BEGIN
    FOR obj IN
        SELECT
            tablename AS object_name,
            'TABLE' AS object_type
        FROM pg_tables
        WHERE schemaname = 'analytics'

        UNION ALL

        SELECT
            viewname AS object_name,
            'VIEW' AS object_type
        FROM pg_views
        WHERE schemaname = 'analytics'
    LOOP
        IF obj.object_type = 'TABLE' THEN
            EXECUTE format(
                'ALTER TABLE analytics.%I OWNER TO db_admin',
                obj.object_name
            );
        ELSE
            EXECUTE format(
                'ALTER VIEW analytics.%I OWNER TO db_admin',
                obj.object_name
            );
        END IF;
    END LOOP;
END
$$;
```
* Vérifier ce que voit chaque rôle avec le script suivant dans PG Admin:
```
-- 5) Vérification, à lancer après un `dbt run` (true / false / true attendus)
SELECT
  has_table_privilege('db_lecteur',           'analytics.dim_salaries_data_confidentiel', 'SELECT') AS lecteur_voit_confidentiel,
  has_table_privilege('db_lecteur_restreint', 'analytics.dim_salaries_data_confidentiel', 'SELECT') AS restreint_voit_confidentiel,
  has_table_privilege('db_lecteur_restreint', 'analytics.dim_sports',                     'SELECT') AS restreint_voit_dim_sports;
```
source: 

- https://docs.getdbt.com/reference/database-permissions/postgres-permissions
- https://docs.getdbt.com/reference/resource-configs/grants?version=1
- https://www.postgresql.org/docs/current/sql-grant.html
- https://docs.getdbt.com/docs/local/connect-data-platform/postgres-setup?version=2




## 11. Mise en place des tests SODA


|Rôle|	v3 (soda-core-postgres)|	v4 (soda-postgres)|
|---|---|---|
|Connexion à la base|	configuration.yml	|ds_config.yml|
|Règles de qualité|	checks.yml|	contract.yml|
|Connexion à Soda Cloud (facultatif)|	dans configuration.yml|	sc_config.yml|

On utilise la version v3 de SODA qui est open-source.

Soda utilise un fichier YAML pour définir les paramètres de connexion à la base de données.

Créer un fichier nommé `configuration.yml`:

```
data_source my_postgres:
  type: postgres
  connection:
    host: ${ POSTGRES_HOST }
    port: ${ POSTGRES_PORT }
    username: ${ POSTGRES_USER }
    password: ${ POSTGRES_PASSWORD }
    database: ${ POSTGRES_DB }
  schema: analytics
  ```
  Pour lire les variables d'environnement, mettre le fichier .env dans le dossier du projet soda;
  
Créer un deuxième fichier YAML, appelé `checks.yml`, dans lequel on définit les règles de qualité à appliquer aux tables PostgreSQL:

https://docs.soda.io/soda-documentation/developer-tools/contract-language-reference

```
# checks.yml

# https://dataos.info/resources/stacks/soda/#soda-quality-check-references

checks for dim_salaries_sportdatasolution:

  # Vérifier que la table n'est pas vide
  - row_count > 0

  # Vérifier l'absence de valeurs NULL
  - missing_count(id_salarie) = 0

  # Vérifier les distances négatives
  - failed rows:
      name: Negative distances
      fail condition: distance_meters < 0

  # Règle métier : pas d'embauche dans le futur
  - failed rows:
      name: Hire date in the future
      fail condition: date_embauche > CURRENT_DATE

  # Vérifier que la colonne est bien de type date
  - schema:
      fail:
        when wrong column type:
          date_embauche: date


checks for fact_activites_sport_salaries:

  # Vérifier que la table n'est pas vide
  - row_count > 0

  # Vérifier l'absence de valeurs NULL
  - missing_count(id_activite) = 0
  - missing_count(id_salarie) = 0

  # Vérifier les distances négatives
  - failed rows:
      name: Negative distances
      fail condition: distance_parcourue < 0

  # Règle métier : pas d'activité dans le futur
  - failed rows:
      name: Activity start date in the future
      fail condition: date_debut > CURRENT_DATE

  # Vérifier que la colonne est bien de type date
  - schema:
      fail:
        when wrong column type:
          date_debut: date

checks for dim_salaries_data_confidentiel:

  # Vérifier que la table n'est pas vide
  - row_count > 0

    # Vérifier les salaires négatifs
  - failed rows:
      name: Negative salaries
      fail condition: salaire_brut < 0

  # Vérifier que la colonne est bien de type date
  - schema:
      fail:
        when wrong column type:
          date_naissance: date
```
Le fichier `run_soda.py` est créé afin de lancer les tests soda:

```
import subprocess
from pathlib import Path
from datetime import datetime
import os

# Répertoire du projet
PROJECT_DIR = Path(__file__).resolve().parent

DATA_SOURCE = os.getenv("SODA_DATA_SOURCE", "my_postgres")
CONFIG_FILE = PROJECT_DIR / os.getenv("SODA_CONFIG", "configuration.yml")
CHECKS_FILE = PROJECT_DIR / os.getenv("SODA_CHECKS", "checks.yml")

# Fichier de sortie
REPORT_DIR = PROJECT_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

# Nom du rapport avec date et heure
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
report_file = REPORT_DIR / f"soda_scan_{timestamp}.txt"

for path in (CONFIG_FILE, CHECKS_FILE):
    if not path.exists():
        raise FileNotFoundError(f"Fichier Soda introuvable : {path}")

command = [
    "soda", "scan",
    "-d", DATA_SOURCE,
    "-c", str(CONFIG_FILE),
    str(CHECKS_FILE),
    "-V",
]
print("Lancement du scan Soda...")
print("Commande :", " ".join(command))

# Exécution de Soda
result = subprocess.run(
    command,
    cwd=PROJECT_DIR,
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="replace"
)

# Récupération des résultats
output = result.stdout
errors = result.stderr

# Création du rapport
with open(report_file, "w", encoding="utf-8") as file:
    file.write("====================================\n")
    file.write("       RAPPORT SODA CORE\n")
    file.write("====================================\n")
    file.write(f"Date : {datetime.now()}\n")
    file.write(f"Code retour : {result.returncode}\n\n")

    file.write("========== RESULTATS DU SCAN ==========\n")
    file.write(output)

    file.write("\n========== ERREURS ==========\n")
    file.write(errors)

    if result.returncode == 0:
        file.write("\nSTATUT FINAL : SUCCES\n")
    else:
        file.write("\nSTATUT FINAL : ECHEC\n")

print(f"Rapport enregistré : {report_file}")

# Affichage dans le terminal
print(output)

if errors:
    print(errors)

if result.returncode != 0:
    raise RuntimeError("Le scan Soda a échoué.")
else:
    print("Scan Soda terminé avec succès.")

```
Lancer la commande `python run_soda.py`:

```
(venv_projet) C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet>python run_soda.py
Lancement du scan Soda...
Commande : soda scan -d my_postgres -c C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\configuration.yml C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml -V
Rapport enregistré : C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\reports\soda_scan_20261201_134718.txt
[13:47:19] Soda Core 3.5.6
python-dotenv could not parse statement starting at line 20
python-dotenv could not parse statement starting at line 21
[13:47:19] Reading configuration file "C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\configuration.yml"
[13:47:19] Reading SodaCL file "C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml"
[13:47:19] Scan execution starts
[13:47:19] Postgres connection properties: host="host.docker.internal", port="5435", database="database_dss", user="postgres", options="-c search_path=analytics", connection_timeout="None"
[13:47:19] Query 1.my_postgres.dim_salaries_sportdatasolution.aggregation[0]:
SELECT
  COUNT(*),
  COUNT(CASE WHEN distance_meters < 0 THEN 1 END),
  COUNT(CASE WHEN date_embauche > CURRENT_DATE THEN 1 END),
  COUNT(CASE WHEN id_salarie IS NULL THEN 1 END)
FROM analytics.dim_salaries_sportdatasolution
[13:47:19] Query 3.my_postgres.fact_activites_sport_salaries.aggregation[0]:
SELECT
  COUNT(*),
  COUNT(CASE WHEN distance_parcourue < 0 THEN 1 END),
  COUNT(CASE WHEN date_debut > CURRENT_DATE THEN 1 END),
  COUNT(CASE WHEN id_activite IS NULL THEN 1 END),
  COUNT(CASE WHEN id_salarie IS NULL THEN 1 END)
FROM analytics.fact_activites_sport_salaries
[13:47:19] Query 5.my_postgres.dim_salaries_data_confidentiel.aggregation[0]:
SELECT
  COUNT(*),
  COUNT(CASE WHEN salaire_brut < 0 THEN 1 END)
FROM analytics.dim_salaries_data_confidentiel
[13:47:19] Query 2.my_postgres.dim_salaries_sportdatasolution.schema[dim_salaries_sportdatasolution]:
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE lower(table_name) = 'dim_salaries_sportdatasolution'
  AND lower(table_catalog) = 'database_dss'
  AND lower(table_schema) = 'analytics'
ORDER BY ORDINAL_POSITION
[13:47:19] Query 4.my_postgres.fact_activites_sport_salaries.schema[fact_activites_sport_salaries]:
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE lower(table_name) = 'fact_activites_sport_salaries'
  AND lower(table_catalog) = 'database_dss'
  AND lower(table_schema) = 'analytics'
ORDER BY ORDINAL_POSITION
[13:47:19] Query 6.my_postgres.dim_salaries_data_confidentiel.schema[dim_salaries_data_confidentiel]:
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE lower(table_name) = 'dim_salaries_data_confidentiel'
  AND lower(table_catalog) = 'database_dss'
  AND lower(table_schema) = 'analytics'
ORDER BY ORDINAL_POSITION
[13:47:19] Scan summary:
[13:47:19] 6/6 queries OK
[13:47:19]   1.my_postgres.dim_salaries_sportdatasolution.aggregation[0] [OK] 0:00:00.005693
[13:47:19]   3.my_postgres.fact_activites_sport_salaries.aggregation[0] [OK] 0:00:00.003715
[13:47:19]   5.my_postgres.dim_salaries_data_confidentiel.aggregation[0] [OK] 0:00:00.003748
[13:47:19]   2.my_postgres.dim_salaries_sportdatasolution.schema[dim_salaries_sportdatasolution] [OK] 0:00:00.029669
[13:47:19]   4.my_postgres.fact_activites_sport_salaries.schema[fact_activites_sport_salaries] [OK] 0:00:00.007647
[13:47:19]   6.my_postgres.dim_salaries_data_confidentiel.schema[dim_salaries_data_confidentiel] [OK] 0:00:00.004873
[13:47:19] 14/14 checks PASSED:
[13:47:19]     dim_salaries_sportdatasolution in my_postgres
[13:47:19]       row_count > 0 [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 161
[13:47:19]       Negative distances [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]       Hire date in the future [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]       Schema Check [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         schema_measured = [id_salarie text, nom text, prenom text, business_unit text, date_embauche date, contrat text, nb_conges_payes integer, moyen_deplacement text, distance_meters numeric, duration_seconds integer, sport_declare text]
[13:47:19]       missing_count(id_salarie) = 0 [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]     fact_activites_sport_salaries in my_postgres
[13:47:19]       row_count > 0 [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 747
[13:47:19]       Negative distances [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]       Activity start date in the future [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]       Schema Check [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         schema_measured = [id_activite text, id_salarie text, id_athlete text, sport_declare text, sport_type text, sport_info_dans_strava text, distance_parcourue numeric, date_debut date, date_et_heure_debut timestamp without time zone, temps_ecoule_secondes integer, commentaire_sportif text]
[13:47:19]       missing_count(id_activite) = 0 [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]       missing_count(id_salarie) = 0 [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]     dim_salaries_data_confidentiel in my_postgres
[13:47:19]       row_count > 0 [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 161
[13:47:19]       Negative salaries [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         check_value: 0
[13:47:19]       Schema Check [C:\Users\sebas\Documents\cours_openclassrooms\data_engineer\projet_12\soda_core_projet\checks.yml] [PASSED]
[13:47:19]         schema_measured = [id_salarie text, date_naissance date, salaire_brut numeric, adresse_domicile text, latitude numeric, longitude numeric, latitude_travail numeric, longitude_travail numeric]
[13:47:19] All is good. No failures. No warnings. No errors.

Scan Soda terminé avec succès.

```
À noter qu'avec Python en version supérieure à 3.11, il est nécessaire d'installer la librairie `setuptools` en tapant dans l'environnement la commande `python -m pip install --upgrade setuptools`




## 12. Orchestration du projet avec Kestra

### 12.1. Namespace
L'ensemble du projet est chargé dans Kestra.

- dossier `functions`
- dossier `scripts`
- dossier `soda_core_projet`
- dossier `sportdatasolution_dbt_projet`

![kestra_namespacesfiles.png](screenshots\kestra_namespacesfiles.png)

### 12.2. Stockage des secrets

Dans la version gratuite de Kestra, les secrets sont stockés dans le `KV Store` (dans la version entreprise de Kestra, les secrets sont stockés dans `Secrets`). Ils sont ensuite appelés dans les variables d'environnement.

![kestra_kvstrore.png](screenshots\kestra_kvstrore.png)

### 12.3. Flows Kestra

Plusieurs flows Kestra ont été créés et sont dépendants les uns des autres.

L'image ci-dessous montre la dépendance entre les flows:

![kestra_dependances_flows.png](screenshots\kestra_dependances_flows.png)


#### 12.3.1. flow_data_to_postgres

Ce flow automatise le chargement des données sources dans PostgreSQL.

Le flow se lance tous les jours à 5 h du matin grâce à un déclencheur planifié (cron: 0 5 * * *).

Il suit ces étapes :

1. Téléchargement des données : il récupère deux fichiers Excel hébergés sur S3, les données RH et les données sportives. Après chaque téléchargement, un message dans les logs confirme que le fichier a bien été récupéré.
2. Chargement dans PostgreSQL : un script Python tourne dans un conteneur Docker (requirements_projet_12:1.0) qui contient toutes les dépendances du projet. Le script reçoit les deux fichiers et la fonction load_data_psql, puis charge les données dans les tables raw.hr_data et raw.sportive_data.
3. Calcul des distances domicile-travail : il lance ensuite le sous-flow flow_distance_domicile_travail et attend qu'il se termine. Si ce sous-flow échoue, le flow principal est lui aussi marqué en échec.

Les identifiants de connexion à PostgreSQL (hôte, port, base, utilisateur, mot de passe) ne sont pas écrits dans le code. Ils sont lus dans le KV Store de Kestra avec kv(), ce qui protège les informations sensibles.
```
id: flow_data_to_postgres
namespace: data_engineer.team

triggers:
  - id: daily
    type: io.kestra.plugin.core.trigger.Schedule
    cron: 0 5 * * * # relance le flow tous les jours à 5h du matin
tasks:
  - id: download_hr_data
    type: io.kestra.plugin.core.http.Download
    uri: "https://s3.eu-west-1.amazonaws.com/course.oc-static.com/projects/922_Data+Engineer/1039_P12/Donne%CC%81es+RH.xlsx"

  - id: hr_data_present
    type: io.kestra.plugin.core.log.Log
    message: "Données RH récupérées avec succès : {{ outputs.download_hr_data.uri }}"

  - id: download_sportive_data
    type: io.kestra.plugin.core.http.Download
    uri: "https://s3.eu-west-1.amazonaws.com/course.oc-static.com/projects/922_Data+Engineer/1039_P12/Donne%CC%81es+Sportive.xlsx"

  - id: sportive_data_present
    type: io.kestra.plugin.core.log.Log
    message: "Données sportives récupérées avec succès : {{ outputs.download_sportive_data.uri }}"

  - id: load_data_to_postgresql
    type: io.kestra.plugin.scripts.python.Script
    containerImage: requirements_projet_12:1.0    
    inputFiles:
      hr_data.xlsx: "{{ outputs.download_hr_data.uri }}"
      sportive_data.xlsx: "{{ outputs.download_sportive_data.uri }}"
      functions/load_data_postgres.py: "{{ read('functions/load_data_postgres.py') }}"
    env:
      PGHOST: "{{ kv('POSTGRES_HOST') }}"
      PGPORT: "{{ kv('POSTGRES_PORT') }}"
      PGDATABASE: "{{ kv('POSTGRES_DB') }}"
      PGUSER: "{{ kv('POSTGRES_USERNAME') }}"
      PGPASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"

    script: |
      import os
      import sys
      sys.path.insert(0, ".")
      from functions.load_data_postgres import load_data_psql
      
      # Format: postgresql+driver://username:password@host:port/database_name
      url = f"postgresql://{os.environ['PGUSER']}:{os.environ['PGPASSWORD']}@{os.environ['PGHOST']}:{os.environ['PGPORT']}/{os.environ['PGDATABASE']}"

      load_data_psql('hr_data.xlsx',url,'raw','hr_data')
      load_data_psql('sportive_data.xlsx',url,'raw','sportive_data')

  - id: run_ingestion_distance_domicile
    type: io.kestra.plugin.core.flow.Subflow
    flowId: flow_distance_domicile_travail
    namespace: data_engineer.team
    wait: true
    transmitFailed: true
```



#### 12.3.2. flow_distance_domicile_travail

Ce flow calcule la distance et le temps de trajet entre le domicile de chaque salarié et son lieu de travail. Il n'a pas de déclencheur : c'est un sous-flow, lancé par le flow principal `flow_data_to_postgres` une fois les données RH chargées dans PostgreSQL.

Il ne contient qu'une tâche, qui exécute le script Python `distance_domicile_travail.py`. Ce script tourne dans un conteneur Docker basé sur l'image requirements_projet_12:1.0, qui contient toutes les dépendances du projet. Avec namespaceFiles, Kestra ajoute au conteneur le script et le dossier functions/, qui regroupe les fonctions communes au projet.
Le script reçoit sa configuration par des variables d'environnement :

1. la connexion à PostgreSQL, pour lire les adresses des salariés et enregistrer les résultats ;
2. la clé de l'API Google Maps, qui sert à calculer les distances et les durées de trajet ;
3. l'adresse de l'entreprise, qui sert de point d'arrivée..

Ces valeurs sensibles ne sont pas écrites dans le code. Elles sont lues dans le KV Store de Kestra avec kv().

Ces distances servent ensuite à appliquer la règle de la prime : la distance domicile-travail ne doit pas dépasser 15 km pour la marche ou la course, et 25 km pour le vélo et les autres moyens de déplacement.
```
id: flow_distance_domicile_travail
namespace: data_engineer.team

tasks:
  - id: distance_domicile_travail
    type: io.kestra.plugin.scripts.python.Commands  
    containerImage: requirements_projet_12:1.0
    taskRunner:
      type: io.kestra.plugin.scripts.runner.docker.Docker
    namespaceFiles:
      enabled: true
      include:
        - "scripts/distance_domicile_travail.py"
        - "functions/**"
    env:
      POSTGRES_HOST: "{{ kv('POSTGRES_HOST') }}"
      POSTGRES_PORT: "{{ kv('POSTGRES_PORT') }}"
      POSTGRES_DB: "{{ kv('POSTGRES_DB') }}"
      POSTGRES_USER: "{{ kv('POSTGRES_USERNAME') }}"
      POSTGRES_PASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"
      GOOGLE_MAPS_API_KEY: "{{kv('GOOGLE_MAPS_API_KEY')}}"
      ADRESSE_TRAVAIL: "{{kv('ADRESSE_TRAVAIL')}}"

    commands:
      - python scripts/distance_domicile_travail.py
```

#### 12.3.3. flow_generation_data_strava

Ce flow  génère des activités sportives au format Strava et les envoie dans Redpanda, la plateforme de streaming compatible Kafka.

Il n'a qu'une tâche : elle exécute le script Python strava_data_generator.py dans un conteneur Docker basé sur l'image requirements_projet_12:1.0, qui contient toutes les dépendances du projet. Avec namespaceFiles, Kestra place dans le conteneur les fichiers du namespace, donc le script et les fonctions communes.

Le paramètre networkMode est important : il fait tourner le conteneur dans le même réseau Docker que Redpanda. Sans lui, le script ne pourrait pas joindre les trois brokers (redpanda-0, redpanda-1, redpanda-2) indiqués dans KAFKA_BOOTSTRAP_SERVERS.
Le script reçoit sa configuration par des variables d'environnement :

- la connexion à PostgreSQL, pour lire les salariés et leurs identifiants Strava ;
- les identifiants Redpanda, pour publier les activités ;
- la variable DEV : quand elle vaut TRUE, le script simule des activités au lieu d'utiliser de vraies données Strava.

Comme dans les autres flows, les valeurs sensibles ne sont pas écrites dans le code. Elles sont lues dans le KV Store de Kestra avec kv().

Les activités publiées sont ensuite lues par le consumer, qui les enregistre dans PostgreSQL et envoie les messages Slack.
```
id: flow_generation_data_strava
namespace: data_engineer.team

tasks:
  - id: strava_data_generator
    type: io.kestra.plugin.scripts.python.Commands  
    containerImage: requirements_projet_12:1.0
    taskRunner:
      type: io.kestra.plugin.scripts.runner.docker.Docker
      networkMode: redpanda-quickstart-multi-broker_redpanda_network #docker inspect redpanda-0(non du conteneur) permet de récupérer le networkMode de Redpanda. Le conteneur Kestra doit tourner dans le même network que Redpanda.
    namespaceFiles:
      enabled: true
    env:
      POSTGRES_HOST: "{{ kv('POSTGRES_HOST') }}"
      POSTGRES_PORT: "{{ kv('POSTGRES_PORT') }}"
      POSTGRES_DB: "{{ kv('POSTGRES_DB') }}"
      POSTGRES_USER: "{{ kv('POSTGRES_USERNAME') }}"
      POSTGRES_PASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"
      REDPANDA_USER: "{{kv('REDPANDA_USER')}}"
      REDPANDA_PASSWORD: "{{kv('REDPANDA_PASSWORD')}}"
      DEV: "{{kv('DEV')}}"
      KAFKA_BOOTSTRAP_SERVERS: "redpanda-0:9092,redpanda-1:9092,redpanda-2:9092"

    commands:
      - python scripts/strava_data_generator.py
```

#### 12.3.4. flow_transfert_data_strava_to_postgres

Le rôle de ce flow est de lire les activités sportives publiées dans Redpanda et de les enregistrer dans PostgreSQL.
Il contient une seule tâche. Elle lance le script Python consumer_transfert_postgres.py dans un conteneur Docker créé à partir de l'image requirements_projet_12:1.0, qui contient toutes les dépendances du projet. Grâce à namespaceFiles et à la liste include, Kestra ne copie dans le conteneur que ce qui est nécessaire : le script et le dossier functions/, qui contient notamment la fonction de chargement dans PostgreSQL.

Le paramètre networkMode place le conteneur dans le même réseau Docker que Redpanda. Le script peut ainsi joindre les trois brokers (redpanda-0, redpanda-1, redpanda-2) indiqués dans KAFKA_BOOTSTRAP_SERVERS.

Le script reçoit sa configuration par des variables d'environnement :

- les identifiants Redpanda, pour s'abonner au topic et lire les activités ;
- la connexion à PostgreSQL, pour y écrire les activités reçues.

Comme dans les autres flows, les informations sensibles ne figurent pas dans le code. Elles sont lues dans le KV Store de Kestra avec kv().

Ce flow est le maillon entre le générateur Strava et l'entrepôt de données. Les activités qu'il enregistre sont ensuite transformées par dbt, puis affichées dans Power BI.
```
id: flow_transfert_data_strava_to_postgres
namespace: data_engineer.team

tasks:
  - id: consumer_transfert_postgres
    type: io.kestra.plugin.scripts.python.Commands  
    containerImage: requirements_projet_12:1.0
    taskRunner:
      type: io.kestra.plugin.scripts.runner.docker.Docker
      networkMode: redpanda-quickstart-multi-broker_redpanda_network #docker inspect redpanda-0(non du conteneur) permet de récupérer le networkMode de Redpanda. Le conteneur Kestra doit tourner dans le même network que Redpanda.
    namespaceFiles:
      enabled: true
      include:
        - "functions/**"
        - "scripts/consumer_transfert_postgres.py"
    env:
      POSTGRES_HOST: "{{ kv('POSTGRES_HOST') }}"
      POSTGRES_PORT: "{{ kv('POSTGRES_PORT') }}"
      POSTGRES_DB: "{{ kv('POSTGRES_DB') }}"
      POSTGRES_USER: "{{ kv('POSTGRES_USERNAME') }}"
      POSTGRES_PASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"
      REDPANDA_USER: "{{kv('REDPANDA_USER')}}"
      REDPANDA_PASSWORD: "{{kv('REDPANDA_PASSWORD')}}"
      KAFKA_BOOTSTRAP_SERVERS: "redpanda-0:9092,redpanda-1:9092,redpanda-2:9092"
      
    commands:
      - python scripts/consumer_transfert_postgres.py
```

#### 12.3.5. flow_notifications_slack

Ce flow lit les activités sportives publiées dans Redpanda et envoie un message personnalisé sur Slack pour féliciter les salariés.

Le flow contient une seule tâche. Elle lance le script Python consumer_notifs_slack.py dans un conteneur Docker créé à partir de l'image requirements_projet_12:1.0, qui contient toutes les dépendances du projet. Grâce à namespaceFiles et à la liste include, Kestra copie dans le conteneur seulement le script et le dossier functions/. Ce dossier contient le prompt et le modèle LLM, la mise en forme des données et l'envoi du message Slack.

Le paramètre networkMode place le conteneur dans le même réseau Docker que Redpanda. Le script peut ainsi joindre les trois brokers indiqués dans KAFKA_BOOTSTRAP_SERVERS.

Le script reçoit sa configuration par des variables d'environnement :

- les identifiants Redpanda, pour lire les activités ;
- la connexion à PostgreSQL, pour retrouver les informations sur les salariés ;
- le token du bot Slack, le canal de publication et ID_SLACK_STATUS ;
- l'adresse d'Ollama (OLLAMA_HOST), le serveur qui fait tourner le modèle de langage local chargé de rédiger le texte des messages. Le conteneur ollama_projet_12 doit être démarré et accessible depuis le réseau du flow. Sinon, le script ne peut pas générer les messages.

Comme dans les autres flows, les informations sensibles ne figurent pas dans le code. Elles sont lues dans le KV Store de Kestra avec kv().

Un message n'est envoyé que pour un salarié connu, et seulement si le sport de l'activité correspond à celui qu'il a déclaré aux RH.
```
id: flow_notifications_slack
namespace: data_engineer.team

tasks:
  - id: consumer_notifs_slack
    type: io.kestra.plugin.scripts.python.Commands  
    containerImage: requirements_projet_12:1.0
    taskRunner:
      type: io.kestra.plugin.scripts.runner.docker.Docker
      networkMode: redpanda-quickstart-multi-broker_redpanda_network #docker inspect redpanda-0(non du conteneur) permet de récupérer le networkMode de Redpanda. Le conteneur Kestra doit tourner dans le même network que Redpanda.
    namespaceFiles:
      enabled: true
      include:
        - "functions/**"
        - "scripts/consumer_notifs_slack.py"
    env:
      POSTGRES_HOST: "{{ kv('POSTGRES_HOST') }}"
      POSTGRES_PORT: "{{ kv('POSTGRES_PORT') }}"
      POSTGRES_DB: "{{ kv('POSTGRES_DB') }}"
      POSTGRES_USER: "{{ kv('POSTGRES_USERNAME') }}"
      POSTGRES_PASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"
      ID_SLACK_STATUS: "{{kv('ID_SLACK_STATUS')}}"
      REDPANDA_USER: "{{kv('REDPANDA_USER')}}"
      REDPANDA_PASSWORD: "{{kv('REDPANDA_PASSWORD')}}"
      SLACK_BOT_TOKEN: "{{kv('SLACK_BOT_TOKEN')}}"
      CHANNEL: "{{kv('CHANNEL')}}"
      KAFKA_BOOTSTRAP_SERVERS: "redpanda-0:9092,redpanda-1:9092,redpanda-2:9092"
      OLLAMA_HOST: "http://ollama_projet_12:11434" # correspond au host du conteneur ollama_projet_12. Ce conteneur doit être lancé pour pouvoir communiquer avec Kestra via le script consumer_notifs_slack.py.
    commands:
      - python scripts/consumer_notifs_slack.py
```

#### 12.3.6. flow_pipeline_global

C'est le flow chef d'orchestre : il lance dans le bon ordre tous les autres flows du projet, de l'ingestion des données jusqu'aux notifications Slack. Il ne contient aucun traitement lui-même. Chaque tâche appelle un sous-flow avec Subflow.

Le pipeline suit six étapes :

1. run_ingestion_data_rh lance flow_data_to_postgres, qui charge les données RH et sportives dans PostgreSQL et calcule les distances domicile-travail. Avec wait: true, le pipeline attend la fin de cette étape avant de continuer. Avec transmitFailed: true, une erreur à ce stade arrête tout le pipeline.

2. run_generation_data_strava lance le générateur d'activités Strava, qui publie des activités simulées dans Redpanda.

3. run_transfert_data_strava_to_postgres lance le consommateur qui lit ces activités dans Redpanda et les enregistre dans PostgreSQL.


Ces deux flows sont lancés avec wait: false. Kestra les démarre sans attendre leur fin, ils fonctionnent donc en parallèle : le générateur produit des activités pendant que le consommateur les enregistre.

4. wait_for_ingestion fait une pause d'une minute (PT1M au format ISO-8601). Ce délai laisse le temps aux premières activités d'arriver dans PostgreSQL avant les transformations.

5. run_dbt lance flow_run_dbt, qui construit le modèle en étoile avec dbt puis lance les contrôles de qualité Soda. Le pipeline attend la fin de cette étape (wait: true) et échoue si elle échoue (transmitFailed: true).

6. run_notifications_slack lance en arrière-plan (wait: false) le consommateur qui envoie sur Slack des messages de félicitations pour les activités sportives.


Ce flow permet ainsi de lancer toute la chaîne de données en une seule exécution. 

```
id: flow_pipeline_global
namespace: data_engineer.team

tasks:
  - id: run_ingestion_data_rh
    type: io.kestra.plugin.core.flow.Subflow
    flowId: flow_data_to_postgres
    namespace: data_engineer.team
    wait: true
    transmitFailed: true
  
  - id: run_generation_data_strava
    type: io.kestra.plugin.core.flow.Subflow
    flowId: flow_generation_data_strava
    namespace: data_engineer.team
    wait: false

  - id: run_transfert_data_strava_to_postgres
    type: io.kestra.plugin.core.flow.Subflow
    flowId: flow_transfert_data_strava_to_postgres
    namespace: data_engineer.team
    wait: false

  - id: wait_for_ingestion # il s'agit d'attendre avant de lancer dbt
    type: io.kestra.plugin.core.flow.Sleep
    duration: "PT1M"   # format ISO-8601 : PT1M = 1 minute

  - id: run_dbt
    type: io.kestra.plugin.core.flow.Subflow
    flowId: flow_run_dbt
    namespace: data_engineer.team
    wait: true
    transmitFailed: true

  - id: run_notifications_slack
    type: io.kestra.plugin.core.flow.Subflow
    flowId: flow_notifications_slack
    namespace: data_engineer.team
    wait: false
     
```

#### 12.3.7. flow_run_dbt

Ce flow transforme chaque jour les données brutes chargées dans PostgreSQL en un modèle prêt pour l'analyse, puis lance les contrôles de qualité.

Grâce au déclencheur Schedule, il démarre tous les jours à 6h, soit une heure après le flow de chargement des données RH et sportives, programmé à 5h. Les transformations travaillent donc sur des données à jour.

Le flow contient deux tâches :

1. run_dbt lance la commande dbt build dans un conteneur Docker créé à partir de l'image requirements_projet_12:1.0. Avec namespaceFiles et include, Kestra copie dans le conteneur seulement le projet dbt sportdatasolution_dbt_projet. La commande dbt build crée les modèles du schéma en étoile et exécute les tests définis dans les fichiers YAML. Les options --project-dir et --profiles-dir indiquent à dbt où se trouvent le projet et le fichier profiles.yml. Ce fichier utilise les variables d'environnement de connexion à PostgreSQL, lues dans le KV Store de Kestra avec kv().

2. run_soda lance le sous-flow flow_soda_core_projet, qui contrôle la qualité des données avec Soda Core. Avec wait: true, le flow attend la fin des contrôles avant de se terminer. Avec transmitFailed: true, un échec des contrôles Soda fait aussi échouer le flow principal, ce qui permet de déclencher une alerte.

Le bloc en commentaire test_fail sert à tester l'alerte Slack. Une fois activé, il fait échouer volontairement le flow pour vérifier que la notification d'erreur est bien envoyée.
```
id: flow_run_dbt
namespace: data_engineer.team

triggers:
  - id: daily
    type: io.kestra.plugin.core.trigger.Schedule
    cron: 0 6 * * * # relance le flow tous les jours à 6h du matin
tasks:
  - id: run_dbt
    type: io.kestra.plugin.dbt.cli.DbtCLI
    containerImage: requirements_projet_12:1.0
    taskRunner:
      type: io.kestra.plugin.scripts.runner.docker.Docker
    namespaceFiles: 
      enabled: true
      include:
        - "sportdatasolution_dbt_projet/**"
    env:
      POSTGRES_HOST: "{{ kv('POSTGRES_HOST') }}"
      POSTGRES_PORT: "{{ kv('POSTGRES_PORT') }}"
      POSTGRES_DB: "{{ kv('POSTGRES_DB') }}"
      POSTGRES_USER: "{{ kv('POSTGRES_USERNAME') }}"
      POSTGRES_PASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"
    commands:
      - dbt build --project-dir sportdatasolution_dbt_projet --profiles-dir sportdatasolution_dbt_projet
      
  - id: run_soda
    type: io.kestra.plugin.core.flow.Subflow
    flowId: flow_soda_core_projet
    namespace: data_engineer.team
    wait: true
    transmitFailed: true

  #- id: test_fail
    #type: io.kestra.plugin.core.execution.Fail
    #errorMessage: "Test d'alerte Slack"
```

#### 12.3.8. flow_soda_core_projet

Ce flow vérifie la qualité des données stockées dans PostgreSQL avec Soda Core.

Il n'a pas de déclencheur propre. Il est lancé comme sous-flow par flow_run_dbt, juste après les transformations dbt. Les contrôles portent donc sur les données qui viennent d'être mises à jour.

Le flow contient une seule tâche, tests_soda. Elle s'exécute dans un conteneur Docker créé à partir de l'image requirements_projet_12:1.0. Grâce à namespaceFiles et include, Kestra copie dans le conteneur seulement le dossier soda_core_projet, qui contient la configuration, les règles de contrôle et le script de lancement.

Avant le script, l'étape beforeCommands installe soda-core-postgres, le connecteur de Soda pour PostgreSQL, ainsi que setuptools, dont Soda a besoin. Le script run_soda.py lance ensuite le scan de qualité sur la base.

Les informations de connexion à PostgreSQL arrivent par des variables d'environnement. Comme dans les autres flows, elles sont lues dans le KV Store de Kestra avec kv() et ne figurent pas dans le code.

Si un contrôle échoue, le flow échoue aussi. Comme flow_run_dbt le lance avec transmitFailed: true, cet échec fait échouer le flow principal, ce qui permet de déclencher une alerte.
```
id: flow_soda_core_projet
namespace: data_engineer.team

tasks:
  - id: tests_soda
    type: io.kestra.plugin.scripts.python.Commands  
    containerImage: requirements_projet_12:1.0
    taskRunner:
      type: io.kestra.plugin.scripts.runner.docker.Docker
    namespaceFiles:
      enabled: true
      include:
        - "soda_core_projet/**"
    beforeCommands:
    - pip install soda-core-postgres setuptools
    env:
      POSTGRES_HOST: "{{ kv('POSTGRES_HOST') }}"
      POSTGRES_PORT: "{{ kv('POSTGRES_PORT') }}"
      POSTGRES_DB: "{{ kv('POSTGRES_DB') }}"
      POSTGRES_USER: "{{ kv('POSTGRES_USERNAME') }}"
      POSTGRES_PASSWORD: "{{ kv('POSTGRES_PASSWORD') }}"

    commands:
      - python soda_core_projet/run_soda.py
```

### 12.4. Flow Kestra alertes

Ce flow surveille tous les flows du projet et envoie une alerte sur Slack dès que l'un d'eux échoue.

Le flow est placé dans le namespace system, qui sert aux flows techniques de supervision. Il reste ainsi séparé des flows de traitement de données du namespace data_engineer.team.

Il ne se lance pas à heure fixe. Il réagit à des événements grâce au déclencheur listen_failures de type Flow. Ce déclencheur suit les exécutions de tous les flows du namespace data_engineer.team et démarre le flow d'alerte chaque fois que l'une d'elles se termine avec l'état FAILED. Il couvre donc l'ingestion, dbt, Soda, les consommateurs Redpanda et le pipeline global, sans qu'il faille configurer une alerte dans chacun.

Le flow contient une seule tâche, send_alert. Elle utilise le plugin SlackExecution pour publier sur Slack un message qui résume l'exécution en échec : nom du flow, état, durée et lien vers l'exécution dans Kestra. L'identifiant de cette exécution est transmis par le déclencheur avec {{ trigger.executionId }}. L'URL du webhook Slack est lue dans le KV Store de Kestra avec kv(), donc elle n'apparaît pas dans le code. Après la création de l'app Slack en Incoming Webhooks elle se récupère incoming webhooks et est une URL du type https://hooks.slack.com/services/XXX/YYY/ZZZ.

Ce flow complète le paramètre transmitFailed: true des autres flows : quand un contrôle Soda échoue, l'erreur remonte jusqu'au flow principal, et l'équipe reçoit aussitôt une alerte sur Slack. La tâche test_fail, en commentaire dans flow_run_dbt, sert justement à vérifier que ce mécanisme fonctionne.

```
id: alerte_slack_echecs
namespace: system

triggers:
  - id: listen_failures
    type: io.kestra.plugin.core.trigger.Flow
    dependsOn:
      - namespace: data_engineer.team
        states:
          - FAILED

tasks:
  - id: send_alert
    type: io.kestra.plugin.slack.notifications.SlackExecution
    url: "{{ kv('SLACK_WEBHOOK') }}"
    executionId: "{{ trigger.executionId }}"

```


## 13. PowerBI 

### 13.1. Les comptes PowerBI 

Les étapes ci-dessous décrivent comment créer un compte PowerBI pour un profil restreint et un profil complet (c'est en lien avec les autorisations dans la base de données avec la création des rôles et profils)

1. Libérer les identifiants mémorisés

Power BI garde un seul jeu d'identifiants par source (serveur + base). Dans Power BI Desktop, allez dans Fichier > Options et paramètres > Paramètres de la source de données (c'est le chemin indiqué par Microsoft pour changer la méthode d'authentification). Puis : 
microsoft

Onglet Autorisations globales.

Sélectionnez localhost:5435;database_dss.

Modifier les autorisations, puis sous « Informations d'identification », Modifier. On peut aussi supprimer les identifiants avec « Effacer les autorisations ». 


À refaire avant chaque changement de compte.

2. Créer le rapport « Restreint »
Accueil > Obtenir les données > Base de données PostgreSQL.

Serveur localhost:5435, base database_dss, mode Importer (comme dans votre capture), puis OK.

Dans la fenêtre d'identifiants, onglet Base de données : utilisateur profil_powerbi_restreint et son mot de passe.

Dans le Navigateur, cochez uniquement : dim_business_units, dim_calendar, dim_contracts, dim_donnees_strava, dim_id_strava, dim_salaries_sportdatasolution, dim_sports, fact_activites_sport_salaries. Puis Charger.

Enregistrez sous vu_profil_restreint.pbix.

4. Créer le rapport « Complet »

Refaites l'étape 1, puis l'étape 2 avec profil_powerbi_complet. Cochez en plus dim_salaries_data_confidentiel, puis enregistrez sous vu_profil_complet.pbix.



### 13.2. Architecture de la base de données vue du profil complet

![schema_database.png](screenshots\schema_database.png)

Pour le profil restreint, il y a juste la table `dim_salaries_data_confidentiel` qui n'est pas présente.

### 13.3 Création de modélisations et de mesures

Étape 1 : Créer des seuils modifiables:

Onglet Modélisation → Nouveau paramètre → Plage numérique.

Premier paramètre :<br>
Nom : Seuil Marche (km)<br>
Type de données : Nombre entier<br>
Minimum : 0, Maximum : 100, Incrément : 1, Par défaut : 15<br>
Cochez Ajouter un segment à cette page<br>
Répétez l'opération pour Seuil Velo (km), avec 25 par défaut.<br>

Power BI crée pour chaque paramètre une table, un segment (curseur) et une mesure Seuil Marche (km) Valeur / Seuil Velo (km) Valeur.

Faire de même pour le pourcentage de la prime.

Étape 2 : Créer la mesure de contrôle

Onglet Accueil → Nouvelle mesure, puis collez ce code:
```
Statut Declaration = 
VAR DistanceKm = MAX ( 'analytics dim_salaries_sportdatasolution'[distance_meters] ) / 1000
VAR Moyen      = SELECTEDVALUE ( 'analytics dim_salaries_sportdatasolution'[moyen_deplacement])
VAR SeuilMarche = [Valeur Seuil Marche (km)]
VAR SeuilVelo   = [Valeur Seuil Velo (km)]
RETURN
SWITCH (
    TRUE (),
    ISBLANK ( Moyen ), BLANK (),
    Moyen = "Marche/running" && DistanceKm > SeuilMarche, "Anomalie",
    Moyen = "Vélo/Trottinette/Autres" && DistanceKm > SeuilVelo, "Anomalie",
    NOT ( Moyen IN { "Marche/running", "Vélo/Trottinette/Autres" } ), "hors prime",
    "OK"
)
```

Pour compter le nombre d'anomalies:

```
Nb Anomalies =
COUNTROWS (
    FILTER (
        VALUES ( 'analytics dim_salaries_sportdatasolution'[id_salarie]),
        [Statut Declaration] = "Anomalie"
    )
)
```

Créer la mesure de la prime transport:

```
Prime Transport = 
VAR PrimePourcentage = [Valeur Pourcentage Prime (%)] / 100
VAR Moyen = SELECTEDVALUE ( 'analytics dim_salaries_sportdatasolution'[moyen_deplacement] )
VAR SalaireBrut = MAX ( 'analytics dim_salaries_data_confidentiel'[salaire_brut] )
RETURN
IF (
    Moyen IN { "Marche/running", "Vélo/Trottinette/Autres" } && [Statut Declaration] = "OK",
    SalaireBrut * PrimePourcentage
)

```

Pour calculer le total des primes:

```
Total Primes =
COALESCE (
    SUMX (
        VALUES ( 'analytics dim_salaries_data_confidentiel'[id_salarie] ),
        [Prime Transport]
    ),
    0
)
```

Pour le total des salaires bruts:

```
Total Salaires Bruts = 
SUM ( 'analytics dim_salaries_data_confidentiel'[salaire_brut] )
```

Pour les jours de bien-être:
```
Journées bien-être = 
VAR AnneeCible       = [Valeur Année]
VAR NbActivitesMini  = [Valeur Seuil nb activités sportives]
VAR JoursParSalarie  = [Valeur Jours Bien-Etre]
RETURN
SUMX (
    VALUES ( 'analytics fact_activites_sport_salaries'[id_salarie] ),
    VAR NbActivitesValides =
        COUNTROWS (
            FILTER (
                CALCULATETABLE (
                    'analytics fact_activites_sport_salaries',
                    'analytics dim_calendar'[year] = AnneeCible
                ),
                'analytics fact_activites_sport_salaries'[sport_declare]
                    = 'analytics fact_activites_sport_salaries'[sport_info_dans_strava]
            )
        )
    RETURN
        IF ( NbActivitesValides >= NbActivitesMini, JoursParSalarie, 0 ))
```
Pour avoir uniquement les activités en cohérence avec les sports déclarés:

```
Activités cohérentes = 
VAR AnneeCible       = [Valeur Année]
RETURN
CALCULATE(
    DISTINCTCOUNT( 'analytics fact_activites_sport_salaries'[id_activite] ),
    'analytics dim_calendar'[year] = AnneeCible,
    FILTER(
        'analytics fact_activites_sport_salaries',        
        'analytics fact_activites_sport_salaries'[sport_declare]
            = 'analytics fact_activites_sport_salaries'[sport_info_dans_strava]
    )
)
```
Activités valides par employé:
```
Nb activités valides =
VAR AnneeCible = [Valeur Année]
RETURN
CALCULATE(
    COUNTROWS( 'analytics fact_activites_sport_salaries' ),
    'analytics dim_calendar'[year] = AnneeCible,
    FILTER(
        'analytics fact_activites_sport_salaries',
        'analytics fact_activites_sport_salaries'[sport_declare]
            = 'analytics fact_activites_sport_salaries'[sport_info_dans_strava]
    )
)

```
Salarié avec jours bien-être:
```
Salariés avec jours bien-être =
COUNTROWS(
    FILTER(
        VALUES( 'analytics dim_salaries_data_confidentiel'[id_salarie] ),
        [Nb activités valides] >= [Valeur Seuil nb activités sportives]
    )
)
```

Salarié sans jours bien-être:

```
Salariés sans jours bien-être =
COUNTROWS(
    FILTER(
        VALUES( 'analytics dim_salaries_data_confidentiel'[id_salarie] ),
        [Nb activités valides] < [Valeur Seuil nb activités sportives]
    )
)
```

### 13.4 Dashboard

**Carte avec les domiciles des employés**

![PowerBI_carte_domicile.png](screenshots\PowerBI_carte_domicile.png)

**Dashboard pour le calcul de la prime**

![PowerBI_declaration_prime.png](screenshots\PowerBI_declaration_prime.png)

**Dashboard pour le calcul des journées bien-être**

![PowerBI_journees_bien_etre.png](screenshots\PowerBI_journees_bien_etre.png)

## 14. Grafana

![dashboard_grafana.png](screenshots\dashboard_grafana.png)

L'image ci-dessous présente l'interface d'édition d'un panneau.

![dashboard_grafana_edit.png](screenshots\dashboard_grafana_edit.png)

Les métriques suivantes sont calculées et représentées sur le dashboard:

- **Tâches en cours sur les workers** : sum(kestra_worker_running_count)
- **Volumes: nombre d'exécutions** : sum(increase(kestra_executor_execution_started_count_total{}[1h]))
- **Etat des exécutions (SUCCESS, FAILED, WARNING...)** : sum by (state) (increase(kestra_executor_execution_end_count_total{}[24h]))
- **Nombre d'échecs** : sum(increase(kestra_executor_execution_end_count_total{state="FAILED"}[24h]))
- **Durée moyenne d'exécution (en secondes)** : sum(rate(kestra_executor_execution_duration_seconds_sum{}[1h]))/sum(rate(kestra_executor_execution_duration_seconds_count{}[1h]))

## Architecture du projet

```
projet_12:.
│   .env                              # Variables d'environnement (identifiants, hôtes, ports)
│   .gitignore                        # Fichiers exclus du suivi Git
│   Dockerfile                        # Image Docker des scripts Python
│   notebook_projet_12.ipynb          # Notebook d'exploration et de tests du projet
│   PowerBI_vu_profil_complet.pbix    # Rapport Power BI avec accès aux données confidentielles
│   PowerBI_vu_profil_restreint.pbix  # Rapport Power BI sans données confidentielles
│   requirements.txt                  # Dépendances Python
│
├───functions                         # Fonctions réutilisables par les scripts
│       formatage_texte.py            # Mise en forme des données d'activité pour le LLM
│       google_maps_interrogation.py  # Appels à l'API Google Maps (calcul de distances)
│       llm_message_slack.py          # Prompt et modèle Ollama pour générer les messages
│       load_data_postgres.py         # Chargement d'un DataFrame dans PostgreSQL
│       message_slack.py              # Envoi de messages sur Slack
│       __init__.py                   # Fait du dossier un package Python
│
├───kestra_docker_compose
│       docker-compose.yml            # Déploiement de Kestra (orchestration des pipelines)
│
├───ollama_docker_compose
│       compose.yml                   # Déploiement d'Ollama (serveur LLM local)
│
├───postgres_docker_compose
│   │   .env                          # Identifiants du conteneur PostgreSQL
│   │   compose.yml                   # Déploiement de PostgreSQL
│   │
│   ├───postgres_data                 # Volume de stockage persistant de la base
│   └───script_creation_roles_postgres
│           script_debud_db_admin.sql # Script de débogage pour l'administrateur de la base
│           setup_roles.sql           # Création des rôles et des droits d'accès
│           verification_roles.sql    # Contrôle des rôles et permissions attribués
│
├───prometheus
│       prometheus.yml                # Configuration du monitoring (cibles à surveiller)
│
├───redpanda-quickstart               # Cluster Redpanda (streaming compatible Kafka)
│   │   commandes_utiles.txt          # Aide-mémoire des commandes rpk / Docker
│   │
│   └───docker-compose
│       │   bootstrap.yml             # Configuration initiale du cluster (utilisateurs, SASL)
│       │   docker-compose.yml        # Déploiement des brokers et de la console Redpanda
│       │   generate-profiles.yaml    # Génération des profils de connexion rpk
│       │   rpk-profile.yaml          # Profil de connexion de l'outil rpk
│       │   transactions-schema.json  # Exemple de schéma fourni par le quickstart
│       │   transactions.md           # Documentation de l'exemple du quickstart
│       │
│       ├───config                    # Fichiers de configuration de Redpanda
│       └───transform                 # Exemple de transformation de données (WebAssembly)
│               go.mod                # Dépendances du module Go
│               go.sum                # Sommes de contrôle des dépendances Go
│               README.adoc           # Documentation de la transformation
│               regex.wasm            # Transformation compilée en WebAssembly
│               transform.go          # Code source de la transformation
│               transform.yaml        # Configuration de déploiement de la transformation
│
├───scripts                           # Scripts principaux du pipeline
│       consumer_notifs_slack.py      # Consumer qui génère et envoie les messages Slack
│       consumer_transfert_postgres.py# Consumer qui stocke les activités Strava dans PostgreSQL
│       distance_domicile_travail.py  # Calcul des distances domicile-travail des salariés
│       strava_data_generator.py      # Générateur d'activités Strava simulées (producer)
│
├───soda_core_projet                  # Contrôles de qualité des données avec Soda
│   │   .env                          # Identifiants de connexion pour Soda
│   │   CACHED                        # Fichier parasite (sortie de build Docker), à supprimer
│   │   checks.yml                    # Règles de qualité à vérifier
│   │   compose.yml                   # Déploiement du conteneur Soda
│   │   configuration.yml             # Connexion de Soda à PostgreSQL
│   │   Dockerfile                    # Image Docker de Soda
│   │   run_soda.py                   # Lancement des scans et export des rapports
│   │
│   └───reports
│           soda_scan_20261201_134718.txt  # Rapport d'un scan de qualité
│
├───sportdatasolution_dbt_projet      # Projet dbt de transformation des données
│   │   .gitignore                    # Fichiers dbt exclus de Git
│   │   .user.yml                     # Identifiant utilisateur local de dbt
│   │   dbt_project.yml               # Configuration générale du projet dbt
│   │   profiles.yml                  # Connexion de dbt à PostgreSQL
│   │   README.md                     # Documentation du projet dbt
│   │
│   ├───analyses                      # Requêtes d'analyse ponctuelles (vide)
│   ├───logs                          # Journaux d'exécution de dbt
│   ├───macros                        # Fonctions SQL réutilisables (vide)
│   ├───models
│   │   ├───intermediate              # Couche de jointures et de préparation
│   │   │       int_activites_sport_salaries_unified.sql  # Regroupement des activités sportives
│   │   │
│   │   ├───marts                     # Tables finales (modèle en étoile) pour Power BI
│   │   │       dim_business_units.sql             # Dimension des unités métiers
│   │   │       dim_calendar.sql                   # Dimension calendrier
│   │   │       dim_contracts.sql                  # Dimension des types de contrat
│   │   │       dim_donnees_strava.sql             # Dimension des activités Strava
│   │   │       dim_id_strava.sql                  # Correspondance salarié / compte Strava
│   │   │       dim_salaries_data_confidentiel.sql # Salariés avec données sensibles
│   │   │       dim_salaries_sportdatasolution.sql # Salariés sans données sensibles
│   │   │       dim_sports.sql                     # Dimension des sports
│   │   │       fact_activites_sport_salaries.sql  # Table de faits des activités sportives
│   │   │       schema.yml                         # Documentation et tests des modèles
│   │   │
│   │   └───staging                   # Nettoyage des données brutes
│   │           stg_donnees_rh_confidentiel.sql     # Données RH sensibles
│   │           stg_donnees_rh_non_confidentiel.sql # Données RH non sensibles
│   │           stg_donnees_strava.sql              # Activités Strava brutes
│   │           stg_id_salarie_id_strava.sql        # Lien salarié / Strava
│   │           stg_sport_types_strava.sql          # Référentiel des sports Strava
│   │           __sources.yml                       # Déclaration des tables sources
│   │
│   ├───seeds                         # Référentiels CSV chargés en base par dbt
│   │       business_units.csv        # Liste des unités métiers
│   │       calendar.csv              # Calendrier
│   │       contract_types.csv        # Types de contrat
│   │       id_salarie_id_strava.csv  # Correspondance salarié / Strava
│   │       sport_types_strava.csv    # Sports Strava et libellés français
│   │
│   ├───snapshots                     # Historisation des données (vide)
│   ├───target                        # Fichiers compilés générés par dbt
│   └───tests                         # Tests de données personnalisés (vide)
└───venv_projet                       # Environnement virtuel Python


```python

```
