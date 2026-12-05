# Sport Data Solution — pipeline de données RH & sport / HR & sport data pipeline

> **Documentation — Français / English.** 

## Sommaire (FR)

1. [Contexte et objectifs](#fr-contexte)
2. [Architecture](#fr-architecture)
3. [Stack technique](#fr-stack)
4. [Arborescence](#fr-arborescence)
5. [Prérequis et configuration](#fr-prerequis)
6. [Installation et lancement](#fr-install)
7. [Flux de données](#fr-flux)
8. [Modèle dbt](#fr-dbt)
9. [Règles métier](#fr-metier)
10. [Qualité des données](#fr-qualite)
11. [Sécurité et données personnelles](#fr-securite)
12. [Orchestration et monitoring](#fr-monitoring)
13. [Résultats et Power BI](#fr-powerbi)
14. [English](#en-context)

<a id="fr-contexte"></a>
## 1. Contexte et objectifs

Sport Data Solution est un POC visant à tester la faisabilité d’avantages liés à l’activité sportive des salariés, à identifier les données nécessaires et à estimer l’impact financier. La cible est un pipeline de bout en bout : ingestion RH et sportive, simulation/streaming d’activités de type Strava, stockage, transformations, contrôles, orchestration, notifications et restitution.

Les données RH et sportives sont décrites dans le notebook comme provenant de classeurs Excel récupérés par Kestra. Le générateur Strava est une simulation ; la collecte réelle auprès de Strava n’est pas finalisée dans le notebook. Le périmètre est donc un prototype et non un système de rémunération ou de gestion RH prêt à être mis en production.

<a id="fr-architecture"></a>
## 2. Architecture

```mermaid
flowchart LR
  RH[Classeur RH + déclarations sportives] --> K[Kestra : téléchargement / ingestion]
  K --> RAW[(PostgreSQL : schéma raw)]
  GEN[Producteur Python : simulation Strava] --> RP[Redpanda / topic Kafka-compatible]
  RP --> CP[Consumer : transfert PostgreSQL]
  CP --> RAW
  RP --> CS[Consumer de notifications]
  RAW --> MAP[Google Maps Routes / géocodage]
  MAP --> RAW
  RAW --> DBT[dbt : staging → intermediate → marts]
  SEED[Seeds CSV] --> DBT
  DBT --> AN[(PostgreSQL : schéma analytics)]
  AN --> SODA[Soda Core : checks]
  K --> DBT
  K --> SODA
  CS --> LLM[Ollama / qwen2.5:3b]
  LLM --> SLACK[Slack]
  AN --> PBI[Power BI : profils complet et restreint]
  K --> PROM[Prometheus] --> GRAF[Grafana]
```

Redpanda expose l’API Kafka. Le topic utilisé par les scripts est `import_donnees_strava` ; les deux consommateurs disposent de groupes distincts. PostgreSQL conserve les tables brutes dans `raw` et les modèles de restitution dans `analytics`. Kestra orchestre les traitements documentés. Prometheus collecte les métriques Kestra et Grafana peut les visualiser.


<a id="fr-stack"></a>
## 3. Stack technique

- **Docker / Docker Compose** : environnement local pour les services.
- **Redpanda** : broker de messages compatible Kafka ; client Python `confluent-kafka`, SASL/SCRAM documenté.
- **PostgreSQL** : stockage `raw` et `analytics`, rôles et privilèges dédiés.
- **Python** : génération d’activités, consommateurs, fonctions partagées et scripts d’ingestion.
- **Kestra** : workflows YAML, exécutions planifiées et dépendances entre sous-flows.
- **dbt Core + adaptateur Postgres** : seeds, modèles SQL, contrats et tests.
- **Soda Core v3 (`soda-core-postgres`)** : contrôles déclaratifs dans `checks.yml`.
- **Ollama avec `qwen2.5:3b`** : génération locale de textes de notification.
- **Slack** : canal de notifications d’activité et alerte d’échec Kestra.
- **Google Maps Routes API et géocodage** : distances/durées domicile-travail et coordonnées.
- **Prometheus et Grafana** : collecte et visualisation des métriques de Kestra.
- **Power BI** : tableaux de bord et vues d’accès différenciées.

Versions observées dans le notebook : Python 3.12, dbt Core 1.12.7, dbt-postgres 1.11.0 et Soda Core 3.5.6. Les images Docker `latest` sont mentionnées à plusieurs endroits : épinglez les versions avant tout déploiement reproductible.

<a id="fr-arborescence"></a>
## 4. Arborescence commentée

Arborescence synthétisée d’après le notebook ; elle peut différer du dépôt réel. Les répertoires vides/générés ne sont pas tous représentés.

```text
projet_12/
├── .env                         # variables locales : ne pas versionner
├── .gitignore
├── Dockerfile                   # image pour scripts Python
├── requirements.txt
├── notebook_projet_12.ipynb     # notes et démonstration du POC
├── PowerBI_vu_profil_complet.pbix
├── PowerBI_vu_profil_restreint.pbix
├── functions/                   # code partagé : Slack, Ollama, Maps, chargement SQL, formatage
├── scripts/
│   ├── strava_data_generator.py
│   ├── consumer_transfert_postgres.py
│   ├── consumer_notifs_slack.py
│   └── distance_domicile_travail.py
├── redpanda-quickstart/docker-compose/  # configuration Redpanda et Console
├── postgres_docker_compose/      # compose, données persistantes, setup_roles.sql
├── kestra_docker_compose/        # compose Kestra
├── ollama_docker_compose/        # compose Ollama et téléchargement du modèle
├── prometheus/prometheus.yml
├── soda_core_projet/             # checks.yml, configuration.yml, run_soda.py, rapports
└── sportdatasolution_dbt_projet/
    ├── dbt_project.yml
    ├── profiles.yml               # config locale ; protéger ou utiliser env vars
    ├── seeds/                     # sports, correspondances, calendrier, BU, contrats
    └── models/
        ├── staging/               # vues de préparation et sources raw
        ├── intermediate/          # jointure des activités avec RH et sport déclaré
        └── marts/                 # dimensions et table de faits pour Power BI
```

Le notebook liste aussi des répertoires dbt `analyses`, `macros`, `snapshots`, `tests`, `logs` et `target`. `target`, les journaux et rapports sont des sorties générées. Le dossier `postgres_data` est un volume persistant et ne doit pas être traité comme du code source.

<a id="fr-prerequis"></a>
## 5. Prérequis et configuration

### Prérequis

- Docker Engine/Desktop avec Docker Compose ; ressources locales suffisantes pour les conteneurs PostgreSQL, Redpanda, Kestra et Ollama.
- Python 3.12 conseillé, environnement virtuel et `requirements.txt` du dépôt.
- Accès à PostgreSQL et aux interfaces locales Redpanda Console, Kestra, Prometheus et Grafana.
- Espace/app Slack avec autorisations bot adaptées, clé Google Maps Routes API avec facturation activée et restrictions appropriées.
- dbt Core avec `dbt-postgres`, et Soda Core v3 avec `soda-core-postgres`.
- Données RH/sportives sources et référentiels/identifiants cohérents avec les seeds.

### Variables d’environnement

Configurer les noms ci-dessous dans `.env` ou dans le KV Store de Kestra, selon le processus. **Aucune valeur ne doit être copiée depuis le notebook ni commitée.** Les noms peuvent varier entre les processus : les alias de base de données réellement utilisés sont indiqués ensemble.

| Nom | Utilisation |
|---|---|
| `POSTGRES_DB` | Base cible (et alias `PGDATABASE` dans une tâche d’ingestion) |
| `POSTGRES_USER`, `POSTGRES_USERNAME` | Compte PostgreSQL local/scripts et alias utilisé par certaines tâches Kestra/dbt |
| `POSTGRES_PASSWORD` | Secret PostgreSQL |
| `POSTGRES_HOST`, `POSTGRES_PORT` | Hôte et port PostgreSQL |
| `REDPANDA_USER`, `REDPANDA_PASSWORD` | Authentification au broker |
| `KAFKA_BOOTSTRAP_SERVERS` | Brokers Kafka-compatible ; un défaut local est codé dans les scripts |
| `GOOGLE_MAPS_API_KEY` | Clé Routes/géocodage |
| `ADRESSE_TRAVAIL` | Adresse de l’établissement cible |
| `SLACK_BOT_TOKEN`, `CHANNEL` | Jeton de bot et identifiant du canal cible |
| `SLACK_WEBHOOK` | Webhook utilisé pour l’alerte Kestra |
| `OLLAMA_HOST` | URL du serveur Ollama accessible depuis les tâches |
| `ID_SLACK_STATUS` | Active le chemin de notification basé sur l’identifiant Slack individuel |
| `DEV` | Bascule du générateur vers le mode de données simulées |
| `SODA_DATA_SOURCE`, `SODA_CONFIG`, `SODA_CHECKS` | Paramètres Soda optionnels ; des valeurs de repli existent dans le script |

Kestra utilise également ces clés KV (noms uniquement) : `POSTGRES_USERNAME`, les variables PostgreSQL ci-dessus, `REDPANDA_USER`, `REDPANDA_PASSWORD`, `GOOGLE_MAPS_API_KEY`, `ADRESSE_TRAVAIL`, `SLACK_BOT_TOKEN`, `CHANNEL`, `SLACK_WEBHOOK`, `OLLAMA_HOST`, `ID_SLACK_STATUS` et `DEV`, en fonction des flows. Vérifier chaque flow et fournir uniquement les clés requises à celui-ci.

<a id="fr-install"></a>
## 6. Installation et lancement pas à pas

Les noms des répertoires de Compose ci-dessous viennent de l’arborescence documentée. Adapter les chemins et réseaux à votre dépôt et à votre système. Vérifier les fichiers Compose avant le démarrage ; ne pas réutiliser des identifiants de démonstration trouvés dans des notes.

1. **Cloner/ouvrir le dépôt et créer l’environnement Python.** Depuis la racine :
   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows PowerShell : .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Préparer les secrets et rôles.** Créer un `.env` local non versionné, compléter les clés requises ci-dessus et remplacer tout secret par défaut. Configurer le KV Store de Kestra. Démarrer PostgreSQL depuis `postgres_docker_compose/`, vérifier le port exposé, créer la base et les schémas requis, puis exécuter `script_creation_roles_postgres/setup_roles.sql` selon le contexte. Ne pas rendre les schémas confidentiels accessibles par défaut.
   ```bash
   cd postgres_docker_compose
   docker compose up -d
   ```
3. **Démarrer Redpanda et créer le topic.** Lancer la Compose fournie dans `redpanda-quickstart/docker-compose/`, vérifier que les listeners/brokers sont joignables depuis les scripts et depuis Kestra, configurer l’authentification, puis créer le topic `import_donnees_strava` avec les outils Redpanda/Kafka. Les scripts contiennent un défaut local pour les brokers, à remplacer dans les environnements non locaux.
4. **Démarrer Ollama.** Lancer le Compose dans `ollama_docker_compose/`, s’assurer que le serveur est sur un réseau accessible au consumer et à Kestra, puis vérifier que le modèle `qwen2.5:3b` est téléchargé. Configurer `OLLAMA_HOST` pour le nom DNS/port du conteneur depuis les tâches.
5. **Configurer Kestra.** Démarrer `kestra_docker_compose/` sur un réseau Docker joignant les services nécessaires. Configurer son stockage/référentiel et ses identifiants de façon sécurisée, puis importer les flows documentés. Vérifier les chemins `namespaceFiles`, l’image `requirements_projet_12:1.0` (à construire si elle est encore utilisée) et les variables KV avant exécution.
6. **Installer/configurer dbt.** Dans le venv, installer les dépendances dbt nécessaires (`dbt-core`, `dbt-postgres`) si elles ne figurent pas dans `requirements.txt`. Vérifier que `profiles.yml` lit les variables d’environnement et pointe vers PostgreSQL/schema `analytics`. Puis :
   ```bash
   dbt debug --project-dir sportdatasolution_dbt_projet --profiles-dir sportdatasolution_dbt_projet
   dbt build --project-dir sportdatasolution_dbt_projet --profiles-dir sportdatasolution_dbt_projet
   ```
   `dbt build` charge les seeds, construit les modèles et exécute les tests selon la configuration. Exécuter la création des rôles avant le build si les grants dbt sont actifs.
7. **Lancer Soda.** Installer `soda-core-postgres` (la version v3 est celle documentée), renseigner `soda_core_projet/configuration.yml` via variables, puis :
   ```bash
   python soda_core_projet/run_soda.py
   ```
   Le script produit un rapport horodaté dans `soda_core_projet/reports/` et retourne une erreur si le scan échoue.
8. **Tester ingestion et streaming.** Démarrer le flow d’ingestion RH/sportive, le flow de distance domicile-travail, puis le générateur en mode simulation. Vérifier le topic et les données brutes. Démarrer le consumer de transfert vers PostgreSQL et le consumer de notification, après ingestion des correspondances RH et sport Strava. Attention : les consumers sont des processus continus, décrits en flows distincts.
9. **Exécuter le pipeline global.** Lancer `flow_pipeline_global` et inspecter les exécutions/tâches. Le notebook décrit notamment l’ingestion planifiée quotidiennement à 05:00 et dbt à 06:00 ; ces horaires sont à vérifier dans les flows réellement importés.
10. **Démarrer le monitoring et la restitution.** Connecter Prometheus au endpoint métrique Kestra (`/prometheus`, cible configurée dans `prometheus.yml`), puis ajouter Prometheus comme source Grafana. Connecter Power BI à PostgreSQL avec le profil d’accès correspondant.

Les fichiers de données sources sont identifiés dans le notebook par leurs noms de tables et leur origine HTTP, mais ne sont pas fournis avec le notebook téléversé. Les URL, chemins internes, ports, réseau Docker et dépendances doivent être validés dans le dépôt avant lancement.

<a id="fr-flux"></a>
## 7. Flux de données

1. **Ingestion RH/sportive** : un flow Kestra télécharge les fichiers Excel RH et déclarations sportives puis utilise une fonction partagée de chargement vers `raw.hr_data` et `raw.sportive_data`.
2. **Enrichissement trajet** : `distance_domicile_travail.py` lit les adresses RH, appelle Google Routes pour obtenir distance et durée, calcule aussi des coordonnées, puis écrit les résultats dans `raw.hr_data_adresses`. L’adresse de travail est paramétrée.
3. **Production Strava simulée** : `strava_data_generator.py` sérialise des événements JSON et les publie dans `import_donnees_strava`. Les données comportent notamment identifiant activité, identifiant athlète, sport Strava, distance, durée, date de début et commentaire éventuel.
4. **Deux traitements consommateurs** : `consumer_transfert_postgres.py` lit le topic et ajoute les événements à `raw.donnees_strava_raw`. `consumer_notifs_slack.py` lit également les événements, rapproche l’athlète des identifiants RH, compare le sport déclaré et le type Strava, sollicite Ollama pour formuler le texte et envoie la notification Slack lorsque les conditions du code sont remplies. La logique documentée archive aussi les informations de notification/réponse dans `raw.messages_slack` ; vérifier l’implémentation du dépôt.
5. **Transformations et contrôles** : dbt transforme `raw` en vues de staging, modèle intermédiaire et marts dans `analytics`. Le flow dbt déclenche Soda après la construction.
6. **Consommation** : Power BI interroge les marts PostgreSQL. Kestra alimente l’historique des exécutions ; Prometheus/Grafana servent au suivi technique.

**Simulation — détails utiles :** dans le code, `DEV=TRUE` active le chemin synthétique. La branche documentée génère d’abord un historique de 10 000 activités sur 365 jours, puis boucle à raison de 100 activités par jour. Une description narrative du notebook mentionne ailleurs un volume de 100 activités en mode développement et une période de dates différente : ces deux indications ne concordent pas totalement. Les valeurs de distance/durée sont des générateurs de démonstration et ne sont pas des critères validés par Strava ou les règles d’éligibilité. Si `DEV` n’est pas `TRUE`, le notebook indique que la récupération via l’API Strava reste à implémenter.

<a id="fr-dbt"></a>
## 8. Modèle dbt

Les sources déclarées incluent `raw.donnees_strava_raw`, `raw.hr_data`, `raw.sportive_data`, `raw.messages_slack` et `raw.hr_data_adresses`.

- **Seeds CSV** : `sport_types_strava.csv` (correspondance libellé interne/type Strava et seuils), `id_salarie_id_strava.csv`, `business_units.csv`, `contract_types.csv` et `calendar.csv`.
- **Staging** : vues nettoyant/castant les champs des activités, séparant RH confidentiel/non confidentiel, normalisant la relation salarié–Strava et préparant le référentiel des sports.
- **Intermediate** : `int_activites_sport_salaries_unified` rapproche activités, salarié, identifiant Strava, sport déclaré et type Strava. Le notebook montre une jointure sur le sport déclaré et une sélection des événements compatibles.
- **Marts** : dimensions `dim_business_units`, `dim_calendar`, `dim_contracts`, `dim_donnees_strava`, `dim_id_strava`, `dim_salaries_data_confidentiel`, `dim_salaries_sportdatasolution`, `dim_sports` et la table de faits `fact_activites_sport_salaries`.

Le schéma de données prévoit des contrats de modèle dbt, clés primaires/étrangères, tests `unique`, `not_null` et relations. Plusieurs tables créent aussi des index dans les post-hooks. Les données sensibles — salaire, date de naissance, adresse et coordonnées — sont isolées dans `dim_salaries_data_confidentiel`. Le notebook documente l’usage de `dbt build` pour permettre une reconstruction après mise à jour des sources, seeds ou paramètres.

<a id="fr-metier"></a>
## 9. Règles métier documentées

### Prime transport

- Avantage envisagé : **5 % du salaire annuel brut** pour les salariés déclarant venir au bureau en pratiquant un mode actif : marche/course, vélo, trottinette ou autres modes associés dans les données.
- La distance domicile-travail sert à contrôler la déclaration. Plafond de cadrage : **15 km pour marche/course** et **25 km pour vélo, trottinette et autres**. Le tableau de bord rend les seuils modifiables ; ses valeurs par défaut sont 15 et 25 km. Une distance strictement supérieure au seuil est marquée `Anomalie`; les modes hors catégories actives ont le statut `hors prime`.
- La mesure Power BI calcule le montant par salaire brut × taux paramétrable (défaut métier documenté : 5 %) lorsque le mode est admissible et le statut `OK`.
- Le modèle RH valide le mode parmi les modalités documentées : transports en commun, véhicule thermique/électrique, marche/running, vélo/trottinette/autres.

### Journées bien-être

- Avantage envisagé : **5 jours par an**, pour au moins **15 activités sportives valides dans l’année**, en dehors du travail selon la note de cadrage.
- Les paramètres sont modifiables dans Power BI (seuil d’activités, nombre de jours, année cible). La mesure présentée compte les activités sur l’année dont le sport déclaré correspond au sport associé à l’activité, puis attribue le nombre de jours paramétré si le seuil est atteint.

### Vérification des sports et notifications

- Le consumer Slack ne traite que les activités associées à un athlète connu ; il récupère le salarié et son sport déclaré. Le chemin d’envoi décrit vérifie également que le sport déclaré est renseigné et que le type Strava correspond au sport de référence. `ID_SLACK_STATUS` active le recours aux identifiants Slack individuels si configurés.
- Les notifications sont des messages d’encouragement, personnalisés via le nom et l’activité par Ollama, puis adressés au canal/compte configuré.


<a id="fr-qualite"></a>
## 10. Qualité des données

Soda Core v3 contrôle notamment :

- tables non vides et identifiants requis non nuls ;
- absence de distances négatives pour les trajets et activités ;
- absence de dates d’embauche ou d’activité dans le futur ;
- types de colonnes attendus (dates notamment) ;
- salaires non négatifs.

dbt complète ces checks par les contrats de schéma, tests d’unicité, non-nullité, clés et relations entre dimensions/faits. Le notebook rapporte un scan d’exemple réussi : **14/14 checks passed** à la date présente dans l’extrait. C’est un résultat historique fourni par le notebook, pas une validation de la présente exécution ni une garantie sur d’autres données. Les seuils exacts de toutes les activités sportives doivent rester paramétrés et documentés dans les seeds.

<a id="fr-securite"></a>
## 11. Sécurité et données personnelles

Les données traitées peuvent inclure identité, adresse de domicile, coordonnées géographiques, date de naissance, salaire, informations de déplacement et activités sportives. Elles sont potentiellement sensibles dans le contexte RH et doivent être limitées au strict besoin métier.

Le notebook propose des rôles PostgreSQL distincts : `db_admin`, `db_lecteur`, `db_lecteur_restreint` et comptes de connexion liés aux profils Power BI. Le profil restreint ne doit pas obtenir `SELECT` sur `dim_salaries_data_confidentiel`; le profil complet y a accès selon l’autorisation configurée. Les grants dbt sont réappliqués lors des builds ; contrôler les privilèges après chaque changement de modèles.

Mesures indispensables avant usage réel :

- ne jamais committer `.env`, tokens, mots de passe, fichiers d’identifiants, dumps ou données RH ; stocker les secrets dans un gestionnaire adéquat/KV Kestra et appliquer rotation et moindre privilège ;
- remplacer les valeurs de démonstration et désactiver toute authentification de développement ; le notebook expose des exemples d’identifiants faibles et décrit un transport Redpanda `SASL_PLAINTEXT` sans TLS : ne pas réutiliser ces réglages en production, activer TLS/SASL_SSL, ACL et réseaux cloisonnés ;
- remplacer les images `latest`, sécuriser les ports/interfaces et éviter l’accès non authentifié aux ports de gestion/Prometheus ; ne pas monter le socket Docker ou exécuter Kestra en root en production sans analyse de risque ;
- séparer les données identifiantes/confidentielles des marts analytiques, restreindre les coordonnées et salaires, auditer les accès, réduire la rétention, minimiser les données envoyées à un LLM ou à Slack ;
- vérifier la base légale, la transparence auprès des salariés, la durée de conservation, les droits d’accès/rectification/effacement et l’évaluation de la nécessité d’une AIPD avec le DPO/conseil compétent. Le notebook n’établit pas la conformité RGPD ; ces recommandations ne sont pas un avis juridique.

<a id="fr-monitoring"></a>
## 12. Orchestration et monitoring

Kestra organise des flows pour l’ingestion RH, le calcul des distances, la génération Strava, le transfert vers PostgreSQL, les notifications Slack, dbt, Soda, le pipeline global et les alertes. Un flow de monitoring écoute les échecs et envoie une alerte Slack via webhook. Le notebook décrit l’ingestion quotidienne à 05:00 et un flow dbt quotidien à 06:00 ; confirmer les expressions de planification effectives dans Kestra.

Prometheus est configuré pour scraper le endpoint `/prometheus` de Kestra avec un intervalle d’exemple de 15 secondes. Grafana est connecté à Prometheus pour visualiser les métriques. La Console Redpanda peut servir au diagnostic des topics/consommateurs ; ce README ne prétend pas qu’un tableau de bord Redpanda complet est provisionné. Compléter avec alertes sur retard/absence de messages, échecs des tâches, erreurs Soda, capacité disque, santé PostgreSQL et disponibilité Ollama/Slack.

<a id="fr-powerbi"></a>
## 13. Résultats et Power BI

Deux rapports sont documentés : `PowerBI_vu_profil_restreint.pbix` (sans la dimension confidentielle) et `PowerBI_vu_profil_complet.pbix` (avec `dim_salaries_data_confidentiel`, sous autorisation). Le rapport comprend une carte des domiciles, une vue de contrôle des déclarations/prime, un indicateur de coût total des primes et un tableau de bord des journées bien-être/activités cohérentes. Les paramètres Power BI permettent d’ajuster seuils de trajet, taux de prime, année, nombre minimal d’activités et jours accordés.

L’impact financier est estimé via la somme des primes calculées et peut être recalculé après modification des taux, référentiels ou données en reconstruisant dbt puis en actualisant le rapport. **Ne pas distribuer le profil complet à des utilisateurs non autorisés.** Les résultats sont des calculs de POC, non une décision de paie validée.


---

<a id="en-context"></a>
# Sport Data Solution — HR & sport data pipeline

## Contents (EN)

1. [Context and objectives](#en-context)
2. [Architecture](#en-architecture)
3. [Technology stack](#en-stack)
4. [Repository layout](#en-layout)
5. [Prerequisites and configuration](#en-prerequisites)
6. [Step-by-step setup and run](#en-install)
7. [Data flow](#en-flow)
8. [dbt model](#en-dbt)
9. [Business rules](#en-rules)
10. [Data quality](#en-quality)
11. [Security and personal data](#en-security)
12. [Orchestration and monitoring](#en-monitoring)
13. [Results and Power BI](#en-powerbi)
14. [Français](#fr-contexte)

<a id="en-context"></a>
## 1. Context and objectives

Sport Data Solution is a proof of concept (POC) to assess the feasibility of employee sports-related benefits, identify the data needed, and estimate their financial impact. The target is an end-to-end pipeline: HR and sports data ingestion, Strava-like activity simulation/streaming, storage, transformations, checks, orchestration, notifications, and reporting.

The notebook describes HR and sports data as Excel workbooks fetched by Kestra. The Strava generator is a simulation; real collection from Strava is not completed in the notebook. This is therefore a prototype, not a production-ready HR or payroll system.

<a id="en-architecture"></a>
## 2. Architecture

```mermaid
flowchart LR
  HR[HR workbook + declared sports] --> K[Kestra: download / ingest]
  K --> RAW[(PostgreSQL: raw schema)]
  GEN[Python producer: Strava simulation] --> RP[Redpanda / Kafka-compatible topic]
  RP --> CP[Consumer: PostgreSQL transfer]
  CP --> RAW
  RP --> CS[Notification consumer]
  RAW --> MAP[Google Maps Routes / geocoding]
  MAP --> RAW
  RAW --> DBT[dbt: staging → intermediate → marts]
  SEED[CSV seeds] --> DBT
  DBT --> AN[(PostgreSQL: analytics schema)]
  AN --> SODA[Soda Core: checks]
  K --> DBT
  K --> SODA
  CS --> LLM[Ollama / qwen2.5:3b]
  LLM --> SLACK[Slack]
  AN --> PBI[Power BI: full and restricted profiles]
  K --> PROM[Prometheus] --> GRAF[Grafana]
```

Redpanda exposes the Kafka API. The scripts use topic `import_donnees_strava`; the two consumers have separate consumer groups. PostgreSQL stores raw tables in `raw` and reporting models in `analytics`. Kestra orchestrates the documented jobs. Prometheus scrapes Kestra metrics and Grafana can display them.


<a id="en-stack"></a>
## 3. Technology stack

- **Docker / Docker Compose**: local service environment.
- **Redpanda**: Kafka-compatible message broker; Python `confluent-kafka` client and documented SASL/SCRAM authentication.
- **PostgreSQL**: `raw` and `analytics` storage, with dedicated roles and privileges.
- **Python**: activity generator, consumers, shared functions, and ingestion scripts.
- **Kestra**: YAML workflows, scheduled executions, and sub-flow dependencies.
- **dbt Core + Postgres adapter**: seeds, SQL models, contracts, and tests.
- **Soda Core v3 (`soda-core-postgres`)**: declarative checks in `checks.yml`.
- **Ollama with `qwen2.5:3b`**: local generation of notification text.
- **Slack**: activity notifications and Kestra failure alerts.
- **Google Maps Routes API and geocoding**: home-to-work distance/duration and coordinates.
- **Prometheus and Grafana**: collection and visualisation of Kestra metrics.
- **Power BI**: dashboards and differentiated access views.

Versions observed in the notebook: Python 3.12, dbt Core 1.12.7, dbt-postgres 1.11.0, and Soda Core 3.5.6. Docker images tagged `latest` are mentioned in several places; pin versions before attempting reproducible deployment.

<a id="en-layout"></a>
## 4. Repository layout

Layout summarised from the notebook; it may differ from the actual repository. Empty/generated folders are not all shown.

```text
projet_12/
├── .env                         # local variables: do not commit
├── .gitignore
├── Dockerfile                   # Python scripts image
├── requirements.txt
├── notebook_projet_12.ipynb     # POC notes and demonstration
├── PowerBI_vu_profil_complet.pbix
├── PowerBI_vu_profil_restreint.pbix
├── functions/                   # shared Slack, Ollama, Maps, SQL-loading, formatting code
├── scripts/
│   ├── strava_data_generator.py
│   ├── consumer_transfert_postgres.py
│   ├── consumer_notifs_slack.py
│   └── distance_domicile_travail.py
├── redpanda-quickstart/docker-compose/  # Redpanda and Console configuration
├── postgres_docker_compose/      # compose, persistent data, setup_roles.sql
├── kestra_docker_compose/        # Kestra compose
├── ollama_docker_compose/        # Ollama compose and model download
├── prometheus/prometheus.yml
├── soda_core_projet/             # checks.yml, configuration.yml, run_soda.py, reports
└── sportdatasolution_dbt_projet/
    ├── dbt_project.yml
    ├── profiles.yml               # local configuration; protect or use environment variables
    ├── seeds/                     # sports, mappings, calendar, BU, contracts
    └── models/
        ├── staging/               # preparation views and raw sources
        ├── intermediate/          # join activities with HR and declared sports
        └── marts/                 # dimensions and fact table for Power BI
```

The notebook also lists dbt folders `analyses`, `macros`, `snapshots`, `tests`, `logs`, and `target`. `target`, logs, and reports are generated outputs. `postgres_data` is a persistent volume, not source code.

<a id="en-prerequisites"></a>
## 5. Prerequisites and configuration

### Prerequisites

- Docker Engine/Desktop with Docker Compose; sufficient local resources for PostgreSQL, Redpanda, Kestra, and Ollama containers.
- Python 3.12 recommended, a virtual environment, and the repository's `requirements.txt`.
- Access to PostgreSQL and the local Redpanda Console, Kestra, Prometheus, and Grafana interfaces.
- A Slack workspace/app with appropriate bot permissions; a Google Maps Routes API key with billing enabled and suitable restrictions.
- dbt Core with `dbt-postgres`, and Soda Core v3 with `soda-core-postgres`.
- Source HR/sports data and reference identifiers consistent with the seeds.

### Environment variables

Configure the names below in a local `.env` file or Kestra KV Store as appropriate. **Do not copy or commit any values from the notebook.** Names can differ across processes; database aliases used by the tasks are grouped together.

| Name | Purpose |
|---|---|
| `POSTGRES_DB` | Target database (and `PGDATABASE` alias in an ingestion task) |
| `POSTGRES_USER`, `POSTGRES_USERNAME` | PostgreSQL account for local/scripts and alias used by some Kestra/dbt tasks |
| `POSTGRES_PASSWORD` | PostgreSQL secret |
| `POSTGRES_HOST`, `POSTGRES_PORT` | PostgreSQL host and port |
| `REDPANDA_USER`, `REDPANDA_PASSWORD` | Broker authentication |
| `KAFKA_BOOTSTRAP_SERVERS` | Kafka-compatible brokers; a local default is in the scripts |
| `GOOGLE_MAPS_API_KEY` | Routes/geocoding key |
| `ADRESSE_TRAVAIL` | Target workplace address |
| `SLACK_BOT_TOKEN`, `CHANNEL` | Bot token and target channel identifier |
| `SLACK_WEBHOOK` | Webhook used for Kestra alerts |
| `OLLAMA_HOST` | Ollama server URL reachable by the tasks |
| `ID_SLACK_STATUS` | Enables the notification path based on individual Slack identifiers |
| `DEV` | Switches the generator to simulated data mode |
| `SODA_DATA_SOURCE`, `SODA_CONFIG`, `SODA_CHECKS` | Optional Soda settings; the script has fallbacks |

Kestra also uses the following KV keys (names only): `POSTGRES_USERNAME`, the PostgreSQL variables above, `REDPANDA_USER`, `REDPANDA_PASSWORD`, `GOOGLE_MAPS_API_KEY`, `ADRESSE_TRAVAIL`, `SLACK_BOT_TOKEN`, `CHANNEL`, `SLACK_WEBHOOK`, `OLLAMA_HOST`, `ID_SLACK_STATUS`, and `DEV`, depending on the flow. Review each flow and provide only the keys it needs.

<a id="en-install"></a>
## 6. Step-by-step setup and run

The Compose directory names below come from the documented repository tree. Adapt paths and networks to your repository and platform. Review Compose files before startup; do not reuse demonstration credentials found in notes.

1. **Open/clone the repository and create the Python environment.** From the root:
   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Prepare secrets and roles.** Create a local, untracked `.env`, fill in the required names above, and replace every default secret. Configure Kestra's KV Store. Start PostgreSQL from `postgres_docker_compose/`, check the exposed port, create the required database and schemas, and run `script_creation_roles_postgres/setup_roles.sql` as appropriate. Do not make confidential schemas available by default.
   ```bash
   cd postgres_docker_compose
   docker compose up -d
   ```
3. **Start Redpanda and create the topic.** Launch the Compose configuration in `redpanda-quickstart/docker-compose/`, ensure listeners/brokers are reachable from scripts and Kestra, configure authentication, then create topic `import_donnees_strava` with Redpanda/Kafka tools. The scripts contain a local broker default; override it outside local development.
4. **Start Ollama.** Launch the Compose configuration in `ollama_docker_compose/`, ensure the server is on a network accessible to the consumer and Kestra, and check that model `qwen2.5:3b` has been downloaded. Configure `OLLAMA_HOST` with the container DNS name/port as seen from the tasks.
5. **Configure Kestra.** Start `kestra_docker_compose/` on a Docker network connected to required services. Configure its repository/storage and credentials securely, then import the documented flows. Check `namespaceFiles` paths, the `requirements_projet_12:1.0` image (build it if still referenced), and KV variables before execution.
6. **Install/configure dbt.** In the virtual environment, install required dbt dependencies (`dbt-core`, `dbt-postgres`) if absent from `requirements.txt`. Check that `profiles.yml` reads environment variables and targets PostgreSQL/schema `analytics`. Then run:
   ```bash
   dbt debug --project-dir sportdatasolution_dbt_projet --profiles-dir sportdatasolution_dbt_projet
   dbt build --project-dir sportdatasolution_dbt_projet --profiles-dir sportdatasolution_dbt_projet
   ```
   `dbt build` loads seeds, builds models, and runs configured tests. Create roles before the build if dbt grants are enabled.
7. **Run Soda.** Install `soda-core-postgres` (v3 is documented), populate `soda_core_projet/configuration.yml` through environment variables, then run:
   ```bash
   python soda_core_projet/run_soda.py
   ```
   The script writes a timestamped report to `soda_core_projet/reports/` and raises an error when the scan fails.
8. **Test ingestion and streaming.** Run the HR/sports ingestion flow and home-to-work distance flow, then start the generator in simulation mode. Check the topic and raw data. Start the PostgreSQL transfer consumer and notification consumer after HR/Strava mappings are loaded. Note: consumers are continuous processes, documented in separate flows.
9. **Run the global pipeline.** Start `flow_pipeline_global` and inspect executions/tasks. The notebook describes HR ingestion scheduled daily at 05:00 and dbt daily at 06:00; verify the actual schedules in the imported flows.
10. **Start monitoring and reporting.** Point Prometheus at Kestra's metrics endpoint (`/prometheus`, as configured in `prometheus.yml`), then add Prometheus as a Grafana data source. Connect Power BI to PostgreSQL using the appropriate access profile.

Source data files are identified in the notebook by table names and HTTP origin, but were not included with the uploaded notebook. Validate URLs, internal paths, ports, Docker networks, and dependencies against the repository before running.

<a id="en-flow"></a>
## 7. Data flow

1. **HR/sports ingestion**: a Kestra flow downloads HR and sports-declaration Excel files and uses a shared loader to write `raw.hr_data` and `raw.sportive_data`.
2. **Commute enrichment**: `distance_domicile_travail.py` reads HR addresses, calls Google Routes for distance and duration, also obtains coordinates, and writes results to `raw.hr_data_adresses`. The workplace address is configured separately.
3. **Simulated Strava production**: `strava_data_generator.py` serialises JSON events and publishes to `import_donnees_strava`. Events include fields such as activity ID, athlete ID, Strava sport, distance, duration, start date, and optional comment.
4. **Two consumer processes**: `consumer_transfert_postgres.py` reads the topic and appends events to `raw.donnees_strava_raw`. `consumer_notifs_slack.py` also reads events, maps the athlete to HR identifiers, compares declared sport with Strava sport, asks Ollama to draft text, and sends a Slack notification when the code conditions are satisfied. The documented logic also archives notification/response information in `raw.messages_slack`; verify the repository implementation.
5. **Transformations and checks**: dbt transforms `raw` into staging views, an intermediate model, and marts in `analytics`. The dbt flow runs Soda after the build.
6. **Consumption**: Power BI queries PostgreSQL marts. Kestra holds execution history; Prometheus/Grafana provide technical monitoring.

**Simulation details:** in the code, `DEV=TRUE` enables the synthetic path. The documented branch first generates 10,000 activities across 365 days, then loops at 100 activities per day. Another narrative description in the notebook mentions 100 activities in development mode and a different date range; these statements do not fully agree. Distances/durations are demonstration generator values, not validated Strava values or eligibility rules. If `DEV` is not `TRUE`, the notebook says retrieval from the Strava API remains to be implemented.

<a id="en-dbt"></a>
## 8. dbt model

Declared sources include `raw.donnees_strava_raw`, `raw.hr_data`, `raw.sportive_data`, `raw.messages_slack`, and `raw.hr_data_adresses`.

- **CSV seeds**: `sport_types_strava.csv` (internal label/Strava type mapping and thresholds), `id_salarie_id_strava.csv`, `business_units.csv`, `contract_types.csv`, and `calendar.csv`.
- **Staging**: views cast/clean activity fields, separate confidential and non-confidential HR fields, normalise employee–Strava mappings, and prepare the sport reference.
- **Intermediate**: `int_activites_sport_salaries_unified` maps activities to employee, Strava ID, declared sport, and Strava type. The notebook shows a join on declared sport and selection of compatible events.
- **Marts**: dimensions `dim_business_units`, `dim_calendar`, `dim_contracts`, `dim_donnees_strava`, `dim_id_strava`, `dim_salaries_data_confidentiel`, `dim_salaries_sportdatasolution`, `dim_sports`, and fact table `fact_activites_sport_salaries`.

The data schema defines dbt model contracts, primary/foreign keys, `unique`, `not_null`, and relationship tests. Several tables also create indexes in post-hooks. Sensitive fields—salary, date of birth, address, and coordinates—are isolated in `dim_salaries_data_confidentiel`. The notebook documents `dbt build` to support rebuilding after source, seed, or parameter changes.

<a id="en-rules"></a>
## 9. Documented business rules

### Commuter benefit

- Proposed benefit: **5% of annual gross salary** for employees declaring an active way to commute: walking/running, cycling, scooter, or other modes grouped with these in the data.
- Home-to-work distance is used to validate the declaration. Brief thresholds: **15 km for walking/running** and **25 km for cycling, scooter, and other modes**. The dashboard makes the thresholds adjustable, with defaults of 15 and 25 km. A distance strictly above the threshold is labelled `Anomalie`; modes outside the active categories are `hors prime` (not eligible).
- The Power BI measure calculates gross salary × configurable rate (documented business default: 5%) when the mode is eligible and status is `OK`.
- The HR model validates commute mode against documented values: public transport, thermal/electric vehicle, walking/running, cycling/scooter/other.

### Well-being days

- Proposed benefit: **5 days per year**, for at least **15 valid sports activities in the year**, outside working hours according to the project brief.
- Power BI parameters can be changed (activity threshold, number of days, target year). The shown measure counts activities in the year whose declared sport matches the activity sport, then awards the configured number of days if the threshold is reached.

### Sport validation and notifications

- The Slack consumer processes only activities associated with a known athlete; it retrieves the employee and declared sport. The described send path also checks that a sport is declared and the Strava type matches the sport reference. `ID_SLACK_STATUS` enables using individual Slack identifiers when configured.
- Notifications are encouragement messages personalised with the employee name and activity by Ollama, then sent to the configured channel/account.


<a id="en-quality"></a>
## 10. Data quality

Soda Core v3 checks include:

- non-empty tables and required non-null identifiers;
- no negative commute or activity distances;
- no future hire or activity dates;
- expected column types (including dates);
- non-negative salaries.

 dbt complements these checks with schema contracts, uniqueness, non-null, key, and relationship tests across dimensions and facts. The notebook reports a successful example scan: **14/14 checks passed** at the date shown in the excerpt. This is a historical result from the notebook, not a validation of this run or a guarantee for other data. Exact thresholds for all sports activities should remain parameterised and documented in seeds.

<a id="en-security"></a>
## 11. Security and personal data

Data may include identity, home address, geographic coordinates, date of birth, salary, commute information, and sports activities. In an HR context these require careful handling and strict purpose limitation.

The notebook proposes separate PostgreSQL roles: `db_admin`, `db_lecteur`, `db_lecteur_restreint`, and login accounts linked to the Power BI profiles. The restricted profile must not have `SELECT` on `dim_salaries_data_confidentiel`; the full profile has access subject to configured permissions. dbt reapplies grants during builds; verify privileges after every model change.

Before real use:

- never commit `.env`, tokens, passwords, credential files, database dumps, or HR data; use an appropriate secrets manager/Kestra KV and enforce rotation and least privilege;
- replace demonstration values and disable development authentication; the notebook exposes weak example credentials and describes Redpanda transport as `SASL_PLAINTEXT` without TLS: do not reuse these settings in production—enable TLS/SASL_SSL, ACLs, and network segmentation;
- replace `latest` images, secure ports/interfaces, and avoid unauthenticated management/Prometheus ports; do not mount the Docker socket or run Kestra as root in production without risk review;
- separate identifying/confidential data from analytics marts, restrict coordinates and salary, audit access, limit retention, and minimise information sent to an LLM or Slack;
- validate legal basis, employee transparency, retention period, access/rectification/erasure rights, and whether a DPIA is needed with the DPO/qualified counsel. The notebook does not establish GDPR compliance; these recommendations are not legal advice.

<a id="en-monitoring"></a>
## 12. Orchestration and monitoring

Kestra coordinates flows for HR ingestion, commute distance, Strava generation, PostgreSQL transfer, Slack notifications, dbt, Soda, the global pipeline, and alerts. An alert flow listens for failures and sends a Slack alert via webhook. The notebook describes HR ingestion daily at 05:00 and dbt daily at 06:00; confirm the effective schedules in Kestra.

Prometheus is configured to scrape Kestra's `/prometheus` endpoint, with a 15-second example interval. Grafana connects to Prometheus to visualise metrics. Redpanda Console can help diagnose topics/consumers; this README does not claim that a complete Redpanda dashboard is provisioned. Consider alerts for lag/no messages, task failures, Soda errors, disk capacity, PostgreSQL health, and Ollama/Slack availability.

<a id="en-powerbi"></a>
## 13. Results and Power BI

Two reports are documented: `PowerBI_vu_profil_restreint.pbix` (without the confidential dimension) and `PowerBI_vu_profil_complet.pbix` (including `dim_salaries_data_confidentiel`, subject to permissions). The report includes a home-location map, declaration/benefit checks, a total benefit-cost metric, and a dashboard for well-being days/coherent activities. Power BI parameters can adjust commute thresholds, benefit rate, year, minimum activity count, and awarded days.

Financial impact is estimated from the sum of calculated benefits and can be recalculated after changes to rates, references, or data by rebuilding dbt and refreshing the report. **Do not share the full profile with unauthorised users.** These are POC calculations, not an approved payroll decision.

