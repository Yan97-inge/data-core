# C5 --- Planification et pilotage du programme DATA CORE

**Projet :** Refonte de l'infrastructure de données d'Omega Logistics\
**Version :** 2.0 --- Bilan de la trajectoire réalisée et planification
des travaux restants\
**Périmètre :** Blocs 1 à 4\
**Budget de référence :** 180 000 € --- montant issu du cahier des
charges\
**Période documentée :** 24 août au 17 décembre 2026\
**Horizon prévisionnel complémentaire :** à partir de janvier 2027, sous
réserve d'arbitrage

> **Statut et méthode.** Ce document distingue les faits étayés par les
> livrables et l'historique Git, les estimations de pilotage et les
> propositions pour la suite. Les dates de commits constituent des
> preuves de versionnement ; elles ne permettent pas, à elles seules, de
> reconstituer les heures travaillées ni la durée exacte de chaque
> activité. Le budget de 180 000 € est une enveloppe de référence du
> cahier des charges, et non un relevé de dépenses, de commandes ou de
> coûts réellement consommés.

## 1. Objet et principes de planification

La planification du programme DATA CORE vise à organiser les travaux de
cadrage, d'intégration, de modélisation décisionnelle et de gestion des
données IoT. Elle fournit une lecture commune des objectifs, des
dépendances, des responsabilités, des jalons et des moyens.

La démarche repose sur cinq principes :

1.  **Traçabilité :** relier les étapes aux livrables, résultats de
    tests, rapports d'exécution et commits disponibles.
2.  **Distinction entre réalisé et prévisionnel :** ne pas présenter une
    proposition comme une réalisation effective.
3.  **Progressivité :** sécuriser les sources, les contrats de données
    et les règles de qualité avant l'industrialisation.
4.  **Pilotage par les preuves :** associer à chaque jalon des critères
    d'acceptation vérifiables.
5.  **Révision maîtrisée :** recalibrer les dates et charges après
    validation des ressources, des contraintes et des arbitrages.

## 2. Périmètre et découpage en quatre blocs

  -----------------------------------------------------------------------
  Bloc                    Finalité                Principaux livrables et
                                                  résultats disponibles
  ----------------------- ----------------------- -----------------------
  Bloc 1 --- Cadrage et   Définir les besoins,    C1 étude de faisabilité
  pilotage                les données,            ; C2 topographie des
                          l'architecture et       données ; C3
                          l'organisation          architecture AS IS/TO
                                                  BE ; C4 veille ; C5
                                                  planification ; C6
                                                  gouvernance ; C7
                                                  communication et
                                                  accompagnement

  Bloc 2 --- Intégration  Centraliser les données API FastAPI,
  et API                  et fournir un accès     configuration,
                          applicatif contrôlé     authentification par
                                                  clé, accès PostgreSQL,
                                                  pagination et filtres,
                                                  documentation et tests
                                                  automatisés

  Bloc 3 --- Entrepôt     Structurer les données  Schéma `omega_bi`,
  décisionnel             pour l'analyse          dimensions, faits, vues
                                                  KPI et scripts SQL

  Bloc 4 --- Data Lake et Organiser les flux IoT  Zones Raw, Staging et
  IoT                     batch et streaming      Curated, catalogue,
                                                  contrôles qualité,
                                                  manifestes, empreintes
                                                  SHA-256 et
                                                  pseudonymisation
                                                  HMAC-SHA256
  -----------------------------------------------------------------------

Le découpage est fonctionnel. Les blocs peuvent se chevaucher : la
cartographie et la préparation des sources alimentent les développements
API, BI et Data Lake. La mise en production industrielle reste distincte
du prototype démontré.

## 3. Chronologie historique du projet --- août à décembre 2026

### 3.1 Repères vérifiables

Le dépôt Git fournit des jalons datés qui permettent de retracer la
progression documentaire et technique.

