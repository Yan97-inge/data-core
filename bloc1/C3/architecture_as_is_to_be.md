# C3 — Architecture des données AS IS / TO BE

**Projet :** DATA CORE — Omega Logistics

**Bloc :** Bloc 1 — Cadrer et piloter le programme DATA CORE

**Compétence :** C3 — Définir l'architecture des données

**Statut :** Document de conception — architecture cible à valider

**Version :** 1.0



---



## 1. Objectif et périmètre



Ce document présente l'architecture des données du projet DATA CORE selon deux visions complémentaires :



- **AS IS :** description de l'architecture effectivement identifiée et développée dans le dépôt du projet.

- **TO BE :** proposition d'une architecture cible destinée à améliorer l'intégration, la qualité, la sécurité, l'exploitation et la gouvernance des données.



L'étude couvre les systèmes sources, les mécanismes de collecte, les stockages opérationnels et décisionnels, l'API, le Data Lake, les flux de données, la protection des données personnelles, l'éco-conception et l'accessibilité.



Ce document complète la topographie des données C2 et s'appuie notamment sur les documents techniques suivants :



- `bloc1/C2/topographie_donnees.md`

- `docs/02_modele_donnees.md`

- `docs/03_modele_merise.md`

- `docs/04_registre_rgpd.md`

- `bloc2/README.md`, `bloc3/README.md` et `bloc4/README.md`



Les recommandations de l'architecture cible ne constituent pas des fonctionnalités déjà déployées.



## 2. Architecture existante — AS IS



### 2.1 Sources de données



L'environnement DATA CORE identifie plusieurs familles de sources :



| Source | Nature des données | Mode de collecte identifié |
|---|---|---|
| FluxPro | Clients, commandes, produits, expéditions, stocks | Fichiers CSV et scripts Python |
| Fichiers clients | Commandes et références commerciales | Fichiers CSV hétérogènes |
| Historique des expéditions | Historique logistique | Fichier CSV |
| TransFlow | Transporteurs, tournées, livraisons | API Flask de démonstration |
| Portail transporteur | Suivi des livraisons | Collecte automatisée par script |
| IoT caméra | Comptages de passages | Fichier CSV |
| IoT température | Mesures et alertes | Fichier CSV |
| IoT géolocalisation | Positions et vitesses des véhicules | Fichier CSV |
| IoT RFID | Scans de palettes et références produit | Fichier JSON |
| API de capteurs | Événements de température et de géolocalisation | Flux HTTP SSE |



Les sources couvrent les trois sites logistiques de Lyon, Lille et Marseille.



### 2.2 Stockage opérationnel PostgreSQL



PostgreSQL constitue le stockage relationnel principal du projet.



Le schéma opérationnel comprend notamment :



- les référentiels clients, entrepôts et produits ;

- les commandes et lignes de commande ;

- les expéditions et les stocks ;

- les commandes clients consolidées ;

- l'historique des expéditions ;

- les tables de données IoT.



Le modèle documenté comprend 13 tables principales et huit clés étrangères déclarées.



Les données historiques, les données consolidées et les tables IoT ne disposent pas toutes de relations SQL avec les référentiels opérationnels. Les rapprochements métier correspondants restent donc à confirmer.



### 2.3 API et exposition des données



Deux environnements API sont identifiés :



- Une API Flask de démonstration, associée aux données de transport et à un flux de capteurs.

- Une API FastAPI dans le Bloc 2, qui expose notamment une route de consultation des lignes de commandes consolidées.



L'API FastAPI utilise une authentification par clé API sur sa route protégée. Des clés associées aux profils BI et Data Science sont reconnues.



Toutefois, une différenciation complète des droits par rôle n'est pas encore mise en œuvre. La configuration de lecture seule de la session PostgreSQL ne démontre pas à elle seule l'existence de rôles SQL distincts et de permissions effectivement imposées par le serveur.



L'API Flask de démonstration comporte également des limites de sécurisation, notamment concernant la gestion de sa clé API.



### 2.4 Entrepôt décisionnel



Le Bloc 3 met en place un schéma décisionnel `omega_bi`.



Il comprend notamment :



- des dimensions clients, sites, produits, temps et statuts ;

