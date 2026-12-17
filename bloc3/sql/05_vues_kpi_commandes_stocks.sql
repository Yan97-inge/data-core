-- ============================================================
-- DATA CORE - OMEGA LOGISTICS
-- Bloc 3 : vues KPI Commandes et Stocks
-- ============================================================

-- 1. KPI COMMANDES PAR CLIENT, SITE ET ANNEE
CREATE OR REPLACE VIEW omega_bi.v_kpi_commandes_annuelles AS
SELECT
    c.nom_client,
    s.nom_site,
    t.annee,
    COUNT(DISTINCT f.id_commande_source) AS nombre_commandes,
    COUNT(*) AS nombre_lignes_commande,
    SUM(f.quantite) AS quantite_totale,
    ROUND(SUM(f.poids_total_kg), 2) AS poids_total_kg
FROM omega_bi.fait_commande f
JOIN omega_bi.dim_client c
    ON c.client_key = f.client_key
JOIN omega_bi.dim_site s
    ON s.site_key = f.site_key
JOIN omega_bi.dim_temps t
    ON t.temps_key = f.temps_key
GROUP BY
    c.nom_client,
    s.nom_site,
    t.annee;

-- 2. KPI COMMANDES PAR STATUT
CREATE OR REPLACE VIEW omega_bi.v_kpi_statuts_commandes AS
SELECT
    st.libelle_statut,
    COUNT(DISTINCT f.id_commande_source) AS nombre_commandes,
    COUNT(*) AS nombre_lignes_commande,
    SUM(f.quantite) AS quantite_totale,
    ROUND(SUM(f.poids_total_kg), 2) AS poids_total_kg
FROM omega_bi.fait_commande f
JOIN omega_bi.dim_statut_commande st
    ON st.statut_commande_key = f.statut_commande_key
GROUP BY st.libelle_statut;

-- 3. KPI STOCKS PAR DATE, SITE ET SKU
CREATE OR REPLACE VIEW omega_bi.v_kpi_stocks_par_observation AS
SELECT
    t.date_complete,
    s.nom_site,
    sku.sku,
    sku.libelle,
    sku.categorie,
    SUM(f.quantite) AS quantite_observee,
    ROUND(SUM(f.poids_total_kg), 2) AS poids_observe_kg
FROM omega_bi.fait_stock f
JOIN omega_bi.dim_sku sku
    ON sku.sku_key = f.sku_key
JOIN omega_bi.dim_site s
    ON s.site_key = f.site_key
JOIN omega_bi.dim_temps t
    ON t.temps_key = f.temps_key
GROUP BY
    t.date_complete,
    s.nom_site,
    sku.sku,
    sku.libelle,
    sku.categorie;