| Date | Preuve Git ou résultat vérifié | Lecture dans la trajectoire |
|---|---|---|
| 24/08/2026 | `c763e69` — initialisation du dépôt | Démarrage versionné du dépôt DATA CORE. |
| 28/08/2026 | `fffe91c` — profilage et consolidation des clients ; `4b41f8d` — assainissement de l'exemple d'environnement | Premiers travaux de données et sécurisation de la configuration d'exemple. |
| 21/09/2026 | `840c108` — mise à jour du README | Structuration de la documentation projet. |
| 24/09/2026 | `1e5fce9` — collecte TransFlow, RFID, portail et historique | Élargissement des sources et collecte. |
| 22/10/2026 | `8adc0c2`, `2c275cd`, `94ee698`, `46e65fb` — requêtes SQL FluxPro, modèle de données, modèle MERISE et registre RGPD préparatoire | Formalisation du modèle, des extractions et des premiers éléments de gouvernance. |
| 17/12/2026 | `f7a6fe9` — implémentation des blocs 2, 3 et 4 ; commits `bc69537` à `8930433` pour C1 à C7 | Consolidation des composants techniques et finalisation des livrables de cadrage. |
**Précaution d'interprétation :** la chronologie ci-dessus est fondée
sur les dates de versionnement. Elle établit que des éléments étaient
présents dans le dépôt à ces dates ; elle ne permet pas d'affirmer que
chaque activité a commencé ou s'est achevée exactement le jour du
commit.

### 3.2 Gantt rétrospectif --- lecture par périodes documentées

Le diagramme suivant est une **reconstitution synthétique par mois**, et
non un relevé quotidien du temps passé. Les barres indiquent les
périodes pendant lesquelles des preuves de travaux correspondants
apparaissent dans l'historique disponible.

``` mermaid
gantt
    title DATA CORE — trajectoire documentée (août à décembre 2026)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y

    section Socle et données
    Initialisation du dépôt — preuve 24/08 :milestone, m1, 2026-08-24, 0d
    Profilage et consolidation clients — preuve 28/08 :a1, 2026-08-24, 2026-08-31
    Documentation et structuration :a2, 2026-09-01, 2026-09-30
    Collectes TransFlow, RFID, portail, historique — preuve 24/09 :milestone, m2, 2026-09-24, 0d

    section Modélisation et cadrage
    Modèle de données, MERISE, SQL, RGPD — preuves 22/10 :b1, 2026-10-01, 2026-10-31
    Formalisation architecture et livrables C1-C7 :b2, 2026-10-01, 2026-12-17

    section Réalisation technique et validation
    API, entrepôt BI et Data Lake — consolidation :c1, 2026-11-01, 2026-12-17
    Tests API — 10 tests réussis :milestone, m3, 2026-12-17, 0d
    Ingestion batch — 8 184 enregistrements acceptés :milestone, m4, 2026-12-17, 0d
    Ingestion streaming — 10 événements acceptés après correction :milestone, m5, 2026-12-17, 0d
    Push GitHub main synchronisé :milestone, m6, 2026-12-17, 0d
```

**Comment lire ce Gantt :** les jalons datés sont associés à des preuves
identifiables. Les barres mensuelles donnent une vue de synthèse de la
période documentée et ne doivent pas être interprétées comme une feuille
de temps. La réalisation technique des blocs 2 à 4 et la production des
livrables C1 à C7 ont été consolidées et versionnées le 17 décembre
2026.

### 3.3 Jalons historiques et critères de preuve

| Jalon | Date de preuve | Élément de preuve | Statut documentaire |
|---|---|---|---|
| J0 — Dépôt initialisé | 24/08/2026 | Commit `c763e69` | Atteint |
| J1 — Profilage et consolidation amorcés | 28/08/2026 | Commit `fffe91c` | Atteint |
| J2 — Collectes complémentaires versionnées | 24/09/2026 | Commit `1e5fce9` | Atteint |
| J3 — Modélisation et éléments de gouvernance documentés | 22/10/2026 | Commits SQL, modèle de données, MERISE et registre préparatoire | Atteint au regard des preuves versionnées |
| J4 — Blocs techniques consolidés | 17/12/2026 | Commit `f7a6fe9`, tests et vérifications techniques | Atteint au périmètre du prototype |
| J5 — Livrables C1 à C7 versionnés | 17/12/2026 | Commits `bc69537` à `8930433` | Atteint |
| J6 — Publication distante | 17/12/2026 | Push `main` vers `origin/main`, état `main...origin/main` | Atteint |
Le statut « atteint » signifie que les preuves indiquées existent. Il ne
vaut pas recette métier formelle, homologation de sécurité ou
autorisation de mise en production.

