# C5 — Planification du programme DATA CORE

**Projet :** Refonte de l’infrastructure de données d’Omega Logistics

**Version :** 1.0 — Proposition prévisionnelle

**Périmètre :** Blocs 1 à 4

**Référence budgétaire :** 180 000 € selon le cahier des charges

> **Statut du document :** ce planning constitue une proposition de référence. Les durées, charges, jalons et affectations sont des estimations à valider avec les responsables. Le budget est celui indiqué dans le cahier des charges ; il ne constitue pas un relevé de dépenses réelles.

## 1. Objectifs de la planification

La planification vise à organiser la réalisation du programme DATA CORE en quatre phases cohérentes, à maîtriser les dépendances entre les blocs et à rendre visibles les livrables attendus.

Les objectifs de pilotage sont les suivants :

- donner une vision partagée du calendrier et des responsabilités ;

- sécuriser les prérequis techniques avant de lancer les développements dépendants ;

- suivre les coûts par bloc et par phase ;

- contrôler la qualité des livrables à chaque jalon ;

- anticiper les risques de retard, d'indisponibilité des ressources et de difficulté d'intégration ;

- faciliter les arbitrages du comité de suivi.

## 2. Découpage en quatre phases

| Phase | Période prévisionnelle | Objectif | Livrables principaux |
|---|---|---|---|
| Bloc 1 — Cadrage et pilotage | M1 | Définir les besoins, les données, l'architecture et l'organisation du programme | Étude de faisabilité, topographie des données, architecture cible, veille, planification, gouvernance et communication |
| Bloc 2 — Intégration et API | M2 à M3 | Centraliser les données et exposer des accès contrôlés | API, mécanismes d'intégration, contrôles d'accès, tests et documentation |
| Bloc 3 — Entrepôt décisionnel | M3 à M4 | Structurer les données pour l'analyse et le pilotage | Modèle décisionnel, dimensions, faits, indicateurs et vues SQL |
| Bloc 4 — Data Lake et IoT | M4 à M6 | Organiser les données IoT et les flux batch et streaming | Zones Raw, Staging et Curated, catalogue, contrôles qualité, traçabilité et pseudonymisation |

Les chevauchements entre les phases sont volontaires. Ils permettent de préparer les travaux suivants sans attendre la clôture complète du bloc précédent. Ils supposent toutefois que les interfaces, les formats et les règles de gestion soient suffisamment stabilisés.

## 3. Calendrier prévisionnel et jalons

Le programme est organisé sur six mois. M1 correspond au mois de lancement effectif, dont la date reste à fixer.

| Jalon | Échéance cible | Critère de validation |
|---|---|---|
| J1 — Cadrage validé | Fin M1 | Besoins, périmètre, cartographie, architecture et gouvernance examinés |
| J2 — Intégration/API validée | Fin M3 | API testée, accès contrôlés, données intégrées et documentation disponible |
| J3 — Entrepôt BI validé | Fin M4 | Modèle décisionnel chargé, contrôles effectués et indicateurs vérifiés |
| J4 — Data Lake validé | Fin M6 | Chaînes Raw, Staging et Curated vérifiées, catalogue et traçabilité disponibles |
| J5 — Clôture et transfert | Fin M6 | Bilan, documentation, réserves, transfert aux équipes et plan d'amélioration |

La validation d'un jalon ne repose pas uniquement sur la livraison d'un fichier ou d'un script. Elle doit également s'appuyer sur des critères vérifiables : tests, contrôles de données, documentation et acceptation par les parties prenantes concernées.

## 4. Diagramme de Gantt prévisionnel

Le diagramme ci-dessous présente les périodes de travail estimées. Il ne représente pas un historique d'exécution.

```mermaid
gantt
    title DATA CORE — Planning prévisionnel sur six mois
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section Bloc 1 — Cadrage
    Besoins et faisabilité        :a1, 2027-01-04, 8d
    Cartographie et architecture  :a2, after a1, 10d
    Planification et gouvernance  :a3, 2027-01-04, 30d

    section Bloc 2 — API et intégration
    Préparation des sources       :b1, 2027-02-01, 10d
    Développement API             :b2, after b1, 20d
    Tests et validation           :b3, after b2, 10d

    section Bloc 3 — Entrepôt BI
    Modélisation décisionnelle    :c1, 2027-03-01, 15d
    Chargement et transformations :c2, after c1, 15d
    Vues et contrôles KPI         :c3, after c2, 10d

    section Bloc 4 — Data Lake
    Ingestion Raw et Staging      :d1, 2027-04-01, 15d
    Curated et catalogue          :d2, after d1, 15d
    Streaming et validation       :d3, after d2, 15d
    Recette et transfert          :d4, after d3, 10d
```

**Note de lecture :** les dates du diagramme sont des dates illustratives pour rendre le Gantt exploitable. Elles devront être recalées sur la date réelle de lancement, les jours ouvrés, les congés et la disponibilité des intervenants. Les durées sont des estimations de planification et non des engagements contractuels.

