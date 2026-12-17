DATA CORE — Note de synthèse du besoin et étude de faisabilité
Compétence C1 — Analyser l'expression d'un besoin de projet data
Organisation : Omega Logistics
Programme : DATA CORE — Refonte de l'infrastructure de données
Commanditaire : Direction des Opérations
Commanditaire opérationnel : Karim BELAÏD, Responsable du Pôle Data
Rédaction : Data Engineer / Chef de projet DATA CORE
Version : 1.0 — Projet pédagogique
1. Contexte du projet
Omega Logistics est un prestataire logistique fictif (3PL) qui assure l'entreposage, la préparation de commandes et le transport de marchandises pour plusieurs clients, sur trois sites : Lyon, Lille et Marseille.

L'entreprise s'appuie sur deux systèmes principaux :
- FluxPro, son WMS (Warehouse Management System), pour piloter les entrepôts ;
- TransFlow, son TMS (Transport Management System), pour organiser les tournées de sa flotte de véhicules.
Elle travaille avec trois clients fictifs : NordDrive, spécialisé dans les pièces automobiles, FreshMarket, acteur de la grande distribution alimentaire, et MedioTex, spécialisé dans le textile. Ces clients transmettent leurs commandes dans des formats différents.

Au fil des années, des flux de collecte et de transformation ont été développés de manière artisanale, site par site, sans standardisation ni documentation suffisante. Les données sont dispersées, difficiles à superviser et exposées à des erreurs et des incidents.

Cette situation ne permet pas à la Direction des Opérations de disposer d'une vision consolidée et fiable de l'activité.

La Direction des Opérations confie donc le programme DATA CORE à une équipe projet chargée de refondre l'infrastructure de données.
2. Expression du besoin et synthèse des entretiens
2.1 Méthode de recueil
En l'absence d'interlocuteurs réels, les entretiens ont été simulés conformément à la possibilité indiquée dans le cahier des charges.

Les simulations concernent :
- Karim BELAÏD, Responsable du Pôle Data ;
- Éléonore RAKOTO, Directrice des Opérations ;
- les responsables des entrepôts de Lyon, Lille et Marseille.
Ces échanges sont des mises en situation pédagogiques. Ils ne constituent pas des entretiens réellement réalisés ni des déclarations authentiques des personnages.
2.2 Besoins identifiés
Direction des Opérations — Éléonore RAKOTO

Le besoin principal est de disposer d'une vision consolidée et fiable de l'activité logistique. La direction souhaite pouvoir suivre les indicateurs de performance, notamment les taux de service, les délais de livraison, les coûts de transport et les niveaux de stock.

Elle souhaite également anticiper l'arrivée de nouvelles sources de données massives issues des équipements IoT.

Pôle Data — Karim BELAÏD

Le besoin porte sur la centralisation et la fiabilisation des données provenant de FluxPro, TransFlow et des fichiers clients. Les données doivent être nettoyées, stockées dans une base structurée et mises à disposition des équipes techniques par une API.

La documentation, la sécurisation des accès et la capacité à intégrer de nouvelles sources constituent également des attentes importantes.

Responsables d'entrepôt — Lyon, Lille et Marseille