- des tables de faits relatives aux expéditions historiques, aux commandes et aux stocks ;

- des vues d'indicateurs et d'agrégations.



Les données vérifiées comprennent 25 000 lignes d'historique d'expéditions, 4 186 lignes de commandes et 90 observations de stocks.



La structure préparatoire SCD2 existe, mais l'historisation effective des changements de dimensions n'est pas encore opérationnelle. Aucune interface de visualisation BI complète n'est identifiée dans les réalisations actuelles.



### 2.5 Data Lake



Le Bloc 4 met en place une organisation en trois zones :



- **Raw :** conservation des données collectées à leur arrivée.

- **Staging :** validation, normalisation et séparation des données rejetées.

- **Curated :** données préparées pour une exploitation ultérieure.



Les traitements couvrent quatre sources IoT en mode batch et une source de capteurs en streaming SSE.



Les essais réalisés ont permis de traiter 8 184 enregistrements batch et 10 événements SSE, sans rejet lors des exécutions vérifiées.



Le stockage est actuellement réalisé sur le système de fichiers local. Aucun stockage objet de type MinIO ou service cloud n'est déployé. Le flux SSE a été testé sur une durée limitée et ne constitue pas un dispositif de streaming permanent.



La pseudonymisation HMAC-SHA256 des identifiants de véhicules est appliquée dans les données Curated. Les coordonnées GPS et les horodatages restent conservés : ces données ne sont donc pas anonymisées.



### 2.6 Schéma synthétique AS IS



```mermaid

flowchart TD

    A["Sources opérationnelles FluxPro"]

    B["Fichiers clients et historique"]

    C["TransFlow et portail transporteur"]

    D["Capteurs IoT et RFID"]

    E["Scripts Python de collecte et normalisation"]

    F["API Flask de démonstration"]

    G["PostgreSQL opérationnel"]

    H["API FastAPI"]

    I["Entrepôt décisionnel omega_bi"]

    J["Data Lake local Raw"]

    K["Data Lake local Staging"]

    L["Data Lake local Curated"]

    M["Vues KPI et données exposées"]



    A --> E

    B --> E

    C --> F

    D --> E

    D --> J

    F --> E

    E --> G

    G --> H

    G --> I

    J --> K

    K --> L

    I --> M

    H --> M

```



Ce schéma représente les principaux composants identifiés. Il ne signifie pas que tous les flux sont automatisés en permanence ni que tous les composants disposent d'une supervision centralisée.



## 3. Architecture cible — TO BE



### 3.1 Principes de conception



L'architecture cible doit répondre aux objectifs suivants :



1. Centraliser les données issues des différents systèmes et sites.

2. Séparer les données opérationnelles, décisionnelles et analytiques.

3. Contrôler les données dès leur collecte.

4. Garantir la traçabilité des transformations.

5. Maîtriser les accès selon les profils et les responsabilités.

6. Préserver la confidentialité des données potentiellement personnelles.

7. Faciliter l'évolution des sources et des traitements.

8. Limiter les traitements et stockages inutiles.



L'architecture proposée est organisée en couches fonctionnelles indépendantes.



### 3.2 Couches de l'architecture cible



**Couche 1 — Sources**



Les systèmes sources restent FluxPro, TransFlow, les fichiers clients, les données historiques et les équipements IoT.



Chaque source doit disposer d'une description précisant son propriétaire, sa fréquence de mise à jour, son format, sa sensibilité et ses modalités d'accès.



**Couche 2 — Collecte et intégration**



Des connecteurs adaptés à chaque source assurent la récupération des données.



À la réception, les traitements d'intégration doivent :

- vérifier l'intégrité des fichiers ou des événements reçus ;
- contrôler leur structure et leur format technique ;
- enregistrer la provenance, les dates de collecte et les manifestes ;
- tracer les incidents de réception ;
- éviter les extractions répétées lorsqu'elles ne sont pas nécessaires.

Les données reçues sont ensuite conservées dans la zone Raw. Les contrôles de qualité approfondis, la vérification des types et des valeurs métier, la détection des doublons et la normalisation sont réalisés dans Staging. Les données non conformes sont isolées et décrites dans des rapports de rejet. Seules les données validées poursuivent leur parcours vers Curated.