## 4. Travaux restant à planifier --- horizon à partir de janvier 2027

À la date de consolidation, les prototypes et livrables décrits sont
disponibles. La suite doit prioritairement traiter les limites et
prérequis identifiés avant toute industrialisation.

| Axe restant | Travaux proposés | Condition préalable / résultat attendu |
|---|---|---|
| Gouvernance et conformité | Faire valider les responsables de traitement, finalités, bases légales, durées de conservation, habilitations et mesures RGPD. | Validation par les responsables compétents ; registre et décisions formalisés. |
| Sécurité API et données | Remplacer les secrets pédagogiques, définir les rôles effectifs, appliquer les droits côté base, gérer la rotation et le stockage des secrets. | Modèle de menace et matrice d'habilitation validés. |
| Industrialisation Data Lake | Évaluer un stockage objet, la supervision, les reprises, la rétention et les contrôles d'accès. | Architecture cible, coûts et exploitation approuvés. |
| Qualité et observabilité | Définir les seuils, alertes, journaux, métriques, gestion des rejets et procédures d'incident. | SLO/SLA et règles métier validés. |
| BI et historisation | Confirmer les règles métier, compléter l'historisation SCD Type 2 et valider les indicateurs. | Règles de gestion et données sources disponibles. |
| Recette et transfert | Étendre les tests aux blocs 3 et 4, réaliser la recette métier, préparer la documentation d'exploitation et le transfert. | Critères d'acceptation et responsables nommés. |
### 4.1 Gantt prévisionnel indicatif des travaux futurs

Les dates ci-dessous sont une **proposition de séquencement à
arbitrer**, pas un engagement ni un constat de travaux réalisés. Elles
supposent une décision de poursuite et la disponibilité des équipes.

``` mermaid
gantt
    title DATA CORE — proposition de travaux restants (à valider)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y

    section Gouvernance et sécurité
    Valider conformité, rôles et conservation :p1, 2027-01-04, 20d
    Renforcer secrets et habilitations :p2, after p1, 20d

    section Industrialisation des plateformes
    Cible de stockage et exploitation Data Lake :p3, 2027-01-18, 25d
    Supervision, reprise et alerting :p4, after p3, 20d

    section BI et qualité
    Valider règles KPI et historisation :p5, 2027-01-18, 25d
    Étendre tests et contrôles qualité :p6, after p5, 20d

    section Recette et transfert
    Recette métier et sécurité :p7, 2027-03-01, 15d
    Documentation et transfert :p8, after p7, 10d
```

**Hypothèses :** calendrier de travail indicatif à compter du 4 janvier
2027, à recalibrer selon les jours ouvrés, congés, contrats,
disponibilités et décisions de gouvernance. Les tâches peuvent se
chevaucher lorsque les dépendances le permettent.

## 5. Roadmap et dépendances

  ------------------------------------------------------------------------
                  Ordre Activité         Dépendance       Livrable /
                                                          critère de
                                                          sortie
  --------------------- ---------------- ---------------- ----------------
                      1 Valider les      Disponibilité    Règles et
                        besoins et       des métiers      priorités
                        règles métier                     approuvées

                      2 Cartographier    Accès et         Cartographie et
                        les sources et   propriétaires de contrats de
                        flux             sources          données

                      3 Valider          Cartographie,    Architecture
                        l'architecture   risques et       cible arbitrée
                        et les exigences exigences
                        de sécurité

                      4 Renforcer l'API  Modèle de rôles, Tests d'accès
                        et les           secrets et       positifs et
                        habilitations    droits DB        négatifs

                      5 Consolider       Règles KPI et    Indicateurs
                        l'entrepôt       qualité des      validés,
                        décisionnel      données          historisation
                                                          spécifiée

                      6 Industrialiser   Stockage,        Pipelines
                        les pipelines    rétention,       observables et
                        Data Lake        supervision      rejouables

                      7 Réaliser recette Composants       PV de recette,
                        et transfert     stabilisés       documentation et
                                                          transfert
  ------------------------------------------------------------------------