Les utilisateurs opérationnels ont besoin de données fiables et exploitables pour suivre les commandes, les stocks et les expéditions. Ils souhaitent faciliter le suivi de l'activité et disposer d'informations cohérentes entre les différents sites.
2.3 Synthèse générale
Les besoins recueillis convergent vers quatre axes :
1. Centraliser et fiabiliser la collecte des données issues des systèmes d'exploitation et des flux clients.
2. Mettre les données à disposition de façon industrialisée, notamment au moyen d'une base de données et d'une API.
3. Construire un entrepôt décisionnel pour piloter la performance logistique.
4. Anticiper la montée en charge des sources massives et hétérogènes grâce à un Data Lake.
Ces axes correspondent aux quatre missions du programme DATA CORE.
3. Périmètre fonctionnel
Le programme couvre quatre domaines complémentaires.
3.1 Collecte, stockage et exposition des données
- Collecte des données de FluxPro.
- Extraction des données depuis l'API TransFlow.
- Collecte par scraping du portail transporteur.
- Lecture, nettoyage et agrégation des fichiers clients NordDrive, FreshMarket et MedioTex.
- Chargement et exploitation de l'historique de 25 000 expéditions.
- Création d'une base de données de travail selon une modélisation MERISE.
- Développement d'une API REST Omega Data API avec authentification et autorisation.
3.2 Entrepôt de données OMEGA BI
- Conception d'un modèle en étoile et/ou en flocon.
- Création des tables de faits et de dimensions.
- Construction des datamarts Exploitation et Commercial.
- Développement des pipelines ETL.
- Mise à disposition d'indicateurs de performance logistique.
- Mise en place de procédures de sauvegarde, de journalisation et de suivi des SLA.
- Gestion de l'évolution des dimensions de type 2.
3.3 Data Lake OMEGA LAKE
- Architecture organisée en zones Raw, Staging et Curated.
- Ingestion batch des données de température, géolocalisation, comptage caméra et RFID.
- Ingestion du flux temps réel des capteurs.
- Mise en place d'un catalogue de données.
- Gestion du cycle de vie des données, du monitoring et des alertes.
3.4 Exigences transverses
L'ensemble du programme doit intégrer :
- la protection des données personnelles et le RGPD ;
- la minimisation, la pseudonymisation ou l'anonymisation des données sensibles ;
- les droits d'accès par groupes ;
- l'éco-responsabilité et le RGESN ;
- l'accessibilité numérique et les recommandations du RGAA ;
- la sécurisation des interfaces ;
- la documentation des procédures d'installation, de configuration et de restauration ;
- le versionnement des scripts et de leur documentation dans Git.
4. Étude d'opportunité
4.1 Enjeux et bénéfices attendus
Le programme DATA CORE représente une opportunité pour Omega Logistics de remplacer des flux artisanaux et dispersés par une infrastructure de données centralisée, documentée et mieux maîtrisée.

Les bénéfices attendus sont les suivants :
Enjeu	Bénéfice attendu
Centralisation	Disposer de données regroupées provenant des différents systèmes
Fiabilisation	Réduire les erreurs liées aux formats hétérogènes et aux transformations
Accessibilité	Faciliter l'accès aux données pour les équipes autorisées
Pilotage	Analyser la performance logistique par client, site et période
Évolutivité	Intégrer de nouvelles sources IoT et des flux temps réel
Gouvernance	Mieux maîtriser les accès, la traçabilité et la protection des données
4.2 Conséquences en l'absence du programme
Sans refonte de l'infrastructure, les difficultés identifiées risquent de persister :
- dispersion des données ;
- manque de standardisation ;
- difficultés de supervision ;
- risques d'erreurs et d'incidents ;
- absence de vision consolidée et fiable ;
- difficultés à intégrer les nouvelles sources de données.
4.3 Conclusion sur l'opportunité
Le programme DATA CORE répond directement aux difficultés décrites dans le cahier des charges. Il présente donc un intérêt fonctionnel et opérationnel pour Omega Logistics, en apportant une réponse structurée aux besoins de collecte, de stockage, d'analyse et de gouvernance des données.
5. Étude de faisabilité
5.1 Faisabilité technique
Le cahier des charges fournit un pack technique pédagogique comprenant :
- sept fichiers CSV relationnels issus de FluxPro ;
- trois fichiers de commandes clients hétérogènes ;
- un historique de 25 000 expéditions ;
- des données IoT au format CSV et JSON ;
- une API Flask simulant TransFlow, un portail transporteur et un flux de capteurs temps réel.
Le document n'impose aucun langage, SGBD, outil ETL ou solution de streaming particulier. Les choix techniques peuvent donc être adaptés aux besoins du projet.

La présence de ces ressources permet de réaliser un environnement de développement et de test local.

