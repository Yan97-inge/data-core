# Bloc 4 — Data Lake et flux IoT

## 1. Objectif

Ce bloc met en place un prototype de Data Lake pour centraliser les données IoT d'Omega Logistics.

Il couvre :
- l'ingestion batch de fichiers IoT ;
- l'ingestion d'un flux temps réel via une API SSE ;
- la séparation des données en zones Raw, Staging et Curated ;
- les contrôles de qualité et la gestion des rejets ;
- la pseudonymisation des identifiants de véhicules ;
- le catalogage et la traçabilité des données.

Le stockage utilisé est le système de fichiers local. Il s'agit d'un prototype pédagogique et non d'une plateforme de stockage objet déployée en production.

## 2. Architecture

```text
                    SOURCES BATCH
       -----------------------------------------
       Camera CSV | Température CSV | Géoloc CSV
                         RFID JSON
       -----------------------------------------
                           |
                           v
                    INGESTION BATCH
                    ingest_batch.py
                           |
                           v
                    ZONE RAW
              Données sources conservées
                           |
                           v
                  prepare_staging.py
                           |
                           v
                   ZONE STAGING
              Données normalisées et contrôlées
                   |              |
                   |              +--> Rejets
                   v
                  prepare_curated.py
                           |
                           v
                   ZONE CURATED
              Données préparées pour les usages
              analytiques, avec pseudonymisation
              des identifiants de véhicules


                    SOURCE STREAMING
                  API Omega / SSE
              /api/stream/capteurs
                           |
                           v
                   ingest_stream.py
                           |
                           v
                    ZONE RAW
                 Fichier JSONL
                           |
                           v
             prepare_streaming_staging.py
                           |
                           v
                   ZONE STAGING
                 Événements validés
                   |              |
                   |              +--> Rejets
                   v
             prepare_streaming_curated.py
                           |
                           v
                   ZONE CURATED
              Identifiants véhicule pseudonymisés
```

### 2.1 Zone Raw

La zone Raw conserve les données reçues depuis les sources, sans transformation métier.

Les fichiers sont organisés par source et par exécution d'ingestion.

Répertoires :
- `data_lake/raw/camera/`
- `data_lake/raw/temperature/`
- `data_lake/raw/geolocalisation/`
- `data_lake/raw/rfid/`
- `data_lake/raw/streaming/`

Les fichiers sources sont conservés afin de permettre la traçabilité et la reprise des traitements.

### 2.2 Zone Staging

La zone Staging contient les données contrôlées et normalisées.

Les traitements vérifient notamment :
- la présence des colonnes et champs obligatoires ;
- la validité des dates et horodatages ;
- la cohérence des valeurs numériques ;
- les bornes géographiques des coordonnées GPS ;
- les valeurs autorisées pour certains champs ;
- l'unicité de certains identifiants fonctionnels.

Les enregistrements invalides sont isolés dans des fichiers de rejets. Les données Raw ne sont pas modifiées.

### 2.3 Zone Curated

La zone Curated contient les données préparées pour les usages analytiques.

Pour les flux de géolocalisation batch et streaming :
- `vehicule_id` est remplacé par `vehicule_pseudo` ;
- la pseudonymisation utilise HMAC-SHA256 ;
- la table de correspondance des identifiants n'est pas conservée par le traitement ;
- les autres champs sont conservés.

Les coordonnées GPS et les horodatages restent présents. Ils peuvent donc toujours contribuer à identifier indirectement un conducteur.

La pseudonymisation ne constitue pas une anonymisation.

## 3. Sources de données

Le prototype traite cinq sources IoT.

| Source | Format | Mode d'ingestion |
|---|---|---|
| Comptage caméra | CSV | Batch |
| Capteurs de température | CSV | Batch |
| Géolocalisation de flotte | CSV | Batch |
| Scans RFID | JSON | Batch |
| Capteurs via API Omega | JSONL | Streaming SSE |

Les quatre sources batch proviennent des fichiers présents dans `dataset/data/iot/`.

Le flux streaming provient de l'endpoint :

`/api/stream/capteurs`

L'API transmet des événements au format Server-Sent Events (SSE). Le collecteur les enregistre au format JSON Lines (JSONL).

La fréquence d'environ deux secondes correspond à la génération observée dans le prototype. Elle ne constitue pas un engagement de disponibilité ou un SLA.

## 4. Scripts

Les scripts sont situés dans `bloc4/scripts/`.