## 5. Roadmap et dépendances

| Ordre | Activité | Dépendance principale | Résultat attendu |
|---|---|---|---|
| 1 | Cadrer les besoins et les usages | Disponibilité des parties prenantes | Périmètre fonctionnel partagé |
| 2 | Cartographier les sources et les flux | Accès aux sources et documentation | Inventaire et règles de circulation des données |
| 3 | Définir l'architecture cible | Cartographie et exigences de sécurité | Architecture validée |
| 4 | Développer l'intégration et l'API | Sources accessibles et contrats de données définis | Accès contrôlés aux données |
| 5 | Construire l'entrepôt BI | Données intégrées et règles métier clarifiées | Modèle décisionnel exploitable |
| 6 | Déployer les chaînes Data Lake | Sources IoT et règles de qualité définies | Données Raw, Staging et Curated traçables |
| 7 | Tester, documenter et transférer | Composants intégrés | Solution vérifiée et documentée |

Les dépendances critiques sont la disponibilité des données sources, la stabilité des identifiants et des formats, la validation des règles métier, la gestion des accès et la disponibilité des interlocuteurs métiers.

## 6. Équipe projet et responsabilités

Les rôles ci-dessous reprennent les acteurs identifiés dans le cadrage. Leur disponibilité et leur affectation effective devront être confirmées.

| Acteur ou fonction | Responsabilité proposée | Contribution attendue |
|---|---|---|
| Éléonore RAKOTO — Direction des Opérations | Sponsor | Arbitrages stratégiques, validation des objectifs et des jalons majeurs |
| Karim BELAÏD — Responsable du Pôle Data | Responsable opérationnel métier et données | Priorisation, validation des besoins, coordination du Pôle Data |
| Chef de projet DATA CORE | Pilotage du programme | Planning, risques, budget, décisions, coordination et reporting |
| Équipe Data / ingénierie | Réalisation technique | Intégration, API, qualité, entrepôt BI et Data Lake |
| Sophie MARTIN, Yanis DUPONT, Léa FONTAINE et Thomas NGUYEN | Contributions selon leurs fonctions à confirmer | Expertise, réalisation, tests ou validation selon affectation |
| Responsables des sites de Lyon, Lille et Marseille | Référents opérationnels | Validation des usages, des données et des processus logistiques |
| Représentants clients | Parties prenantes consultées | Retour sur les besoins et les usages des données |
| SupervIT | Prestataire / intervenant à encadrer | Contributions prévues au périmètre contractuel, suivi des livrables et des engagements |

Les responsabilités nominatives doivent être confirmées avant lancement. La liste ne signifie pas que chaque personne a déjà été affectée ou a participé aux travaux.

### 6.1 Matrice RACI simplifiée

**R :** réalise — **A :** responsable final — **C :** consulté — **I :** informé.

| Activité | Sponsor | Responsable Pôle Data | Chef de projet | Équipe technique | Référents sites | SupervIT |
|---|---|---|---|---|---|---|
| Valider les objectifs | A | R | C | I | C | I |
| Prioriser les besoins | I | A | R | C | C | I |
| Valider l'architecture | I | A | R | R | C | C |
| Réaliser les composants | I | C | A | R | I | R selon contrat |
| Valider les usages métier | I | A | R | C | R | I |
| Suivre le budget et les risques | I | C | A/R | I | I | C |
| Accepter les livrables majeurs | A | R | R | C | C | C |

Cette matrice est une proposition de gouvernance. Elle devra être ajustée selon les délégations réelles et le contrat de SupervIT.

## 7. Budget prévisionnel

Le budget de référence fourni par le cahier des charges est de 180 000 €.

| Bloc | Budget de référence | Part du budget |
|---|---:|---:|
| Bloc 1 — Cadrage et pilotage | 25 000 € | 13,89 % |
| Bloc 2 — API et intégration | 45 000 € | 25,00 % |
| Bloc 3 — Entrepôt BI | 55 000 € | 30,56 % |
| Bloc 4 — Data Lake et IoT | 55 000 € | 30,55 % |
| **Total** | **180 000 €** | **100 %** |

*Les pourcentages sont arrondis à deux décimales. Un ajustement de 0,01 point sur le bloc 4 permet de conserver un total affiché de 100,00 %. *

Ces montants sont repris du cahier des charges. Aucun montant de dépense réelle, de commande ou de facture n'est disponible dans les éléments examinés. Il ne faut donc pas présenter ces chiffres comme des coûts consommés.

### 7.1 Méthode de suivi budgétaire proposée

Pour chaque bloc, le chef de projet tient un tableau de suivi comportant :

- budget de référence ;

- budget engagé, sur la base des commandes validées ;

- dépenses constatées, sur justificatifs ;

- reste à engager ;

- prévision à terminaison ;

- écart en euros et en pourcentage ;

- explication des écarts et décision associée.

