# C2 — Topographie des données

## Projet DATA CORE — Omega Logistics



**Statut :** document de travail fondé sur l'inspection du dépôt et des traitements existants

**Version :** 1.0

**Périmètre :** sources, modèles, traitements, flux et modalités d'accès



---



## 1. Objectif et périmètre



Cette topographie présente les principales données exploitées dans le cadre du projet DATA CORE d'Omega Logistics. Elle identifie leurs origines, leurs formats, leurs structures, leurs transformations, leurs destinations et les modalités d'accès constatées dans le dépôt.



L'objectif est de disposer d'une vision cohérente du patrimoine de données nécessaire à la centralisation des informations opérationnelles, à leur exploitation analytique et à la préparation des usages IoT.



Cette cartographie s'appuie sur l'inspection des fichiers, des scripts Python, des API, des structures PostgreSQL, des scripts SQL et des documentations existantes.



Elle décrit l'implémentation pédagogique présente dans le dépôt. Elle ne constitue pas une preuve de déploiement industriel ni une validation définitive des règles métier.



## 2. Inventaire des sources de données



### 2.1. Données opérationnelles FluxPro



Les données opérationnelles sont fournies sous forme de fichiers CSV.



| Source | Volume observé | Description |

|---|---:|---|

| Entrepôts | 3 lignes | Référentiel des sites logistiques |

| Clients | 3 lignes | Référentiel initial des clients |

| Produits | 30 lignes | Référentiel des produits |

| Commandes | 1 400 lignes | Commandes enregistrées |

| Lignes de commande | 4 186 lignes | Détail des commandes et produits |

| Expéditions | 1 100 lignes | Données d'expédition |

| Stocks | 90 lignes | Observations de stock |



Les fichiers sont situés dans `dataset/data/`.



Le script `scripts/load_fluxpro.py` importe les sept fichiers dans PostgreSQL. Il vide les tables concernées avant de les recharger : ce traitement correspond à un rechargement complet et non à une synchronisation incrémentale.



Une limite est identifiée : les données d'expédition présentent 339 dates de livraison réelle manquantes. Les observations de stock sont limitées à 90 lignes et ne doivent pas être considérées comme un historique complet des stocks.



### 2.2. Fichiers clients hétérogènes



Trois sources clients sont présentes :



- **NordDrive** : fichier CSV utilisant le séparateur point-virgule, avec plusieurs formats de dates et un champ de poids unitaire.

- **FreshMarket** : fichier CSV utilisant la virgule, avec des intitulés de colonnes spécifiques et une information relative à la chaîne du froid.

- **MedioTex** : fichier CSV utilisant la virgule et une structure de colonnes différente.



Le script `scripts/normalize_clients.py` réalise les opérations suivantes :



1. lecture des fichiers avec leurs paramètres respectifs ;

2. harmonisation des noms et de l'ordre des colonnes ;

3. suppression des doublons détectés ;

4. normalisation des dates ;

5. conversion des quantités et des poids lorsque cela est possible ;

6. consolidation des trois sources ;

7. contrôle des doublons exacts entre sources ;

8. génération de `dataset/output/clients_consolides.csv`.



Le résultat comporte 4 178 lignes. Certaines informations restent absentes : 56 quantités et 2 739 poids unitaires. Ces valeurs ne sont pas remplacées arbitrairement par zéro.



### 2.3. Historique des expéditions



Le fichier historique contient 25 000 enregistrements couvrant la période du 1er janvier 2022 au 31 juillet 2026.



Il contient notamment des informations relatives aux clients, aux sites, aux catégories, aux dates, aux poids, aux coûts, aux délais et aux statuts d'expédition.



Les statuts observés sont :

- Livrée ;

- Retardée ;

- Incident.



Ces catégories permettent de construire des indicateurs de suivi logistique. Leur interprétation métier doit néanmoins rester cohérente avec les règles de calcul validées par l'entreprise. Le statut « Livrée » ne suffit pas, à lui seul, à démontrer le respect d'un engagement de livraison.



### 2.4. Données transport et TransFlow



Le dépôt contient une API Flask pédagogique simulant des ressources de transport.



