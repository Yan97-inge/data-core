-- ============================================================
-- DATA CORE - OMEGA LOGISTICS
-- Bloc 3 : alimentation ETL du Data Warehouse OMEGA BI
-- Source : public.historique_expeditions
-- Grain : une ligne par expédition historique
-- Chargement transactionnel et réexécutable
-- ============================================================

BEGIN;

-- ------------------------------------------------------------
-- 1. DIMENSION CLIENT
-- Initialisation d'une première version par client.
-- La date de début correspond à la première expédition connue.
-- Aucun changement historique n'est inventé.
-- ------------------------------------------------------------
INSERT INTO omega_bi.dim_client (
    nom_client,
    date_debut_validite,
    date_fin_validite,
    est_courant
)
SELECT
    client,
    MIN(date_expedition),
    NULL,
    TRUE
FROM public.historique_expeditions
GROUP BY client
ON CONFLICT (nom_client) WHERE est_courant = TRUE
DO NOTHING;

-- ------------------------------------------------------------
-- 2. DIMENSION SITE
-- ------------------------------------------------------------
INSERT INTO omega_bi.dim_site (nom_site)
SELECT DISTINCT entrepot
FROM public.historique_expeditions
ON CONFLICT (nom_site) DO NOTHING;

-- ------------------------------------------------------------
-- 3. DIMENSION PRODUIT
-- La source contient des catégories, pas des SKU.
-- ------------------------------------------------------------
INSERT INTO omega_bi.dim_produit (categorie_produit)
SELECT DISTINCT categorie_produit
FROM public.historique_expeditions
ON CONFLICT (categorie_produit) DO NOTHING;

-- ------------------------------------------------------------
-- 4. DIMENSION STATUT
-- ------------------------------------------------------------
INSERT INTO omega_bi.dim_statut (libelle_statut)
SELECT DISTINCT statut
FROM public.historique_expeditions
ON CONFLICT (libelle_statut) DO NOTHING;

-- ------------------------------------------------------------
-- 5. DIMENSION TEMPS
-- Une ligne par date distincte présente dans la source.
-- Clé au format AAAAMMJJ.
-- ------------------------------------------------------------
INSERT INTO omega_bi.dim_temps (
    temps_key,
    date_complete,
    jour,
    mois,
    nom_mois,
    trimestre,
    annee
)
SELECT DISTINCT
    TO_CHAR(date_expedition, 'YYYYMMDD')::INTEGER,
    date_expedition,
    EXTRACT(DAY FROM date_expedition)::INTEGER,
    EXTRACT(MONTH FROM date_expedition)::INTEGER,
    CASE EXTRACT(MONTH FROM date_expedition)::INTEGER
        WHEN 1 THEN 'Janvier'
        WHEN 2 THEN 'Fevrier'
        WHEN 3 THEN 'Mars'
        WHEN 4 THEN 'Avril'
        WHEN 5 THEN 'Mai'
        WHEN 6 THEN 'Juin'
        WHEN 7 THEN 'Juillet'
        WHEN 8 THEN 'Aout'
        WHEN 9 THEN 'Septembre'
        WHEN 10 THEN 'Octobre'
        WHEN 11 THEN 'Novembre'
        WHEN 12 THEN 'Decembre'
    END,
    EXTRACT(QUARTER FROM date_expedition)::INTEGER,
    EXTRACT(YEAR FROM date_expedition)::INTEGER
FROM public.historique_expeditions
ON CONFLICT (temps_key) DO NOTHING;

-- ------------------------------------------------------------
-- 6. TABLE DE FAITS
-- Résolution des clés étrangères par jointures.
-- Le client est sélectionné selon sa période de validité.
-- ------------------------------------------------------------
INSERT INTO omega_bi.fait_expedition_historique (
    id_source,
    client_key,
    site_key,
    produit_key,
    temps_key,
    statut_key,
    poids_kg,
    delai_livraison_jours,
    cout_transport_eur
)
SELECT
    h.id,
    c.client_key,
    s.site_key,
    p.produit_key,
    t.temps_key,
    st.statut_key,
    h.poids_kg,
    h.delai_livraison_jours,
    h.cout_transport_eur
FROM public.historique_expeditions h
JOIN omega_bi.dim_client c
    ON c.nom_client = h.client
   AND h.date_expedition >= c.date_debut_validite
   AND (
       c.date_fin_validite IS NULL
       OR h.date_expedition < c.date_fin_validite
   )
JOIN omega_bi.dim_site s
    ON s.nom_site = h.entrepot
JOIN omega_bi.dim_produit p
    ON p.categorie_produit = h.categorie_produit
JOIN omega_bi.dim_temps t
    ON t.date_complete = h.date_expedition
JOIN omega_bi.dim_statut st
    ON st.libelle_statut = h.statut
ON CONFLICT (id_source) DO NOTHING;

COMMIT;

-- ------------------------------------------------------------
-- 7. CONTROLES POST-CHARGEMENT
-- ------------------------------------------------------------

SELECT 'dim_client' AS table_name, COUNT(*) AS nombre_lignes
FROM omega_bi.dim_client
UNION ALL
SELECT 'dim_site', COUNT(*) FROM omega_bi.dim_site
UNION ALL
SELECT 'dim_produit', COUNT(*) FROM omega_bi.dim_produit
UNION ALL
SELECT 'dim_statut', COUNT(*) FROM omega_bi.dim_statut
UNION ALL
SELECT 'dim_temps', COUNT(*) FROM omega_bi.dim_temps
UNION ALL
SELECT 'fait_expedition_historique',
       COUNT(*) FROM omega_bi.fait_expedition_historique;

-- Nombre de lignes sources non chargées.
SELECT
    COUNT(*) AS expeditions_non_chargees
FROM public.historique_expeditions h
LEFT JOIN omega_bi.fait_expedition_historique f
    ON f.id_source = h.id
WHERE f.id_source IS NULL;

-- Vérification des identifiants sources en doublon.
SELECT
    COUNT(*) - COUNT(DISTINCT id_source) AS doublons_id_source
FROM omega_bi.fait_expedition_historique;
