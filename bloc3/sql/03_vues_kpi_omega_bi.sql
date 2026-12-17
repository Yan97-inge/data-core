-- ============================================================
-- DATA CORE - OMEGA LOGISTICS
-- Bloc 3 : vues décisionnelles OMEGA BI
-- ============================================================

CREATE OR REPLACE VIEW omega_bi.v_kpi_expeditions_annuelles AS
SELECT
    c.nom_client,
    s.nom_site,
    t.annee,
    COUNT(*) AS nombre_expeditions,
    ROUND(SUM(f.poids_kg), 2) AS poids_total_kg,
    ROUND(AVG(f.cout_transport_eur), 2) AS cout_moyen_eur,
    ROUND(AVG(f.delai_livraison_jours), 2) AS delai_moyen_jours,
    COUNT(*) FILTER (
        WHERE st.libelle_statut = 'Livree'
    ) AS expeditions_livrees,
    COUNT(*) FILTER (
        WHERE st.libelle_statut = 'Retardee'
    ) AS expeditions_retardees,
    COUNT(*) FILTER (
        WHERE st.libelle_statut = 'Incident'
    ) AS expeditions_avec_incident,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE st.libelle_statut = 'Livree'
        ) / COUNT(*),
        2
    ) AS part_statut_livree_pct
FROM omega_bi.fait_expedition_historique f
JOIN omega_bi.dim_client c
    ON c.client_key = f.client_key
JOIN omega_bi.dim_site s
    ON s.site_key = f.site_key
JOIN omega_bi.dim_temps t
    ON t.temps_key = f.temps_key
JOIN omega_bi.dim_statut st
    ON st.statut_key = f.statut_key
GROUP BY c.nom_client, s.nom_site, t.annee;