| Script | Rôle |
|---|---|
| `ingest_batch.py` | Copie les fichiers IoT dans Raw et produit un manifeste |
| `prepare_staging.py` | Contrôle et normalise les données batch |
| `prepare_curated.py` | Prépare les données batch et pseudonymise la géolocalisation |
| `ingest_stream.py` | Collecte les événements SSE dans Raw |
| `prepare_streaming_staging.py` | Contrôle les événements streaming |
| `prepare_streaming_curated.py` | Pseudonymise les identifiants du flux streaming |

Les scripts sont exécutés depuis la racine du projet, avec l'environnement virtuel activé.

### 4.1 Exécution batch

```powershell
python .\bloc4\scripts\ingest_batch.py
python .\bloc4\scripts\prepare_staging.py
python .\bloc4\scripts\prepare_curated.py
```

Les traitements créent des répertoires d'exécution horodatés. Les traitements qui refusent l'écrasement d'un répertoire existant doivent être exécutés avec une nouvelle sortie.

### 4.2 Exécution streaming

L'API Omega doit être démarrée dans un terminal PowerShell séparé et rester active pendant la collecte.

Depuis la racine du projet :

```powershell
python .\dataset\api\app.py
```

Dans un autre terminal, avec le même environnement virtuel :

```powershell
python .\bloc4\scripts\ingest_stream.py
python .\bloc4\scripts\prepare_streaming_staging.py
python .\bloc4\scripts\prepare_streaming_curated.py
```

Le collecteur du prototype capture une fenêtre limitée d'environ 20 secondes. Il ne s'agit pas d'un consommateur streaming permanent.

## 5. Résultats des traitements réalisés

### 5.1 Ingestion batch

Une exécution batch a traité les volumes suivants :

| Source | Enregistrements |
|---|---:|
| Comptage caméra | 432 |
| Température | 2 592 |
| Géolocalisation | 2 160 |
| RFID | 3 000 |
| **Total** | **8 184** |

Une exécution de staging a ensuite donné :

- 8 184 enregistrements acceptés ;
- 0 enregistrement rejeté.

Les contrôles ont confirmé la présence des fichiers attendus et la cohérence des volumes.

Deux copies Raw ont été réalisées pendant les essais d'ingestion. Elles correspondent à deux exécutions du prototype sur les mêmes fichiers sources ; elles ne représentent pas deux périodes de collecte indépendantes.

### 5.2 Préparation Curated batch

Les résultats vérifiés sont les suivants :

- 2 160 positions de géolocalisation traitées ;
- 15 véhicules distincts dans la source ;
- 15 pseudonymes distincts dans Curated ;
- colonne `vehicule_id` absente de la sortie Curated ;
- colonne `vehicule_pseudo` présente ;
- autres champs conservés ;
- fichiers caméra, température et RFID copiés sans modification.

### 5.3 Ingestion streaming

Une collecte de test a produit :

- 10 événements reçus ;
- 0 événement rejeté ;
- durée mesurée : environ 20 secondes.

Le manifeste a été vérifié : nombre d'événements, empreinte SHA-256 et statut de l'exécution.

### 5.4 Staging et Curated streaming

Le traitement Staging a produit :

- 10 événements acceptés ;
- 0 rejet ;
- horodatages normalisés en UTC.

Le traitement Curated a produit :

- 10 événements pseudonymisés ;
- 6 véhicules distincts dans cet échantillon ;
- 6 pseudonymes distincts ;
- identifiant original absent de la sortie ;
- empreinte SHA-256 vérifiée.

Ces volumes sont ceux des exécutions de test et ne constituent pas des mesures de capacité ou de performance en production.

## 6. Qualité et traçabilité

Les contrôles sont exécutés au cours des traitements Staging et Streaming.

Pour les fichiers batch, les contrôles portent notamment sur :
- les schémas attendus ;
- les champs obligatoires ;
- les horodatages ;
- les valeurs numériques ;
- les coordonnées géographiques ;
- les valeurs autorisées ;
- les identifiants RFID.

Pour le streaming, les contrôles portent notamment sur :
- la structure JSON ;
- les sept champs attendus ;
- les types des valeurs ;
- les coordonnées GPS ;
- la température ;
- la normalisation des horodatages en UTC.

Les traitements produisent des rapports JSON et des fichiers de rejets.

Les manifestes d'ingestion et les rapports permettent de suivre les exécutions. Les empreintes SHA-256 permettent de vérifier l'intégrité des fichiers traités.

Répertoires :
- `bloc4/logs/`
- `bloc4/data_lake/staging/`
- `bloc4/data_lake/curated/`

## 7. Catalogue de données