Conclusion technique : le programme est réalisable dans le cadre pédagogique avec les ressources fournies. Le passage à une exploitation industrialisée nécessitera toutefois de compléter l'infrastructure, la supervision, les sauvegardes, la gestion des accès et les procédures opérationnelles.
5.2 Faisabilité organisationnelle
Le cahier des charges identifie les principaux acteurs du programme :
Acteur	Fonction et contribution
Éléonore RAKOTO	Sponsor et décisionnaire
Karim BELAÏD	Commanditaire opérationnel et décisionnaire
Data Engineer / Chef de projet	Pilotage et réalisation
Sophie MARTIN	Référente et valideuse technique
Yanis DUPONT	Contribution technique
Léa FONTAINE	Analyse de données et utilisation
Thomas NGUYEN	Infrastructure et sécurité
Responsables d'entrepôt	Utilisateurs finaux
Référents clients	Parties prenantes externes
SupervIT	Prestataire externe encadré par le projet
Cette composition permet d'identifier les fonctions nécessaires au pilotage, à la réalisation, à la validation et à l'utilisation du programme.

La disponibilité réelle des acteurs et leur charge de travail restent à organiser dans la planification.

Conclusion organisationnelle : la structure des rôles est définie dans le cahier des charges. La réalisation nécessite une coordination entre les équipes techniques, les utilisateurs et le prestataire externe.
5.3 Faisabilité économique
Le cahier des charges fournit un budget indicatif fictif de 180 000 €, réparti comme suit :
Poste	Budget indicatif
Pilotage et gouvernance — Bloc 1	25 000 €
Collecte, stockage et API — Bloc 2	45 000 €
Entrepôt décisionnel — Bloc 3	55 000 €
Data Lake et infrastructure IoT — Bloc 4	55 000 €
Total	180 000 €
Ce budget constitue une base de planification pédagogique. Il ne représente pas un devis fournisseur ni une dépense réellement engagée.

Conclusion économique : une enveloppe budgétaire indicative est disponible pour structurer le programme. Son utilisation devra être détaillée et suivie au cours de la planification.
5.4 Faisabilité réglementaire et environnementale
Le programme doit respecter les exigences transverses du cahier des charges.

En matière de protection des données :
- tenir un registre des traitements pour chaque brique ;
- anonymiser ou pseudonymiser les données sensibles ;
- définir les procédures de tri et de suppression ;
- appliquer la minimisation ;
- gérer les droits d'accès par groupes.
En matière d'éco-responsabilité :
- s'appuyer sur le RGESN ;
- prendre en compte l'éco-responsabilité dans le choix des prestataires et des outils ;
- réaliser une analyse simplifiée du cycle de vie des livrables numériques.
En matière d'accessibilité :
- appliquer les recommandations du RGAA et les ressources indiquées dans le cahier des charges ;
- anticiper l'adaptation des postes de travail et des interfaces pour les utilisateurs en situation de handicap.
Conclusion réglementaire et environnementale : ces exigences sont intégrables à la conception du programme. Leur respect devra être documenté et vérifié au fil des réalisations.
5.5 Faisabilité globale
Au regard des ressources techniques fournies, des acteurs identifiés, du budget indicatif et des exigences définies, le programme DATA CORE apparaît réalisable dans le cadre pédagogique.

La faisabilité d'une mise en production complète ne peut cependant pas être affirmée sans validation complémentaire des moyens d'exploitation, de la sécurité, des performances, des procédures de restauration et de la gouvernance opérationnelle.
6. Analyse RICE et priorisation
La méthode RICE permet de comparer les priorités du programme selon quatre critères :
- Reach (Portée) : nombre de groupes ou domaines concernés.
- Impact : importance de l'effet attendu.
- Confidence (Confiance) : niveau de confiance dans l'estimation.
- Effort (Effort) : effort relatif nécessaire.
Formule :

Score RICE = (Reach × Impact × Confidence) / Effort

Pour cette première analyse, les valeurs ci-dessous sont des estimations pédagogiques et non des mesures issues d'entretiens réels.