Les collectes batch et événementielles sont choisies en fonction des besoins métier réels.



**Couche 3 — Stockage opérationnel**



PostgreSQL conserve les données structurées nécessaires aux opérations et aux échanges applicatifs.



Les règles de gestion, les contraintes d'intégrité et les droits d'accès doivent être renforcés et documentés.



**Couche 4 — API et services**



Les API constituent les points d'accès contrôlés aux données.



La cible prévoit :



- une authentification robuste ;

- des droits différenciés selon les profils ;

- des permissions minimales ;

- une validation des paramètres ;

- une journalisation des accès ;

- un chiffrement des communications ;

- une gestion sécurisée des secrets.



**Couche 5 — Entrepôt décisionnel**



L'entrepôt `omega_bi` regroupe les dimensions, faits et indicateurs nécessaires au pilotage.



Les évolutions attendues concernent notamment la gestion effective de l'historisation, la documentation des indicateurs, la fiabilité des agrégations et la mise à disposition de tableaux de bord.



**Couche 6 — Data Lake**



Le Data Lake conserve les données selon les zones Raw, Staging et Curated.



La cible prévoit un stockage adapté aux volumes et aux besoins de disponibilité, avec des mécanismes de sauvegarde, de contrôle d'intégrité, de gestion du cycle de vie et de contrôle des accès.



Le choix d'un stockage objet local ou distant devra faire l'objet d'une décision d'architecture tenant compte des coûts, de la sécurité, de la capacité et des contraintes d'exploitation.



**Couche transverse — Gouvernance et supervision**



La gouvernance couvre le catalogue des données, les propriétaires, la classification, les règles de conservation, la qualité, la traçabilité et les habilitations.



La supervision doit permettre de suivre les exécutions, les erreurs, les rejets, les volumes traités, les délais de traitement et la disponibilité des services.



### 3.3 Schéma cible TO BE



```mermaid

flowchart TD

    subgraph SOURCES["1. Sources"]

        A["FluxPro"]

        B["Fichiers clients et historiques"]

        C["TransFlow et transporteurs"]

        D["IoT, RFID et capteurs"]

    end



    subgraph INTEGRATION["2. Collecte et intégration"]

        E["Connecteurs batch et événementiels"]

        F["Contrôles techniques à la collecte"]

        G["Traçabilité, provenance et manifeste d’ingestion"]

    end



    subgraph STOCKAGE["3. Stockage et traitement"]

        H["PostgreSQL opérationnel"]

        I["Data Lake Raw"]

        J["Data Lake Staging"]

        K["Data Lake Curated"]

        U["Validation et normalisation Staging"]

        V["Rejets et rapport qualité"]

        L["Entrepôt décisionnel omega_bi"]

    end



    subgraph EXPOSITION["4. Services et exploitation"]

        M["API sécurisées"]

        N["Tableaux de bord BI"]

        O["Analyses et usages Data Science"]

    end



    subgraph TRANSVERSE["Gouvernance transverse"]

        P["Catalogue et classification"]

        Q["Sécurité et habilitations"]

        R["RGPD et conservation"]

        S["Supervision et qualité"]

        T["Éco-conception et accessibilité"]

    end



    A --> E

    B --> E

    C --> E

    D --> E

    E --> F

    F --> G

    G --> H

    G --> I

    I --> J

    J --> U

    U --> K

    U --> V

    H --> L

    K --> L

    H --> M

    L --> N

    L --> O

    K --> O



    P -.-> H

    P -.-> I

    Q -.-> M

    Q -.-> H

    R -.-> I

    R -.-> K

    S -.-> E

    S -.-> H

    S -.-> L

    T -.-> M

    T -.-> N

```



Ce schéma décrit une cible logique. Les composants de gouvernance sont transverses et doivent être intégrés aux processus et aux outils retenus.



## 4. Matrice des flux de données