Les données sont issues de fichiers JSON de démonstration :

- transporteurs ;

- tournées ;

- livraisons.



Les routes API permettent notamment de consulter les transporteurs, les tournées et les livraisons, avec des filtres et une pagination selon les ressources.



Le script `scripts/collect_transflow_api.py` collecte ces informations et produit `dataset/output/transflow_api.json`.



Cette API constitue une simulation locale de TransFlow et ne doit pas être présentée comme une connexion à un système TransFlow de production.



### 2.5. Portail transporteur



Un portail HTML pédagogique expose une liste de colis et des pages de détail.



Le script `scripts/scrape_transport_portal.py` :

- récupère la liste des colis ;

- extrait les numéros de suivi ;

- consulte les pages de détail ;

- collecte le statut, l'adresse de livraison, les horaires estimés et réels ainsi que la référence de tournée ;

- produit `dataset/output/transport_portal.json`.



La liste consultée correspond aux colis exposés par le portail. Elle ne garantit pas l'exhaustivité de toutes les livraisons.



Les adresses de livraison et les informations relatives aux personnes doivent faire l'objet d'une attention particulière concernant les accès et la conservation.



### 2.6. Données IoT



Quatre sources IoT batch sont présentes dans `dataset/data/iot/`.



| Source | Format | Volume observé | Informations principales |

|---|---|---:|---|

| Caméras de comptage | CSV | 432 lignes | Horodatage, entrepôt, zone, passages et sens |

| Capteurs de température | CSV | 2 592 lignes | Horodatage, entrepôt, zone, température et alerte |

| Géolocalisation flotte | CSV | 2 160 lignes | Horodatage, véhicule, latitude, longitude et vitesse |

| RFID | JSON | 3 000 enregistrements | Scan, palette, entrepôt, zone et référence produit |



Une cinquième source correspond au flux SSE de capteurs accessible par l'API Flask.



Les données de géolocalisation sont particulièrement sensibles : l'association d'un véhicule, d'une position et d'un horodatage peut permettre d'identifier indirectement un conducteur.



## 3. Glossaire métier



| Terme | Définition utilisée dans le projet |

|---|---|

| Client | Organisation destinataire des prestations logistiques |

| Entrepôt / site | Implantation logistique où sont gérés les stocks et les opérations |

| Produit / SKU | Référence permettant d'identifier un produit |

| Commande | Demande de préparation ou de livraison enregistrée pour un client |

| Ligne de commande | Détail d'un produit et de sa quantité au sein d'une commande |

| Expédition | Opération d'acheminement associée à une commande |

| Livraison | Remise ou tentative de remise des marchandises au destinataire |

| Tournée | Organisation d'un ensemble de livraisons sur un parcours |

| Transporteur | Prestataire chargé d'assurer le transport |

| Stock | Quantité observée d'un produit dans un entrepôt |

| Palette | Support logistique identifié et suivi, notamment par RFID |

| RFID | Technologie d'identification par radiofréquence utilisée pour suivre des objets ou supports |

| IoT | Internet des objets : équipements et capteurs produisant des données |

| Data Lake | Espace de stockage organisé en zones pour conserver et préparer différents types de données |

| Raw | Zone de conservation des données collectées à leur arrivée |

| Staging | Zone de contrôle et de préparation des données |

| Curated | Zone contenant les données préparées pour les usages ciblés |

| Pseudonymisation | Remplacement d'un identifiant direct par un identifiant pseudonyme, sans rendre automatiquement les données anonymes |

| KPI | Indicateur clé de performance utilisé pour le pilotage |



Les définitions sont opérationnelles et destinées à faciliter la compréhension commune du projet. Les règles métier définitives doivent être validées par les responsables concernés.



## 4. Modèle de données



### 4.1. Modèle relationnel opérationnel



Le schéma PostgreSQL `public` comprend notamment les tables suivantes :



- `clients`

- `entrepots`

- `produits`

- `commandes`

- `lignes_commande`

- `expeditions`

- `stocks`

- `clients_consolides`

- `historique_expeditions`

- `iot_camera_comptage`

- `iot_capteurs_temperature`

- `iot_geoloc_flotte`

- `iot_rfid_scans`