Les dépendances critiques sont la disponibilité des sources, la
stabilité des identifiants, la validation des règles métier, l'arbitrage
des durées de conservation, la définition des habilitations et la
disponibilité des interlocuteurs.

## 6. Équipe projet et responsabilités proposées

Les rôles ci-dessous reprennent les acteurs identifiés dans le cadrage.
Les affectations et disponibilités réelles restent à confirmer.

  -----------------------------------------------------------------------
  Acteur / fonction       Rôle proposé            Contribution attendue
  ----------------------- ----------------------- -----------------------
  Éléonore RAKOTO ---     Sponsor                 Arbitrages stratégiques
  Direction des                                   et validation des
  Opérations                                      objectifs

  Karim BELAÏD ---        Responsable             Priorisation, règles
  Responsable du Pôle     opérationnel métier et  métier et coordination
  Data                    données

  Chef de projet DATA     Pilotage du programme   Planning, risques,
  CORE                                            budget, décisions et
                                                  reporting

  Équipe Data /           Réalisation technique   Intégration, API,
  ingénierie                                      qualité, BI et Data
                                                  Lake

  Sophie MARTIN, Yanis    Contributions selon     Expertise, réalisation,
  DUPONT, Léa FONTAINE et fonctions à confirmer   tests ou validation
  Thomas NGUYEN                                   selon affectation

  Responsables des sites  Référents opérationnels Validation des usages
  de Lyon, Lille et                               et processus
  Marseille                                       logistiques

  Représentants clients   Parties prenantes       Retour sur besoins et
                          consultées              usages des données

  SupervIT                Prestataire /           Contributions selon
                          intervenant             contrat, livrables et
                                                  transfert
  -----------------------------------------------------------------------

Cette liste est une proposition de répartition. Elle ne prouve pas que
chaque personne a été affectée ou a participé aux travaux.

## 7. Matrice RACI simplifiée

**R --- Responsible :** réalise l'activité.\
**A --- Accountable :** porte la responsabilité finale et valide.\
**C --- Consulted :** est consulté.\
**I --- Informed :** est informé.

  ---------------------------------------------------------------------------------------
  Activité         Sponsor    Responsable   Chef de    Équipe      Référents   SupervIT
                              Pôle Data     projet     technique   sites
  ---------------- ---------- ------------- ---------- ----------- ----------- ----------
  Valider les      A          R             C          I           C           I
  objectifs

  Prioriser les    I          A             R          C           C           I
  besoins

  Valider          I          A             R          R           C           C
  l'architecture

  Réaliser les     I          C             A          R           I           R selon
  composants                                                                   contrat

  Valider les      I          A             R          C           R           I
  usages métier

  Suivre budget et I          C             A/R        I           I           C
  risques

  Accepter les     A          R             R          C           C           C
  livrables
  majeurs
  ---------------------------------------------------------------------------------------

Cette matrice est à adapter aux délégations réelles, à l'organisation et
au contrat du prestataire.

## 8. Budget de référence et méthode de suivi

Le cahier des charges fournit une enveloppe de référence de **180 000
€**. La ventilation ci-dessous reprend cette référence.

  Bloc                               Budget de référence           Part
  -------------------------------- --------------------- --------------
  Bloc 1 --- Cadrage et pilotage                25 000 €        13,89 %
  Bloc 2 --- API et intégration                 45 000 €        25,00 %
  Bloc 3 --- Entrepôt BI                        55 000 €        30,56 %
  Bloc 4 --- Data Lake et IoT                   55 000 €        30,56 %
  **Total**                                **180 000 €**   **100,00 %**

Les pourcentages sont arrondis individuellement à deux décimales. Leur somme affichée peut donc atteindre 100,01 %.