| Flux | Source | Destination | Traitement | Contrôle ou vigilance |
|---|---|---|---|---|
| F01 | FluxPro CSV | PostgreSQL | Import et contrôle | Schéma, types, doublons |
| F02 | Fichiers clients | `clients_consolides` | Normalisation et consolidation | Références, dates, quantités manquantes |
| F03 | Historique CSV | `historique_expeditions` / `omega_bi` | Chargement et alimentation de la table de faits | Cohérence des dates et indicateurs |
| F04 | API Flask TransFlow | Scripts de collecte / traitements transport | Récupération des données à partir des fixtures de démonstration | Authentification et qualité |
| F05 | Portail transporteur | Script de scraping | Extraction des informations de suivi, sous réserve d'autorisation | Autorisation de collecte et données d'adresse |
| F06 | IoT batch | Data Lake Raw | Copie des fichiers | Intégrité et manifeste |
| F07 | Raw | Staging | Validation, normalisation et mise à l'écart des rejets | Contrôles de structure et rejets |
| F08 | Staging | Curated | Préparation et pseudonymisation des identifiants de véhicules | Protection des identifiants ; GPS et horodatages potentiellement identifiants |
| F09 | API SSE | Raw Streaming | Capture événementielle | Contrôle des événements et traçabilité |
| F10 | Staging Streaming | Curated Streaming | Validation et pseudonymisation | GPS et horodatages potentiellement identifiants |
| F11 | PostgreSQL | `omega_bi` | Transformation décisionnelle | Cohérence des dimensions et faits |
| F12 | PostgreSQL | API FastAPI | Exposition contrôlée | Authentification et autorisations |
| F13 | `omega_bi` | BI et analyses | Agrégation et visualisation | Définition des KPI et droits d'accès |



Les flux F01 à F12 s'appuient sur des composants ou des essais identifiés dans le dépôt. Le flux F13 représente une cible d'exploitation décisionnelle à compléter, car une interface BI complète n'est pas encore identifiée.



## 5. Comparaison AS IS / TO BE



| Domaine | AS IS — constat | TO BE — évolution recommandée |
|---|---|---|
| Collecte | Scripts et connecteurs de démonstration | Connecteurs documentés et supervision des exécutions |
| Qualité | Contrôles Python, SQL et Staging | Règles partagées, indicateurs et seuils d'alerte |
| PostgreSQL | Stockage relationnel opérationnel | Contraintes et permissions renforcées |
| API | Clés API et validation des paramètres | Gestion complète des rôles, gestion sécurisée des secrets, journalisation et habilitations différenciées |
| Décisionnel | Dimensions, faits et vues KPI | Historisation maîtrisée et tableaux de bord |
| Data Lake | Stockage local Raw/Staging/Curated | Stockage évolutif, sauvegardé et gouverné |
| Streaming | Capture SSE de démonstration | Collecte durable adaptée aux besoins métier |
| Catalogue | Catalogue IoT initial | Catalogue étendu à toutes les données |
| Sécurité | Mesures partielles et contrôles à vérifier | Politique d'accès et de sécurité formalisée |
| RGPD | Inventaire technique préparatoire | Gouvernance et validation organisationnelle |
| Supervision | Manifestes et rapports d'exécution | Supervision centralisée et alertes |
| Éco-conception | Pas d'évaluation globale formalisée | Critères de sobriété intégrés aux choix techniques |
| Accessibilité | Pas d'interface BI utilisateur identifiée | Interfaces et documentation conçues selon les critères d'accessibilité |



### 5.1 Justification des choix



La séparation entre stockage opérationnel, entrepôt décisionnel et Data Lake permet de répondre à des usages différents :



- PostgreSQL répond aux besoins de gestion et de consultation des données structurées.

- `omega_bi` permet de préparer les analyses historiques et les indicateurs.

- Le Data Lake permet de conserver et préparer les données hétérogènes, notamment les données IoT.



La séparation des couches de collecte, de validation et de préparation facilite la détection des erreurs et la traçabilité.



L'API permet de limiter les accès directs aux bases et de proposer des points d'entrée contrôlés aux applications consommatrices.



Ces choix devront être confirmés en fonction des volumes réels, des contraintes de disponibilité, du budget et des besoins métier.



## 6. Protection des données personnelles et sécurité — RGPD



### 6.1 Données sensibles ou potentiellement personnelles



Le registre technique identifie plusieurs catégories qui nécessitent une vigilance particulière :



- noms de chauffeurs et coordonnées de contact ;

- adresses de livraison ;

- identifiants de véhicules ;

- coordonnées GPS et horodatages ;

- données logistiques pouvant être associées à une personne physique.