Le catalogue est situé dans :

`bloc4/catalog/catalogue_donnees.json`

Il décrit les cinq sources, leurs formats, leurs schémas, leur classification et les principales règles de gouvernance.

Les informations documentées comprennent notamment :
- l'origine des données ;
- les zones Raw, Staging et Curated ;
- les colonnes sources et Curated ;
- la fréquence observée ;
- les responsables métier et techniques ;
- les groupes d'accès prévus ;
- les règles de qualité ;
- les mesures de protection des données ;
- les durées de conservation à définir.

Le catalogue constitue une documentation de gouvernance. Les habilitations qu'il décrit ne sont pas automatiquement appliquées par un système de contrôle d'accès dans ce prototype.

## 8. Protection des données et sécurité

### 8.1 Pseudonymisation

Les identifiants de véhicules sont pseudonymisés dans les traitements Curated à l'aide de HMAC-SHA256.

La clé secrète est stockée localement dans :

`bloc4/.env`

Ce fichier ne doit pas être partagé ni versionné dans Git.

La clé n'est pas enregistrée dans les manifestes ou les rapports de traitement.

La perte de cette clé empêcherait de reproduire les mêmes pseudonymes.

### 8.2 Données de géolocalisation

Les coordonnées GPS et les horodatages peuvent permettre de suivre les déplacements d'un véhicule et, indirectement, d'un conducteur.

La pseudonymisation de l'identifiant ne suffit donc pas à supprimer le risque de réidentification.

Avant un usage réel, il faut notamment :
- définir la finalité et la base légale ;
- limiter les accès ;
- déterminer une durée de conservation justifiée ;
- évaluer la réduction de précision des coordonnées ;
- examiner la nécessité d'une analyse d'impact relative à la protection des données.

### 8.3 Limites de sécurité

Le catalogue décrit les accès souhaités, mais aucune gestion complète des habilitations par rôle n'est mise en œuvre dans le Data Lake local.

Le stockage de la clé dans un fichier `.env` convient au prototype local, mais une solution de gestion de secrets adaptée serait nécessaire en production.

Aucune conformité réglementaire ou certification de sécurité n'est revendiquée par ce prototype.

## 9. Arborescence

```text
bloc4/
├── .env
├── catalog/
│   └── catalogue_donnees.json
├── data_lake/
│   ├── raw/
│   │   ├── camera/
│   │   ├── temperature/
│   │   ├── geolocalisation/
│   │   ├── rfid/
│   │   └── streaming/
│   ├── staging/
│   │   └── streaming/
│   └── curated/
│       └── streaming/
├── docs/
├── logs/
└── scripts/
    ├── ingest_batch.py
    ├── prepare_staging.py
    ├── prepare_curated.py
    ├── ingest_stream.py
    ├── prepare_streaming_staging.py
    └── prepare_streaming_curated.py
```

Les répertoires Staging et Curated contiennent également les exécutions batch horodatées.

Les fichiers `.env`, les caches Python et les données générées doivent rester exclus du dépôt Git selon les règles du `.gitignore`.

## 10. Limites et évolutions

Le Bloc 4 constitue un prototype fonctionnel sur environnement local.

Les évolutions possibles avant une mise en production sont :

1. Remplacer le stockage local par un stockage objet adapté (par exemple S3 ou MinIO).
2. Mettre en place une orchestration des traitements et une planification des ingestions.
3. Déployer un consommateur streaming permanent avec reprise sur incident.
4. Mettre en place une gestion effective des rôles et des habilitations.
5. Définir les durées de conservation et les procédures de suppression.
6. Renforcer la supervision, les alertes et la gestion des erreurs.
7. Réduire ou contrôler la précision des données de géolocalisation selon les finalités.
8. Définir des objectifs de disponibilité, de débit et de reprise.

Aucun stockage objet distant, orchestrateur de production ou SLA n'est revendiqué comme déjà déployé.

## 11. Conclusion

Le Bloc 4 démontre la mise en œuvre d'un pipeline Data Lake local avec :
- ingestion batch de quatre sources IoT ;
- collecte d'un flux SSE ;
- zones Raw, Staging et Curated ;
- contrôles qualité et gestion des rejets ;
- traçabilité par manifestes, rapports et empreintes ;
- pseudonymisation HMAC-SHA256 des identifiants véhicule ;
- catalogue de données et documentation des précautions de gouvernance.

Les traitements ont été exécutés et vérifiés sur les jeux de données du projet. Les évolutions nécessaires à une exploitation industrielle sont identifiées séparément.