**Aucune dépense réelle n'est établie par les éléments disponibles.** Il
ne faut donc pas présenter cette ventilation comme des montants
consommés, engagés ou facturés.

### 8.1 Méthode de contrôle budgétaire proposée

Pour chaque bloc, le suivi périodique doit présenter :

-   budget de référence approuvé ;
-   commandes et engagements validés ;
-   dépenses constatées sur justificatifs ;
-   reste à engager ;
-   estimation du coût à terminaison ;
-   écart en euros et en pourcentage ;
-   explication de l'écart, responsable et décision.

Formules de suivi :

\[ `\text{Écart budgétaire}`{=tex} =
`\text{Coût prévisionnel à terminaison}`{=tex} -
`\text{Budget de référence}`{=tex} \]

\[ `\text{Taux de consommation}`{=tex} =
`\frac{\text{Dépenses constatées}}{\text{Budget de référence}}`{=tex}
`\times 100`{=tex} \]

Ces indicateurs ne peuvent être calculés qu'une fois les données
financières réelles disponibles.

## 9. Organisation agile et Scrum

Une organisation en sprints de deux semaines est proposée pour les
travaux de réalisation. Les jalons du programme restent suivis à une
échelle plus globale.

### 9.1 Rituels proposés

  -----------------------------------------------------------------------
  Rituel            Fréquence         Objectif          Participants
  ----------------- ----------------- ----------------- -----------------
  Sprint planning   Début de sprint   Définir           Équipe et
                                      l'objectif et les responsable
                                      tâches            produit

  Point             Quotidien ou      Identifier        Équipe de
  d'avancement      trois fois par    blocages et       réalisation
                    semaine           dépendances

  Sprint review     Fin de sprint     Présenter les     Équipe et parties
                                      résultats et      prenantes
                                      recueillir les
                                      retours

  Rétrospective     Fin de sprint     Améliorer les     Équipe projet
                                      pratiques

  Comité de         Mensuel,          Arbitrer risques, Sponsor, Pôle
  pilotage          proposition       budget et jalons  Data, chef de
                                                        projet et
                                                        intervenants
  -----------------------------------------------------------------------

Ces rituels sont une organisation cible proposée ; ils ne sont pas
présentés comme des réunions déjà tenues.

### 9.2 Backlog initial de travaux restants

  -----------------------------------------------------------------------
  À faire                             Critère de sortie
  ----------------------------------- -----------------------------------
  Confirmer responsables,             Rôles approuvés
  disponibilités et délégations

  Valider les règles métier et KPI    Définitions et calculs approuvés

  Définir les habilitations           Matrice d'accès et tests documentés
  effectives

  Définir conservation et purge       Durées approuvées et mécanismes
                                      spécifiés

  Étendre les tests aux blocs 3 et 4  Résultats automatisés et recette
                                      disponibles

  Préparer exploitation et transfert  Procédures, supervision et
                                      responsables identifiés
  -----------------------------------------------------------------------

Les colonnes « à faire », « en cours », « à valider » et « terminé » ne
doivent être mises à jour qu'après constat de l'état réel et
vérification des critères de sortie.

## 10. Indicateurs de pilotage proposés

  -----------------------------------------------------------------------
  Indicateur              Méthode de calcul /     Fréquence cible
                          observation
  ----------------------- ----------------------- -----------------------
  Avancement des          Livrables acceptés /    Mensuelle
  livrables               livrables prévus

  Respect des jalons      Jalons atteints à la    Mensuelle
                          date de référence

  Consommation budgétaire Dépenses constatées /   Mensuelle
                          budget de référence

  Prévision à terminaison Estimation du coût      Mensuelle
                          final comparée au
                          budget

  Qualité des données     Volumes acceptés,       À chaque exécution
                          rejetés et anomalies

  Qualité logicielle      Résultats de tests      À chaque livraison
                          automatisés et de
                          recette

  Risques ouverts         Nombre, criticité,      Mensuelle
                          responsable et échéance

  Exploitabilité          Incidents, reprises,    Selon supervision à
                          disponibilité et        définir
                          alertes
  -----------------------------------------------------------------------

