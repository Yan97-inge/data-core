# C7 — Plan de communication, support de lancement et documentation utilisateur

## 1. Objectifs

Ce document définit le dispositif de communication et d'accompagnement associé au programme DATA CORE d'Omega Logistics.

Les objectifs sont les suivants :

- informer les parties prenantes sur les objectifs, le périmètre et les étapes du programme ;

- expliquer les changements apportés aux pratiques de collecte, de centralisation et d'exploitation des données ;

- faciliter l'appropriation des outils et des procédures par les utilisateurs ;

- fournir une documentation claire, accessible et réutilisable ;

- recueillir les retours des utilisateurs et suivre les difficultés rencontrées.

Le présent document constitue une proposition de dispositif. Les communications, formations et actions de lancement devront être réalisées et tracées avant de pouvoir être considérées comme effectuées.

## 2. Publics concernés

| Public | Besoins d'information | Message principal |

|---|---|---|

| Direction et sponsor | Objectifs, budget, risques, résultats attendus | DATA CORE structure et fiabilise le patrimoine de données |

| Responsable du Pôle Data | Architecture, gouvernance, planning et arbitrages | Le programme organise les flux et les responsabilités |

| Équipe technique et Data | Sources, traitements, API, qualité et exploitation | Les traitements doivent être documentés, contrôlés et traçables |

| Responsables de sites | Impacts opérationnels, qualité et disponibilité des données | Les données des sites contribuent à une vision consolidée |

| Utilisateurs métier | Accès aux données, définitions et modalités d'utilisation | Les données doivent être comprises et utilisées selon des règles communes |

| Clients et partenaires concernés | Échanges de données et modalités d'accès | Les échanges sont encadrés selon les besoins et autorisations définis |

| Prestataire SupervIT | Périmètre, responsabilités et modalités de suivi | Les engagements et interventions doivent être suivis et documentés |

La liste des destinataires devra être validée par le sponsor et le responsable du Pôle Data avant diffusion.

## 3. Messages clés

Les communications devront s'appuyer sur des messages cohérents :

1\. **Centralisation :** rapprocher les données issues des différents systèmes et fichiers.

2\. **Qualité :** identifier les anomalies, doublons, valeurs manquantes et incohérences sans masquer les limites des données.

3\. **Traçabilité :** conserver les informations nécessaires sur les sources, traitements et contrôles.

4\. **Accessibilité :** faciliter l'accès aux données pour les personnes autorisées.

5\. **Sécurité et gouvernance :** encadrer les accès, la conservation et le traitement des données potentiellement personnelles.

6\. **Progressivité :** déployer les fonctionnalités par étapes, avec validation des utilisateurs.

Aucune communication ne devra présenter le projet comme totalement conforme au RGPD ou comme intégralement sécurisé sans vérifications et validations correspondantes.

## 4. Plan de communication

| Communication | Public | Canal proposé | Moment proposé | Responsable proposé |

|---|---|---|---|---|

| Présentation du programme | Toutes les parties prenantes | Réunion de lancement | Démarrage | Sponsor et chef de projet |

| Point d'avancement | Équipe projet | Réunion opérationnelle | Hebdomadaire | Chef de projet |

| Synthèse des décisions et risques | Direction et responsables concernés | Compte rendu | Après chaque COPIL | Chef de projet |

| Information sur les évolutions | Utilisateurs concernés | Courriel et espace documentaire | Avant chaque évolution importante | Responsable Pôle Data |

| Présentation des usages | Utilisateurs métier | Démonstration et atelier | Avant mise à disposition | Équipe Data |

| Retour d'expérience | Utilisateurs et responsables de sites | Questionnaire ou atelier | Après mise à disposition | Chef de projet |

| Bilan de phase | Sponsor et équipe projet | Réunion et synthèse écrite | Fin de phase | Chef de projet |

Les fréquences et canaux proposés devront être adaptés aux disponibilités des équipes et aux règles internes d'Omega Logistics.

## 5. Calendrier prévisionnel

Le calendrier ci-dessous est indicatif et cohérent avec la planification proposée dans le livrable C5.

| Étape | Action | Résultat attendu |

|---|---|---|

| Préparation | Identifier les destinataires et valider les messages | Liste de diffusion et messages validés |

| Lancement | Présenter les objectifs, le périmètre et les étapes | Compréhension commune du programme |