Huit relations par clés étrangères ont été identifiées dans le modèle opérationnel :



| Table porteuse | Référence |

|---|---|

| produits | clients |

| commandes | clients |

| commandes | entrepots |

| lignes_commande | commandes |

| lignes_commande | produits |

| expeditions | commandes |

| stocks | entrepots |

| stocks | produits |



Les relations techniques sont documentées dans le modèle relationnel existant. Les cardinalités métier et certaines règles de gestion restent à confirmer.



Les tables historiques et IoT ne disposent pas toutes de relations directes avec les référentiels opérationnels. La table `clients_consolides` est également distincte des relations du modèle opérationnel.



### 4.2. Modèle décisionnel



Le schéma `omega_bi` organise les données pour les analyses et le pilotage.



Il comprend notamment :



**Dimensions :**

- `dim_client`

- `dim_site`

- `dim_produit`

- `dim_temps`

- `dim_statut`

- `dim_sku`

- `dim_statut_commande`



**Tables de faits :**

- `fait_expedition_historique` : historique de 25 000 expéditions ;

- `fait_commande` : 4 186 lignes de commande ;

- `fait_stock` : 90 observations de stock.



Des vues KPI sont également disponibles pour les expéditions, les commandes, les statuts de commande et les stocks.



Le modèle SCD2 est préparé structurellement, mais la gestion effective de l'historique des changements de dimensions n'est pas encore démontrée.



Les modèles relationnel, MERISE et décisionnel sont détaillés dans les documents techniques existants.



## 5. Traitements des données



### 5.1. Import des données opérationnelles



Le script `scripts/load_fluxpro.py` charge les fichiers CSV dans PostgreSQL.



Le traitement effectue un rechargement complet des tables concernées par une opération de vidage puis de copie des données.



Il ne s'agit pas d'une alimentation incrémentale. Une exécution doit donc être maîtrisée pour éviter de remplacer des données qui auraient été ajoutées depuis la dernière importation.



### 5.2. Normalisation et consolidation des clients



Le script `scripts/normalize_clients.py` harmonise les trois formats clients et produit un fichier consolidé.



Les contrôles complémentaires sont réalisés par des scripts d'inspection et de détection des doublons présents dans `scripts/`.



Les données manquantes sont conservées lorsqu'aucune règle métier ne justifie leur remplacement.



### 5.3. Collecte des données de transport



Deux traitements distincts existent :



- collecte des ressources REST avec `scripts/collect_transflow_api.py` ;

- extraction des informations HTML avec `scripts/scrape_transport_portal.py`.



Les résultats sont stockés sous forme de fichiers JSON dans `dataset/output/`.



La collecte API utilise un en-tête d'authentification. Le scraping du portail ne présente pas de vérification de clé dans le code examiné.



### 5.4. Import RFID dans PostgreSQL



Le script `scripts/load_rfid.py` lit le fichier JSON RFID et insère les enregistrements dans la table `iot_rfid_scans`.



Cette voie d'importation PostgreSQL est distincte du pipeline Data Lake Raw, Staging et Curated.



### 5.5. Ingestion batch dans le Data Lake



Le script `bloc4/scripts/ingest_batch.py` copie les quatre sources IoT dans des répertoires Raw horodatés.



Il vérifie les empreintes SHA-256 des fichiers sources et des copies. Un manifeste décrit les fichiers collectés, leurs tailles, leurs formats et leurs empreintes.



Les quatre sources sont ensuite préparées par `prepare_staging.py`.



### 5.6. Préparation Staging batch



Le script `bloc4/scripts/prepare_staging.py` :

- vérifie les colonnes attendues ;

- contrôle les champs obligatoires ;

- normalise les horodatages ;

- contrôle les types et certaines plages de valeurs ;

- détecte les doublons fonctionnels ;

- sépare les enregistrements acceptés et rejetés ;

- produit un rapport de traitement.



Les rejets sont conservés dans un répertoire dédié.



### 5.7. Préparation Curated batch



Le script `bloc4/scripts/prepare_curated.py` copie les données caméra, température et RFID sans transformation.



