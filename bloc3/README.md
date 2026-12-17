# DATA CORE — Bloc 3 : Data Warehouse OMEGA BI

## 1. Objectif

Le bloc 3 du projet DATA CORE consiste à concevoir et alimenter un
Data Warehouse décisionnel pour Omega Logistics.

Il permet de centraliser les données historiques d'expédition et de
produire des indicateurs destinés au pilotage de l'activité logistique.

Le Data Warehouse est réalisé avec PostgreSQL.

## 2. Architecture générale

Le Data Warehouse est isolé dans le schéma PostgreSQL `omega_bi`.

La source principale utilisée pour ce premier périmètre est :

- `public.historique_expeditions`

Cette table contient 25 000 expéditions historiques couvrant la période
du 1er janvier 2022 au 31 juillet 2026.

L'architecture repose sur un modèle dimensionnel en étoile :

- une table de faits centrale ;
- cinq dimensions reliées à cette table par des clés étrangères.

## 3. Modèle dimensionnel

### 3.1 Table de faits

Table : `omega_bi.fait_expedition_historique`

Grain : une ligne par expédition historique de la source.

L'identifiant `id_source` conserve la référence de la ligne d'origine.

Les mesures disponibles sont :

- `poids_kg` : poids transporté ;
- `delai_livraison_jours` : délai de livraison ;
- `cout_transport_eur` : coût du transport.

La table possède également les clés étrangères vers les cinq dimensions.

### 3.2 Dimensions

| Dimension | Table | Rôle |
|---|---|---|
| Client | `dim_client` | Identifier le client |
| Site | `dim_site` | Identifier l'entrepôt |
| Produit | `dim_produit` | Identifier la catégorie de produit |
| Temps | `dim_temps` | Analyser les expéditions par date et année |
| Statut | `dim_statut` | Distinguer les états d'expédition |

La dimension produit représente les catégories présentes dans la source
(Alimentaire, Pièces auto, Textile) et non les références SKU.

La dimension temps contient les dates distinctes présentes dans la source.
Sa clé est au format AAAAMMJJ.

### 3.3 Gestion de l'historisation client

La structure de `dim_client` prévoit les attributs suivants :

- `date_debut_validite` ;
- `date_fin_validite` ;
- `est_courant`.

Cette structure prépare la gestion des changements de dimension selon
le principe SCD Type 2.

À ce stade, une seule version initiale est chargée par client.
Aucun changement historique d'adresse ou de contrat n'a été inventé,
car ces informations ne sont pas disponibles dans la source exploitée.

## 4. Processus ETL

Le processus d'alimentation est décrit dans :

`sql/02_alimentation_omega_bi.sql`

Les principales étapes sont :

1. Initialisation de la dimension client.
2. Alimentation de la dimension site.
3. Alimentation de la dimension produit.
4. Alimentation de la dimension statut.
5. Alimentation de la dimension temps.
6. Insertion des expéditions dans la table de faits par résolution
   des clés étrangères.

Le chargement est réalisé dans une transaction PostgreSQL.