| Réalisation | Communiquer les avancées et les changements | Information régulière des parties prenantes |

| Préparation des usages | Produire les supports et organiser les démonstrations | Utilisateurs préparés |

| Mise à disposition | Diffuser le guide et présenter les fonctionnalités disponibles | Prise en main facilitée |

| Retour d'expérience | Recueillir les remarques et incidents | Actions d'amélioration identifiées |

## 6. Support de lancement du programme

Le support de lancement devra suivre la structure suivante.

### Diapositive 1 — Présentation

**DATA CORE — Refonte de l'infrastructure de données d'Omega Logistics**

Objectif : structurer, centraliser et fiabiliser les données de l'entreprise.

### Diapositive 2 — Contexte

Omega Logistics exploite plusieurs sources de données :

- WMS FluxPro ;

- TMS TransFlow ;

- fichiers transmis par les clients ;

- historique des expéditions ;

- données issues des capteurs IoT.

La diversité des sources nécessite une organisation commune des données.

### Diapositive 3 — Enjeux

- Réduire la fragmentation des données.

- Améliorer leur qualité et leur cohérence.

- Faciliter les échanges entre systèmes.

- Préparer l'exploitation décisionnelle.

- Encadrer les accès et les traitements.

### Diapositive 4 — Architecture cible

Présenter le cheminement général :

**Sources → Collecte → Raw → Staging → Curated → API / Entrepôt décisionnel / Exploitation**

Cette architecture représente la cible fonctionnelle. Les composants effectivement déployés et les éléments restant à mettre en œuvre devront être distingués pendant la présentation.

### Diapositive 5 — Organisation du programme

- Bloc 1 : cadrage et pilotage.

- Bloc 2 : collecte et exposition des données par API.

- Bloc 3 : entrepôt de données et exploitation décisionnelle.

- Bloc 4 : Data Lake et traitement des données IoT.

### Diapositive 6 — Gouvernance

Présenter les responsabilités proposées, les rituels de suivi, les modalités de décision et le suivi budgétaire définis dans C6.

### Diapositive 7 — Qualité et sécurité

- Contrôles de cohérence et de complétude.

- Traçabilité des traitements.

- Gestion des habilitations.

- Protection des données potentiellement personnelles.

- Conservation et archivage à définir et valider.

### Diapositive 8 — Résultats et limites

Présenter les réalisations vérifiées, les tests effectués, les résultats obtenus et les limites encore présentes.

Ne pas confondre prototype local, architecture cible et déploiement en production.

### Diapositive 9 — Accompagnement

- Documentation utilisateur.

- Démonstrations.

- Points de contact.

- Remontée des incidents et demandes.

- Amélioration continue.

### Diapositive 10 — Prochaines étapes

Présenter les prochaines actions, les responsables proposés et les validations attendues.

## 7. Documentation utilisateur — Bloc 1

### 7.1. Objet du bloc 1

Le bloc 1 définit le cadre du programme DATA CORE. Il permet de comprendre :

- pourquoi le programme est engagé ;

- quelles données et quels systèmes sont concernés ;

- quelle architecture est envisagée ;

- comment le programme doit être organisé et suivi ;

- quelles règles de gouvernance doivent être validées.

### 7.2. Documents de référence

| Document | Utilité |

|---|---|

| C1 — Étude de faisabilité | Comprendre le contexte, les objectifs, les opportunités et les contraintes |

| C2 — Topographie des données | Identifier les sources, les données, les flux et les modalités d'accès |

| C3 — Architecture AS IS / TO BE | Comprendre l'existant et l'architecture cible |

| C4 — Veille technologique et réglementaire | Identifier les recommandations et évolutions à surveiller |

| C5 — Planification du programme | Comprendre les phases, les ressources, le budget et les dépendances |

| C6 — Gouvernance et pilotage | Comprendre les responsabilités, les rituels et les modalités de suivi |

| C7 — Communication et accompagnement | Définir les modalités d'information et de prise en main |

### 7.3. Comment utiliser les documents

1\. Commencer par C1 pour comprendre les objectifs et le périmètre.

2\. Consulter C2 pour identifier les sources de données.

3\. Lire C3 pour comprendre les flux et l'architecture.

4\. Consulter C4 pour les points de vigilance technologiques et réglementaires.

5\. Utiliser C5 pour connaître le calendrier et les moyens prévisionnels.

6\. Consulter C6 pour connaître l'organisation et les règles de pilotage.