Échelles retenues :
- Portée : de 1 à 5.
- Impact : 0,25 (faible), 0,5 (limité), 1 (moyen), 2 (fort), 3 (très fort).
- Confiance : de 0 à 1.
- Effort : de 1 à 5, où 5 représente l'effort le plus important.
Priorité	Domaine	Reach	Impact	Confidence	Effort	Score RICE
1	Gouvernance et protection des données	5	3	0,7	4	2,63
2	Centralisation et fiabilisation des données	5	3	0,8	5	2,40
3	Entrepôt décisionnel OMEGA BI	4	3	0,8	4	2,40
4	API Omega Data API	4	2	0,8	3	2,13
5	Data Lake OMEGA LAKE	3	2	0,7	5	0,84
Interprétation
La gouvernance et la protection des données apparaissent comme des priorités transverses, car elles concernent l'ensemble des briques du programme.

La centralisation des données et la construction de l'entrepôt décisionnel présentent également un intérêt élevé pour répondre aux besoins opérationnels et décisionnels.

L'API constitue un moyen essentiel de partager les données consolidées.

Le Data Lake représente un axe d'évolution important pour anticiper l'intégration des données massives et des flux IoT.

Cette priorisation est indicative et pourra être révisée lors de la planification détaillée.
7. Objectifs SMART
Les objectifs suivants traduisent les attentes du programme en résultats vérifiables.
Objectif	Formulation SMART	Indicateur de validation
O1 — Centraliser les données	Collecter, nettoyer et consolider les données provenant des sources FluxPro, TransFlow, du portail transporteur, des fichiers clients et de l'historique avant la clôture du bloc 2.	Cinq catégories de sources prises en charge et jeu de données consolidé documenté.
O2 — Exposer les données	Développer et documenter une API REST sécurisée permettant aux équipes BI et Data Science d'accéder au jeu de données consolidé avant la clôture du bloc 2.	API opérationnelle, documentation OpenAPI, authentification et autorisation vérifiées.
O3 — Construire OMEGA BI	Créer l'entrepôt décisionnel et ses datamarts Exploitation et Commercial avant la clôture du bloc 3.	Modèles, tables de faits et dimensions, pipelines ETL et procédures de test disponibles.
O4 — Mettre en place OMEGA LAKE	Mettre en œuvre l'architecture Raw, Staging et Curated, l'ingestion batch et l'ingestion temps réel avant la clôture du bloc 4.	Environnement de test opérationnel, sources IoT intégrées et catalogue connecté.
O5 — Assurer la gouvernance	Intégrer les exigences RGPD, les droits d'accès par groupes, les règles de cycle de vie, le RGESN et l'accessibilité tout au long du programme.	Registres, matrices de droits, procédures et éléments de vérification documentés.
Ces objectifs sont spécifiques, mesurables par des livrables, réalisables au regard du pack technique fourni, pertinents par rapport aux besoins exprimés et associés à la fin de chaque bloc.
8. Conclusion de l'étude de faisabilité
L'analyse du contexte, des besoins simulés, du périmètre fonctionnel, des ressources disponibles et des contraintes montre que le programme DATA CORE répond à une problématique clairement identifiée : la dispersion, l'hétérogénéité et le manque de supervision des données d'Omega Logistics.

La mise en place d'une infrastructure centralisée, d'une API, d'un entrepôt décisionnel et d'un Data Lake constitue une réponse cohérente aux quatre attentes de la Direction des Opérations.

La faisabilité pédagogique est favorable grâce aux jeux de données, à l'API fournie, aux acteurs fictifs identifiés et au budget indicatif de 180 000 €.

La réussite du programme dépendra toutefois de la bonne coordination des équipes, de la maîtrise de la qualité des données, de la sécurisation des accès et de l'intégration des exigences RGPD, RGESN et RGAA.

Avis final : le lancement du programme DATA CORE est favorable dans le cadre du projet pédagogique, sous réserve de la prise en compte des conditions et points de vigilance identifiés dans cette étude.
Référence : Cahier des charges — Projet guidé DATA CORE, sections 2, 3, 5 et 9, pages 3 à 8 et 15.