Les insertions utilisent des contraintes d'unicité et `ON CONFLICT
DO NOTHING` afin de permettre la réexécution sans créer de doublons
pour les identifiants sources déjà chargés.

Il s'agit d'un chargement incrémental par insertion.
La détection et la mise à jour des modifications de lignes sources
ne sont pas encore implémentées.

## 5. Contrôles qualité réalisés

Après le chargement, les contrôles suivants ont été exécutés :

| Contrôle | Résultat |
|---|---:|
| Expéditions dans la source | 25 000 |
| Expéditions dans la table de faits | 25 000 |
| Expéditions non chargées | 0 |
| Identifiants sources en doublon | 0 |
| Clés étrangères vérifiées | 5 |

Les cinq clés étrangères de la table de faits pointent vers les
dimensions correspondantes.

## 6. Indicateurs décisionnels

La vue suivante a été créée :

`omega_bi.v_kpi_expeditions_annuelles`

Elle regroupe les résultats par client, site et année.

Les indicateurs disponibles sont :

- nombre d'expéditions ;
- poids total transporté ;
- coût moyen du transport ;
- délai moyen de livraison ;
- nombre d'expéditions au statut Livree ;
- nombre d'expéditions au statut Retardee ;
- nombre d'expéditions au statut Incident ;
- part des expéditions portant le statut Livree.

La vue contient 45 regroupements, soit trois clients, trois sites
et cinq années.

Le total des expéditions agrégées est de 25 000.

## 7. Répartition globale des statuts

| Statut | Nombre | Pourcentage |
|---|---:|---:|
| Livree | 21 251 | 85,00 % |
| Retardee | 2 732 | 10,93 % |
| Incident | 1 017 | 4,07 % |
| Total | 25 000 | 100 % |

La part du statut Livree ne doit pas être assimilée automatiquement
à un taux de service contractuel ou à un indicateur OTIF.

La définition métier de ces indicateurs nécessite des règles
supplémentaires sur les délais et la complétude des livraisons.

## 8. Limites et points de vigilance

- Les données historiques utilisées s'arrêtent au 31 juillet 2026.
- L'année 2026 est donc une année partielle.
- La source historique ne fournit pas de transporteur : aucune
  association artificielle avec la table opérationnelle des expéditions
  n'a été effectuée.
- La dimension client est préparée pour le SCD Type 2, mais
  l'historisation effective des changements reste à implémenter.
- Le chargement actuel ne détecte pas les modifications de lignes
  sources déjà intégrées.
- Les indicateurs calculés sont fondés sur les statuts disponibles
  dans le jeu de données.

## 9. Arborescence du bloc 3

```
bloc3/
├── README.md
└── sql/
  ├── 01_creation_omega_bi.sql
  ├── 02_alimentation_omega_bi.sql
  ├── 03_vues_kpi_omega_bi.sql
  ├── 04_creation_faits_commandes_stocks.sql
  └── 05_vues_kpi_commandes_stocks.sql
```

## 10. Exécution des scripts
Les scripts SQL sont exécutés depuis PowerShell avec Docker et le conteneur PostgreSQL `omega-postgres`.

**1. Création du schéma et des dimensions historiques**

```
Get-Content .\bloc3\sql\01_creation_omega_bi.sql -Raw |
  docker exec -i omega-postgres psql -U omega -d omega -v ON_ERROR_STOP=1
```
Attention : ce script a déjà été exécuté. Ne pas le relancer tel quel sur une base déjà initialisée.

**2. Alimentation des expéditions historiques**

```
Get-Content .\bloc3\sql\02_alimentation_omega_bi.sql -Raw |
  docker exec -i omega-postgres psql -U omega -d omega -v ON_ERROR_STOP=1
```
**3. Création de la vue KPI des expéditions**

```
Get-Content .\bloc3\sql\03_vues_kpi_omega_bi.sql -Raw |
  docker exec -i omega-postgres psql -U omega -d omega -v ON_ERROR_STOP=1
```
**4. Création et alimentation des faits Commandes et Stocks**

```
Get-Content .\bloc3\sql\04_creation_faits_commandes_stocks.sql -Raw |
  docker exec -i omega-postgres psql -U omega -d omega -v ON_ERROR_STOP=1
```
Attention : ce script a déjà été exécuté. Ne pas le relancer tel quel.

**5. Création des vues KPI complémentaires**

```
Get-Content .\bloc3\sql\05_vues_kpi_commandes_stocks.sql -Raw |
  docker exec -i omega-postgres psql -U omega -d omega -v ON_ERROR_STOP=1
```
Les scripts de création des vues utilisent `CREATE OR REPLACE VIEW`.

### Consultation des indicateurs

```
SELECT *
FROM omega_bi.v_kpi_expeditions_annuelles
ORDER BY annee, nom_client, nom_site;

SELECT *
FROM omega_bi.v_kpi_commandes_annuelles
ORDER BY annee, nom_client, nom_site;

SELECT *
FROM omega_bi.v_kpi_statuts_commandes
ORDER BY libelle_statut;