7\. Utiliser C7 pour préparer la communication et l'accompagnement.

### 7.4. Précautions d'utilisation

- Les plannings et budgets sont des propositions prévisionnelles, pas des dépenses ou engagements effectivement constatés.

- Les entretiens simulés de C1 sont des éléments pédagogiques fictifs et ne constituent pas des comptes rendus d'entretiens réels.

- Les architectures cibles ne signifient pas que tous les composants sont déployés.

- Les règles d'accès, de conservation et de gouvernance nécessitent des validations organisationnelles.

- Les données potentiellement personnelles doivent être manipulées selon les habilitations et règles applicables.

## 8. Accompagnement des utilisateurs

Le dispositif d'accompagnement proposé repose sur quatre actions.

### 8.1. Présentation

Organiser une présentation du programme, de ses objectifs, de son périmètre et de ses impacts.

### 8.2. Démonstration

Présenter les fonctionnalités réellement disponibles, en précisant les environnements utilisés et les limites des prototypes.

### 8.3. Assistance

Définir un point de contact pour les questions, anomalies et demandes d'évolution.

Les modalités de support et les délais de traitement devront être validés avec les équipes responsables et, le cas échéant, avec SupervIT.

### 8.4. Retour d'expérience

Recueillir les retours des utilisateurs sur :

- la compréhension des documents ;

- la facilité d'accès à l'information ;

- les difficultés rencontrées ;

- les besoins complémentaires ;

- les améliorations souhaitées.

Les retours devront être datés, analysés et associés à des actions lorsque cela est nécessaire.

## 9. Accessibilité des supports

Les documents et présentations devront respecter les principes suivants :

- utiliser des titres hiérarchisés et explicites ;

- privilégier un vocabulaire simple et définir les termes techniques ;

- assurer un contraste suffisant entre le texte et l'arrière-plan ;

- ne pas transmettre une information uniquement par la couleur ;

- ajouter des textes alternatifs pertinents aux images et schémas ;

- utiliser des tableaux lisibles avec des en-têtes identifiables ;

- prévoir une navigation cohérente au clavier pour les supports numériques interactifs ;

- fournir des sous-titres ou une transcription pour les contenus audiovisuels ;

- privilégier des formats accessibles et modifiables lorsque cela est possible.

Ces recommandations constituent des critères de conception. Elles ne valent pas certification de conformité RGAA : des vérifications devront être réalisées sur les supports effectivement diffusés.

## 10. Indicateurs de suivi

| Indicateur | Méthode de calcul ou de suivi | Objectif proposé |

|---|---|---|

| Communications réalisées | Nombre de communications diffusées / nombre prévu | Suivre l'exécution du plan |

| Participation | Participants / personnes invitées | Mesurer la participation |

| Documentation disponible | Documents publiés / documents prévus | Suivre la mise à disposition |

| Retours utilisateurs | Nombre de retours collectés et analysés | Identifier les besoins |

| Actions d'amélioration | Actions ouvertes, clôturées et en retard | Suivre les corrections |

| Accessibilité | Nombre de contrôles réalisés et anomalies corrigées | Améliorer l'accessibilité |

Les résultats ne seront renseignés qu'à partir de preuves datées. Aucun taux de participation ou de satisfaction ne doit être inventé.

## 11. Traçabilité et preuves attendues

Pour démontrer la réalisation effective du dispositif, les éléments suivants devront être conservés :

- versions datées des supports de communication ;

- invitations et listes de diffusion ;

- comptes rendus des réunions de lancement ;

- supports de présentation diffusés ;

- versions publiées des guides utilisateurs ;

- feuilles de présence ou traces de participation ;

- retours utilisateurs et questionnaires ;

- registre des demandes et incidents ;

- suivi des actions d'amélioration ;

- résultats des vérifications d'accessibilité.

À la date de rédaction, ce document formalise un dispositif proposé. Il ne constitue pas une preuve que les communications, formations ou réunions ont déjà eu lieu.

## 12. Conclusion

Le dispositif C7 complète le cadrage et le pilotage du programme DATA CORE en organisant l'information, la documentation et l'accompagnement des utilisateurs.

Sa mise en œuvre devra être validée par les responsables concernés, planifiée et suivie au moyen de preuves concrètes. L'objectif est de favoriser l'appropriation du programme tout en garantissant une information claire, accessible et cohérente avec l'état réel du projet.