Pour la géolocalisation, il remplace `vehicule_id` par `vehicule_pseudo`, calculé avec HMAC-SHA256 à partir d'une clé conservée dans `bloc4/.env`.



Aucune table de correspondance des identifiants n'est stockée par ce traitement.



Les coordonnées GPS et les horodatages sont toutefois conservés : la pseudonymisation ne constitue donc pas une anonymisation.



### 5.8. Ingestion et préparation du streaming



Le script `bloc4/scripts/ingest_stream.py` se connecte au flux SSE de l'API Flask et capture une fenêtre limitée de 20 secondes.



Les événements valides sont écrits au format JSONL dans Raw. Un manifeste conserve notamment le nombre d'événements, la durée, le statut et l'empreinte SHA-256.



Le script `prepare_streaming_staging.py` vérifie les événements, normalise les horodatages et sépare les événements acceptés et rejetés.



Enfin, `prepare_streaming_curated.py` remplace l'identifiant véhicule par son pseudonyme HMAC-SHA256 et produit un rapport avec une empreinte du fichier final.



Cette implémentation démontre un traitement de streaming sur une période de test, mais pas une ingestion permanente ou orchestrée en continu.



## 6. Cartographie synthétique des flux



| Origine | Traitement | Destination |

|---|---|---|

| CSV FluxPro | `load_fluxpro.py` | PostgreSQL, schéma public |

| CSV clients | `normalize_clients.py` | CSV consolidé puis exploitation PostgreSQL |

| API Flask TransFlow | `collect_transflow_api.py` | JSON dans `dataset/output/` |

| Portail transporteur | `scrape_transport_portal.py` | JSON dans `dataset/output/` |

| JSON RFID | `load_rfid.py` | PostgreSQL, table `iot_rfid_scans` |

| CSV/JSON IoT | `ingest_batch.py` | Data Lake Raw |

| Raw batch | `prepare_staging.py` | Data Lake Staging |

| Staging batch | `prepare_curated.py` | Data Lake Curated |

| API SSE | `ingest_stream.py` | Data Lake Raw Streaming |

| Raw Streaming | `prepare_streaming_staging.py` | Data Lake Staging Streaming |

| Staging Streaming | `prepare_streaming_curated.py` | Data Lake Curated Streaming |



Le système comprend donc plusieurs voies de collecte et de stockage. Toutes ne convergent pas automatiquement vers une même base ou un même traitement.



Le Data Lake du dépôt repose actuellement sur le système de fichiers local. Aucun déploiement d'un stockage objet de production n'est démontré.



## 7. Modalités d'accès constatées



| Ressource | Modalité technique constatée | Réserve |

|---|---|---|

| Fichiers CSV et JSON | Lecture par scripts Python | Accès lié aux droits du système de fichiers |

| PostgreSQL | Connexion via `psycopg` et paramètres d'environnement | Les privilèges effectifs des rôles restent à vérifier |

| API FastAPI Bloc 2 | En-tête `X-API-Key` | Deux clés BI et Data Science, sans permissions différenciées dans la route examinée |

| API Flask TransFlow | En-tête `X-API-Key` sur les routes API protégées | Clé pédagogique présente dans le code source |

| Portail transporteur | Consultation HTTP des pages HTML | Aucune authentification visible dans les routes examinées |

| Flux SSE | Connexion HTTP avec en-tête `X-API-Key` | Flux de démonstration local |

| Data Lake | Répertoires Raw, Staging et Curated | Pas de RBAC applicatif démontré |



L'API FastAPI utilise une session PostgreSQL configurée en lecture seule par défaut. Cela ne démontre pas à lui seul l'existence d'un rôle PostgreSQL dédié et limité aux seuls droits nécessaires.



Les modalités d'accès présentées sont celles observées dans le code. Elles ne constituent pas une validation complète des habilitations de production.



## 8. Qualité, traçabilité et volumes vérifiés



Les contrôles réalisés sur les traitements du Data Lake ont donné les résultats suivants :



| Pipeline | Enregistrements acceptés | Rejets |

|---|---:|---:|

| Caméra batch | 432 | 0 |

| Température batch | 2 592 | 0 |

| Géolocalisation batch | 2 160 | 0 |