Les indicateurs doivent être alimentés par des preuves : comptes rendus,
rapports d'exécution, résultats de tests, validations métier et
justificatifs financiers.

## 11. Principaux risques de planning et réponses

  -----------------------------------------------------------------------
  Risque                  Effet possible          Mesure de maîtrise
                                                  proposée
  ----------------------- ----------------------- -----------------------
  Retard d'accès aux      Décalage des            Identifier
  sources                 intégrations            propriétaires et
                                                  prérequis

  Règles métier instables Reprises de             Faire valider les
                          développement et KPI    définitions avant
                          incohérents             recette

  Indisponibilité des     Retard de validation    Planifier les créneaux
  experts                                         et prévoir des relais

  Qualité insuffisante    Rejets et analyses      Contrôles, seuils et
  des données             erronées                processus de correction

  Habilitations et        Blocage de mise en      Validation sécurité,
  conservation non        service                 juridique et métier
  arbitrées

  Dépendance au           Retard ou perte de      Critères d'acceptation
  prestataire             maîtrise                et transfert formalisés

  Écart budgétaire        Arbitrages nécessaires  Suivi mensuel des
                                                  engagements et
                                                  prévisions

  Absence de supervision  Détection tardive des   Définir journaux,
  industrialisée          incidents               métriques, alertes et
                                                  astreinte
  -----------------------------------------------------------------------

## 12. Conditions de réussite et validation des jalons futurs

La planification future sera suffisamment stabilisée lorsque :

1.  les responsables et disponibilités seront confirmés ;
2.  les dates de démarrage et de fin seront approuvées ;
3.  les dépendances et prérequis techniques seront validés ;
4.  les critères d'acceptation de chaque jalon seront approuvés ;
5.  le budget et les modalités de suivi seront confirmés ;
6.  les engagements de SupervIT seront rapprochés du contrat ;
7.  les risques majeurs auront un responsable et une action de maîtrise
    ;
8.  les validations sécurité, protection des données et exploitation
    seront obtenues avant mise en service.

## 13. Conclusion

Le projet DATA CORE est documenté dans le dépôt depuis le 24 août 2026.
Les commits et livrables retracent une progression portant sur le
profilage et la consolidation des données, la collecte de sources
complémentaires, la modélisation, puis la consolidation des blocs
techniques et des livrables C1 à C7 en décembre 2026.

Le présent document distingue cette trajectoire historique, étayée par
les traces disponibles, d'une proposition de travaux futurs à partir de
janvier 2027. Le budget de 180 000 € demeure une référence issue du
cahier des charges ; aucune consommation réelle n'est déduite. Les
dates, ressources et charges futures nécessitent un arbitrage.

Cette approche permet de présenter une planification transparente,
vérifiable et révisable, sans confondre réalisation, estimation et cible
d'industrialisation.

## Annexe A --- Références de traçabilité Git

  ------------------------------------------------------------------------
  Commit                                        Date Objet
  --------------------- ---------------------------- ---------------------
  `c763e69`                               24/08/2026 Initialisation du
                                                     projet

  `fffe91c`                               28/08/2026 Profilage et
                                                     consolidation clients

  `840c108`                               21/09/2026 Mise à jour du README

  `1e5fce9`                               24/09/2026 Collecte TransFlow,
                                                     RFID, portail et
                                                     historique

  `8adc0c2`                               22/10/2026 Requêtes SQL FluxPro

  `2c275cd`                               22/10/2026 Modèle de données
                                                     PostgreSQL

  `94ee698`                               22/10/2026 Modèle MERISE

  `46e65fb`                               22/10/2026 Registre RGPD
                                                     préparatoire

  `f7a6fe9`                               17/12/2026 Implémentation des
                                                     blocs 2, 3 et 4

  `bc69537` à `8930433`                   17/12/2026 Livrables C1 à C7
  ------------------------------------------------------------------------

**Note :** les références Git sont des repères de versionnement. Elles
ne constituent ni des feuilles de temps ni des procès-verbaux de
validation métier.