SELECT *
FROM omega_bi.v_kpi_stocks_par_observation
ORDER BY date_complete, nom_site, sku;
```

## 11. État d'avancement
Les éléments suivants ont été créés et testés dans l'environnement de développement :

- modèle dimensionnel en étoile ;
- sept dimensions ;
- trois tables de faits ;
- chargement de 25 000 expéditions historiques ;
- chargement de 4 186 lignes de commande ;
- chargement de 90 observations de stock ;
- contrôles de complétude et d'intégrité référentielle ;
- quatre vues KPI ;
- vérification des volumes et des regroupements décisionnels.
Les limites restantes comprennent notamment l'historisation SCD Type 2 effective, la détection des modifications de données sources, la mise en place d'un outil de visualisation BI et l'industrialisation des traitements.
## 12. Extension du Data Warehouse : Commandes

La table `omega_bi.fait_commande` complète le modèle décisionnel
avec les données opérationnelles des commandes.

Sa granularité est une ligne par ligne de commande source.
Une commande peut donc être représentée par plusieurs lignes de faits.

La dimension `omega_bi.dim_sku` représente les 30 références
produits individuelles, contrairement à `dim_produit`, qui conserve
les catégories du jeu historique.

La dimension `omega_bi.dim_statut_commande` distingue les quatre
statuts des commandes :

- Annulee ;
- En preparation ;
- Expediee ;
- Livree.

Les mesures disponibles sont :

- quantité commandée ;
- poids total théorique calculé à partir de la quantité et du poids
  unitaire du produit.

Contrôles réalisés :

| Contrôle | Résultat |
|---|---:|
| Lignes de commande chargées | 4 186 |
| Commandes distinctes | 1 400 |
| Produits référencés | 30 |
| Statuts de commande | 4 |
| Lignes non chargées | 0 |

Le poids calculé est un poids théorique, et non une mesure réelle
effectuée lors de l'expédition.

## 13. Extension du Data Warehouse : Stocks

La table `omega_bi.fait_stock` représente les observations de stock
disponibles dans la source opérationnelle.

Sa granularité est une ligne par observation de stock source,
pour un produit, un site et une date donnés.

Les mesures disponibles sont :

- quantité observée ;
- poids observé théorique, calculé à partir de la quantité et du
  poids unitaire du produit.

Contrôles réalisés :

| Contrôle | Résultat |
|---|---:|
| Observations chargées | 90 |
| Produits distincts | 30 |
| Sites | 3 |
| Dates couvertes | 6 |
| Observations non chargées | 0 |

Les observations couvrent la période du 27 juillet au 1er août 2026.

Attention : ces données constituent des relevés partiels.
Elles ne permettent pas de reconstituer intégralement l'évolution
des stocks. Les combinaisons produit/site/date absentes ne sont
pas assimilées à des stocks nuls.

## 14. Vues KPI complémentaires

Trois vues décisionnelles ont été créées :

| Vue | Contenu | Lignes vérifiées |
|---|---|---:|
| `v_kpi_commandes_annuelles` | Commandes par client, site et année | 18 |
| `v_kpi_statuts_commandes` | Commandes regroupées par statut | 4 |
| `v_kpi_stocks_par_observation` | Stocks par date, site et SKU | 90 |

La vue des commandes annuelles distingue le nombre de commandes
du nombre de lignes de commande.

La vue des statuts compte les commandes distinctes afin de ne pas
confondre le nombre de commandes avec le nombre de lignes.

La vue des stocks conserve le détail des observations disponibles.

## 15. Synthèse du modèle décisionnel

Le schéma `omega_bi` comprend désormais :

**Tables de faits**

- `fait_expedition_historique` : 25 000 expéditions historiques ;
- `fait_commande` : 4 186 lignes de commande ;
- `fait_stock` : 90 observations de stock.

**Dimensions**

- `dim_client` ;
- `dim_site` ;
- `dim_produit` : catégories historiques ;
- `dim_sku` : références produits individuelles ;
- `dim_temps` ;
- `dim_statut` : statuts des expéditions historiques ;
- `dim_statut_commande` : statuts des commandes.

Les dimensions de statut restent séparées car les statuts
d'expédition et de commande ne décrivent pas le même processus métier.

Les données des différentes sources sont reliées uniquement
lorsqu'une correspondance métier a été vérifiée.