| RFID batch | 3 000 | 0 |

| **Total batch** | **8 184** | **0** |

| Streaming SSE | 10 | 0 |



Les contrôles et les rapports permettent de suivre les exécutions et les rejets.



Les empreintes SHA-256 permettent de vérifier l'intégrité des fichiers selon les étapes où elles sont calculées.



Ces résultats correspondent aux exécutions de test vérifiées. Ils ne constituent pas une garantie de qualité permanente de toutes les données futures.



## 9. Sensibilité et gouvernance des données



Certaines catégories de données nécessitent une vigilance particulière :



- les noms et coordonnées des contacts ;

- les adresses de livraison ;

- les références de suivi des colis ;

- les identifiants des véhicules ;

- les positions GPS et les horodatages ;

- les données permettant de relier une activité à un conducteur ou à un membre du personnel.



La géolocalisation est classée comme confidentielle dans le catalogue du Data Lake en raison de son potentiel d'identification.



La pseudonymisation des identifiants véhicules constitue une mesure de réduction du risque, mais les coordonnées et horodatages restent présents.



Le registre RGPD existant constitue un inventaire technique préparatoire. Les finalités exactes, bases légales, responsables de traitement, destinataires, durées de conservation, droits des personnes et éventuelle nécessité d'une analyse d'impact restent à valider par les responsables compétents.



Les durées de conservation et les habilitations du catalogue ne doivent pas être considérées comme définitivement approuvées.



## 10. Limites et points à confirmer



Les points suivants restent à approfondir :



1. Validation des cardinalités et des règles métier des modèles relationnels.

2. Confirmation des propriétaires fonctionnels de chaque source.

3. Définition des règles de gestion des données manquantes et des anomalies.

4. Mise en place d'une alimentation incrémentale lorsque nécessaire.

5. Gestion effective de l'historisation SCD2.

6. Définition et application des habilitations par profil.

7. Validation des durées de conservation et des règles de suppression.

8. Définition des modalités de supervision et d'orchestration.

9. Étude d'un stockage objet adapté aux besoins futurs du Data Lake.

10. Vérification des conditions d'accès au portail transporteur et de la légitimité des collectes.

11. Définition des règles de protection renforcée des données de géolocalisation.

12. Validation des règles métier des indicateurs décisionnels.



## 11. Documents et éléments techniques associés



Cette topographie s'appuie sur les documents et composants suivants :



**Documentation existante**

- `docs/01_inspection_donnees.md` — inspection initiale des données.

- `docs/02_modele_donnees.md` — modèle relationnel.

- `docs/03_modele_merise.md` — modèle préparatoire MERISE.

- `docs/04_registre_rgpd.md` — inventaire préparatoire des traitements.

- `bloc3/README.md` — modèle décisionnel et indicateurs.

- `bloc4/README.md` — architecture et traitements du Data Lake.



**Scripts principaux**

- `scripts/load_fluxpro.py`

- `scripts/normalize_clients.py`

- `scripts/load_rfid.py`

- `scripts/collect_transflow_api.py`

- `scripts/scrape_transport_portal.py`

- `bloc4/scripts/ingest_batch.py`

- `bloc4/scripts/prepare_staging.py`

- `bloc4/scripts/prepare_curated.py`

- `bloc4/scripts/ingest_stream.py`

- `bloc4/scripts/prepare_streaming_staging.py`

- `bloc4/scripts/prepare_streaming_curated.py`



---



## Conclusion



La cartographie met en évidence un patrimoine de données composé de sources opérationnelles, de fichiers clients hétérogènes, de données de transport, d'historique logistique et de données IoT.



Les traitements existants assurent déjà plusieurs fonctions essentielles : import, normalisation, consolidation, exposition par API, préparation décisionnelle, ingestion Data Lake, contrôle qualité et pseudonymisation de certains identifiants.



Le dépôt fournit ainsi une première vision structurée des sources, des modèles, des traitements, des flux et des modalités d'accès.



Cette topographie reste une photographie de l'implémentation pédagogique observée. La validation des règles métier, des responsabilités, des habilitations et des obligations de conservation demeure nécessaire avant toute généralisation en environnement de production.
