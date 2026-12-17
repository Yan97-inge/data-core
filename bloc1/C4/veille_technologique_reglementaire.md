# C4 — Veille technologique et réglementaire : DataOps, RGPD et RGAA

**Projet :** DATA CORE — Omega Logistics

**Date de la synthèse :** 17 décembre 2026

**Version :** 1.0

**Statut :** Première synthèse de veille — diffusion interne à réaliser et périodicité hebdomadaire à organiser.

## 1. Objectifs et périmètre de la veille

La veille vise à identifier les évolutions technologiques, réglementaires et méthodologiques susceptibles d'influencer la conception, la réalisation et l'exploitation de DATA CORE.

Trois axes sont suivis :

- **DataOps :** qualité, automatisation, fiabilité, observabilité et exploitation des pipelines de données.

- **RGPD :** protection des données personnelles, sécurité, maîtrise des accès et gestion des risques.

- **RGAA :** accessibilité des interfaces et de la documentation numérique.

Les informations recensées sont rapprochées des composants réellement présents dans le projet. Les recommandations ne sont pas présentées comme des fonctionnalités déjà déployées.

## 2. Synthèse de veille du 17 décembre 2026

### 2.1 DataOps — Fiabilité et observabilité des pipelines

**Sources consultées :** Google Cloud, documentation « Dataflow pipeline best practices » et « Detect potential failures by using observability ». https://docs.cloud.google.com/dataflow/docs/guides/pipeline-best-practices

Les recommandations consultées mettent notamment en avant :

- la testabilité et la réutilisation des traitements ;

- la mesure des performances et de la fiabilité ;

- la surveillance des métriques, des journaux et des traces ;

- la définition d'indicateurs permettant de détecter les erreurs et les dégradations.

**Application à DATA CORE :**

Le projet dispose déjà de traitements batch et streaming, de rapports de staging, de manifestes d'ingestion et de contrôles d'intégrité SHA-256.

Les améliorations prioritaires proposées sont :

1. Centraliser les journaux des traitements.

2. Suivre les volumes reçus, acceptés et rejetés.

3. Définir des seuils d'alerte sur les échecs et les retards d'ingestion.

4. Ajouter des tests automatisés pour les traitements des blocs 3 et 4.

5. Formaliser les objectifs de disponibilité et de délai de traitement.

**Priorité : élevée.** La traçabilité existe sous forme de rapports et manifestes, mais la supervision centralisée n'est pas encore déployée.

### 2.2 RGPD — Sécurité des données personnelles

**Sources consultées :**

- CNIL, *Guide de la sécurité des données personnelles*, version 2024. https://www.cnil.fr/sites/default/files/2024-03/cnil_guide_securite_personnelle_2024.pdf

Les ressources consultées rappellent l'importance de sécuriser les applications qui accèdent aux bases de données, de maîtriser les habilitations et de protéger les flux.

**Application à DATA CORE :**

Le projet manipule notamment des données de livraison, des coordonnées de géolocalisation, des identifiants de véhicules et des horodatages susceptibles de permettre une identification indirecte.

Mesures et améliorations proposées :

1. Maintenir les secrets hors du dépôt Git et organiser leur rotation.

2. Renforcer les habilitations différenciées des utilisateurs BI et Data Science.

3. Vérifier les droits réellement appliqués au niveau PostgreSQL.

4. Définir les durées de conservation et les modalités de suppression.

5. Évaluer les risques de réidentification liés aux coordonnées GPS et aux horodatages.

6. Vérifier les protections des communications, les sauvegardes et les procédures de restauration.

**Priorité : élevée.** La pseudonymisation des identifiants de véhicules est réalisée dans le prototype, mais elle ne constitue pas une anonymisation des données de géolocalisation.

### 2.3 RGAA — Accessibilité numérique

**Sources consultées :**

- Direction interministérielle du numérique (DINUM), référentiel officiel RGAA : https://accessibilite.numerique.gouv.fr/

- Méthode technique et critères de contrôle RGAA : https://accessibilite.numerique.gouv.fr/