Les écarts significatifs sont analysés lors du comité de suivi. Toute modification du budget de référence doit être documentée et validée par l'autorité compétente.

## 8. Organisation agile et Scrum board

Une organisation agile est proposée pour les travaux de réalisation, avec des sprints de deux semaines. Les jalons de validation restent pilotés à l'échelle du programme.

### 8.1 Rituels proposés

| Rituel | Fréquence | Objectif | Participants |
|---|---|---|---|
| Sprint planning | Début de sprint | Définir l'objectif et les tâches du sprint | Équipe projet et responsable produit |
| Point d'avancement | Quotidien ou trois fois par semaine | Identifier les blocages et coordonner le travail | Équipe de réalisation |
| Sprint review | Fin de sprint | Présenter les éléments terminés et recueillir les retours | Équipe et parties prenantes concernées |
| Rétrospective | Fin de sprint | Améliorer l'organisation et les pratiques | Équipe projet |
| Comité de suivi | Mensuel | Arbitrer les risques, le budget et les jalons | Sponsor, Pôle Data, chef de projet et intervenants concernés |

### 8.2 Scrum board initial proposé

Ce tableau constitue un backlog de démarrage. Les colonnes ne décrivent pas l'état réel d'exécution des travaux.

| À faire | En cours | À valider | Terminé |
|---|---|---|---|
| Confirmer les responsables et disponibilités | Aucun élément affecté à ce stade | Aucun élément à valider à ce stade | Aucun élément déclaré terminé dans ce backlog |
| Valider les règles métier prioritaires |  |  |  |
| Définir les contrats de données |  |  |  |
| Formaliser les critères de recette |  |  |  |
| Planifier les tests d'intégration |  |  |  |
| Préparer le transfert et la documentation |  |  |  |

Les tâches sont déplacées uniquement après constat de leur état réel. Une tâche n'est considérée comme terminée que si ses critères d'acceptation sont satisfaits.

## 9. Suivi de l'avancement et critères de pilotage

Les indicateurs suivants sont proposés pour le suivi du programme :

| Indicateur | Méthode de suivi | Fréquence |
|---|---|---|
| Avancement des livrables | Livrables acceptés / livrables prévus | Mensuelle |
| Respect des jalons | Jalons atteints à la date prévue | Mensuelle |
| Consommation budgétaire | Dépenses constatées / budget de référence | Mensuelle |
| Prévision budgétaire | Prévision à terminaison comparée au budget | Mensuelle |
| Qualité des données | Taux de rejets, anomalies et contrôles réussis | À chaque exécution, synthèse mensuelle |
| Qualité logicielle | Résultats des tests automatisés et de recette | À chaque livraison |
| Risques ouverts | Nombre, criticité, responsable et échéance | Mensuelle |

Les indicateurs doivent être alimentés par des éléments vérifiables : comptes rendus, résultats de tests, rapports d'exécution, justificatifs financiers et validations de livrables.

## 10. Principaux risques de planning

| Risque | Effet possible | Mesure de maîtrise proposée |
|---|---|---|
| Retard d'accès aux sources | Décalage de l'intégration | Identifier les propriétaires et prérequis dès M1 |
| Formats ou règles métier instables | Reprises de développement | Valider les contrats de données et les règles avant intégration |
| Indisponibilité des experts | Retard de validation | Prévoir des suppléants et des créneaux de validation |
| Défauts de qualité des données | Indicateurs erronés et rejets | Mettre en place des contrôles et un processus de correction |
| Difficultés de sécurité et de conformité | Blocage de mise en service | Faire valider les habilitations, la conservation et les mesures de protection |
| Dépendance au prestataire | Retard ou perte de maîtrise | Formaliser les livrables, critères d'acceptation et transfert de compétences |
| Dépassement budgétaire | Arbitrages nécessaires | Suivi mensuel des engagements et prévisions à terminaison |

## 11. Conditions de réussite et validation

Le planning sera considéré comme suffisamment cadré lorsque :

1. les responsables et leurs disponibilités auront été confirmés ;

2. les dates de lancement et de fin auront été fixées ;

3. les dépendances et prérequis techniques auront été validés ;

4. les critères d'acceptation de chaque jalon auront été approuvés ;

5. le budget de référence aura été confirmé par le sponsor ;

6. les modalités de suivi de SupervIT auront été formalisées ;

7. les risques majeurs auront un responsable et une action de maîtrise.

## 12. Conclusion

Cette planification propose un déroulement progressif de DATA CORE sur six mois, structuré en quatre phases et articulé autour de jalons de validation. Elle associe une répartition budgétaire issue du cahier des charges, une organisation d'équipe proposée, une démarche agile et un dispositif de suivi.

Le planning constitue une base de discussion et d'arbitrage. Il devra être ajusté après confirmation des ressources, des dates, des contraintes opérationnelles et des engagements contractuels. Cette distinction entre données établies et hypothèses de pilotage garantit une présentation transparente et défendable du programme.