La présence de ces données doit être vérifiée dans les jeux réellement exploités. Le caractère fictif ou réel des données doit également être confirmé.



### 6.2 Principes à intégrer à l'architecture cible



**Minimisation :** ne collecter que les informations nécessaires aux finalités définies.



**Limitation des finalités :** documenter les usages autorisés pour chaque catégorie de données.



**Limitation de conservation :** définir des durées de conservation et des mécanismes de suppression adaptés à chaque traitement.



**Contrôle des accès :** attribuer les droits selon les fonctions et appliquer le principe du moindre privilège.



**Traçabilité :** journaliser les accès et opérations sensibles, sans exposer de secrets ni conserver inutilement des données personnelles dans les journaux.



**Protection des données :** utiliser des mécanismes de pseudonymisation lorsque cela est pertinent et protéger les communications et les stockages.



**Droits des personnes :** prévoir les modalités permettant de répondre aux demandes d'accès, de rectification, d'effacement et aux autres droits applicables.



### 6.3 Mesures et limites constatées



Les éléments suivants sont identifiés dans le projet :



- certaines routes API utilisent une clé d'authentification ;

- des secrets sont stockés dans des fichiers locaux exclus du dépôt ;

- les traitements Data Lake produisent des rapports et des empreintes d'intégrité ;

- les identifiants de véhicules sont pseudonymisés dans les données Curated avec HMAC-SHA256.



Cependant :



- la différenciation complète des habilitations n'est pas démontrée ;

- les durées de conservation ne sont pas encore validées ;

- les bases légales et les finalités métier doivent être confirmées ;

- la pseudonymisation ne constitue pas une anonymisation ;

- les coordonnées GPS et les horodatages restent potentiellement identifiants ;

- les mesures de chiffrement, de sauvegarde, de restauration et de gestion des incidents doivent être vérifiées ;

- le registre existant reste préparatoire et ne remplace pas le registre officiel des traitements.



Une analyse de la nécessité d'une analyse d'impact relative à la protection des données devra être réalisée par les responsables compétents, en fonction des traitements réellement mis en œuvre.



## 7. Éco-conception — RGESN



L'architecture cible doit intégrer des principes de sobriété numérique dès la conception.



Les recommandations suivantes sont proposées.



### 7.1 Collecte et stockage



- Adapter la fréquence de collecte aux besoins opérationnels réels.

- Éviter les collectes répétées de données inchangées.

- Définir des durées de conservation adaptées.

- Supprimer les copies intermédiaires devenues inutiles.

- Évaluer les besoins de stockage avant de déployer une infrastructure supplémentaire.

- Utiliser des formats adaptés aux volumes et aux usages.



### 7.2 Traitements et requêtes



- Filtrer les données au plus tôt dans les traitements.

- Éviter les transformations et jointures inutiles.

- Optimiser les requêtes SQL et les index selon les usages observés.

- Privilégier les traitements incrémentaux lorsqu'ils sont adaptés.

- Éviter de recalculer systématiquement des résultats inchangés.



### 7.3 Infrastructure et exploitation



- Dimensionner les ressources selon la charge réelle.

- Éviter les services et processus actifs en permanence lorsqu'ils ne sont pas nécessaires.

- Adapter la fréquence des sauvegardes et traitements aux objectifs de reprise.

- Suivre les volumes stockés, les temps de traitement et les ressources consommées.

- Comparer les coûts et impacts d'un stockage local, d'un stockage objet ou d'un service cloud avant toute décision.



### 7.4 Suivi de l'éco-conception



Les critères suivants sont proposés pour une évaluation ultérieure :



| Critère | Indicateur ou preuve attendue |
|---|---|
| Volume de données | Volume stocké par zone et par source |
| Copies de données | Nombre de copies et justification |
| Efficacité des traitements | Durée et fréquence des traitements |
| Requêtes | Temps d'exécution et requêtes coûteuses |
| Conservation | Règles de rétention et suppression |
| Ressources | Consommation des ressources disponibles |
| Sobriété des flux | Fréquence et volume des transferts |



Aucune conformité globale au RGESN n'est revendiquée à ce stade. Une évaluation structurée reste à réaliser.



## 8. Accessibilité des services et de la documentation