Le référentiel consulté est le RGAA 4.1.2. La version 5 est en cours de rédaction, avec une publication annoncée pour fin 2026. Les travaux d'accessibilité en cours ne doivent pas être suspendus dans l'attente de cette version.

Les principes à prendre en compte sont :

- rendre les contenus perceptibles ;

- permettre une utilisation au clavier ;

- rendre les contenus compréhensibles ;

- assurer la compatibilité avec les technologies d'assistance.

**Application à DATA CORE :**

Aucune interface BI complète destinée aux utilisateurs finaux n'est actuellement identifiée dans les réalisations examinées.

Pour les futures interfaces et documentations, il est recommandé de :

1. Prévoir une navigation intégralement utilisable au clavier.

2. Garantir des contrastes suffisants.

3. Associer des libellés explicites aux champs et aux commandes.

4. Structurer les titres, tableaux et contenus.

5. Fournir des alternatives textuelles aux images informatives.

6. Ne jamais transmettre une information uniquement par la couleur.

7. Tester les interfaces avec des outils adaptés et des vérifications manuelles.

**Priorité : moyenne à élevée.** L'accessibilité doit être intégrée dès la conception des futures interfaces, et non ajoutée uniquement en fin de projet.

## 3. Tableau de synthèse et décisions proposées

| Domaine | Enseignement principal | Action recommandée | Priorité |
|---|---|---|---|
| DataOps | Observer et mesurer les pipelines | Centraliser les journaux et indicateurs | Élevée |
| DataOps | Renforcer la fiabilité | Étendre les tests automatisés | Élevée |
| RGPD | Maîtriser les accès aux données | Renforcer les habilitations et droits PostgreSQL | Élevée |
| RGPD | Limiter les risques de réidentification | Encadrer les données GPS et les durées de conservation | Élevée |
| RGAA | Anticiper l'accessibilité | Intégrer les critères RGAA dès la conception des interfaces | Moyenne à élevée |

## 4. Organisation proposée de la veille hebdomadaire

Une veille hebdomadaire est proposée selon le fonctionnement suivant :

| Étape | Action | Responsable proposé |
|---|---|---|
| 1 | Consulter les sources officielles et techniques | Référent veille / Pôle Data |
| 2 | Sélectionner les informations pertinentes | Référent veille |
| 3 | Évaluer les impacts sur DATA CORE | Équipe projet |
| 4 | Rédiger une synthèse courte | Référent veille |
| 5 | Diffuser la synthèse aux parties prenantes | Chef de projet |
| 6 | Enregistrer les décisions et actions | Chef de projet |

**Sources à surveiller régulièrement :**

- CNIL : https://www.cnil.fr/

- CERT-FR / ANSSI : https://www.cert.ssi.gouv.fr/

- RGAA / DINUM : https://accessibilite.numerique.gouv.fr/

- Google Cloud Dataflow : https://docs.cloud.google.com/dataflow/docs/guides/pipeline-best-practices

## 5. Modalités de communication

Chaque synthèse hebdomadaire devra être communiquée au Pôle Data, à la Direction des Opérations et aux membres concernés de l'équipe projet.

Le format de communication proposé comprend :

- le sujet et la date ;

- la source consultée ;

- l'information essentielle ;

- l'impact potentiel sur DATA CORE ;

- les décisions ou actions proposées ;

- le responsable et l'échéance éventuelle.

La présente synthèse constitue un support de diffusion. Sa transmission effective et les prochaines diffusions devront être tracées.

## 6. Limites et précautions

Cette première synthèse ne constitue pas un audit de conformité RGPD ou RGAA. Elle ne démontre pas non plus une supervision DataOps industrialisée.

Les recommandations sont formulées à partir des sources consultées et de l'état constaté du dépôt DATA CORE. Leur mise en œuvre nécessite une validation par les responsables concernés.

## 7. Conclusion

La veille fait ressortir trois enjeux prioritaires pour DATA CORE : fiabiliser et superviser les flux de données, renforcer la protection des données personnelles et intégrer l'accessibilité dès la conception des futures interfaces.

La mise en place d'une synthèse hebdomadaire partagée permettra de suivre les évolutions et de transformer les informations recueillies en décisions concrètes pour le projet.