Les composants actuellement identifiés sont principalement des bases de données, des scripts et des API. Aucune interface BI complète destinée aux utilisateurs finaux n'est identifiée dans les réalisations examinées.



L'accessibilité devra donc être intégrée à la conception des futures interfaces et des supports documentaires.



### 8.1 Interfaces web et tableaux de bord



Les exigences suivantes sont à prévoir :



- navigation complète au clavier ;

- ordre de tabulation cohérent ;

- contrastes suffisants entre le texte et l'arrière-plan ;

- utilisation de libellés explicites pour les champs et boutons ;

- structure sémantique des titres et des tableaux ;

- compatibilité avec les lecteurs d'écran ;

- alternatives textuelles pour les éléments visuels informatifs ;

- informations ne reposant pas uniquement sur la couleur ;

- messages d'erreur compréhensibles ;

- affichage adapté aux différentes tailles d'écran.



### 8.2 API et documentation technique



Pour les API et leurs documentations :



- décrire clairement les paramètres et les réponses ;

- documenter les codes d'erreur ;

- présenter des exemples compréhensibles ;

- structurer les titres et les tableaux ;

- éviter les documents reposant uniquement sur des captures d'écran ;

- fournir des descriptions textuelles des schémas et diagrammes.



### 8.3 Vérification de l'accessibilité



Avant mise à disposition d'une interface utilisateur, prévoir :



- des tests de navigation au clavier ;

- une vérification des contrastes ;

- des tests avec lecteur d'écran ;

- des contrôles automatiques complétés par des vérifications manuelles ;

- une revue des documents utilisateurs.



Les exigences applicables devront être vérifiées au regard du RGAA et du contexte réglementaire du service concerné. Aucune conformité RGAA n'est revendiquée pour les composants actuels.



## 9. Risques et décisions restant à prendre



| Sujet | Risque ou incertitude | Décision ou action attendue |
|---|---|---|
| Modèle métier | Cardinalités et règles métier incomplètes | Faire valider le modèle conceptuel |
| Référentiels | Liens incomplets entre données historiques, IoT et opérationnelles | Définir les règles de rapprochement |
| API | Habilitations différenciées incomplètes | Définir les profils et permissions |
| Secrets | Gestion et rotation à confirmer | Formaliser le cycle de vie des secrets |
| Data Lake | Stockage local de démonstration | Choisir la cible de stockage |
| Streaming | Capture limitée à un essai | Définir le besoin de disponibilité et de rétention |
| Historisation | SCD2 non opérationnelle | Définir et implémenter les règles d'historisation |
| RGPD | Bases légales et conservation inconnues | Validation organisationnelle et juridique |
| Géolocalisation | Risque de réidentification | Définir les accès, la précision et la conservation |
| Supervision | Suivi non centralisé | Définir les indicateurs et alertes |
| RGESN | Évaluation non réalisée | Effectuer une évaluation structurée |
| Accessibilité | Interface BI non identifiée | Définir les critères et réaliser les tests |



## 10. Conclusion



L'architecture actuelle de DATA CORE repose sur PostgreSQL, des traitements Python, des API, un entrepôt décisionnel `omega_bi` et un Data Lake organisé en zones Raw, Staging et Curated.



Les développements réalisés constituent une base technique fonctionnelle pour expérimenter l'intégration de données logistiques, leur contrôle, leur exposition et leur exploitation analytique.



L'architecture cible proposée vise à renforcer la séparation des responsabilités, la sécurité, la gouvernance, la traçabilité, la supervision et la sobriété des traitements.



Les principales évolutions restent la validation des règles métier, la maîtrise des habilitations, l'industrialisation du stockage et du streaming, l'historisation décisionnelle, la formalisation RGPD, l'évaluation RGESN et la prise en compte de l'accessibilité.



Cette architecture cible devra être validée par les parties prenantes avant toute généralisation ou mise en production.



---



**Documents de référence :**

- Cahier des charges officiel DATA CORE.

- `bloc1/C2/topographie_donnees.md`

- `docs/02_modele_donnees.md`

- `docs/03_modele_merise.md`

- `docs/04_registre_rgpd.md`

- `bloc2/README.md`

- `bloc3/README.md`

- `bloc4/README.md`
