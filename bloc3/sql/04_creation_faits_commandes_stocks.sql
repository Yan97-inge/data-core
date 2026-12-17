-- ============================================================
-- DATA CORE - OMEGA LOGISTICS
-- Bloc 3 : faits Commandes et Stocks
-- Sources : public.commandes, lignes_commande, produits,
--           entrepots et stocks
-- ============================================================

BEGIN;

-- 1. DIMENSION SKU : une ligne par produit de reference
CREATE TABLE omega_bi.dim_sku (
    sku_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_produit_source INTEGER NOT NULL UNIQUE,
    sku VARCHAR(20) NOT NULL UNIQUE,
    libelle VARCHAR(150) NOT NULL,
    categorie VARCHAR(50) NOT NULL,
    poids_kg NUMERIC(6,2) NOT NULL,
    temperature_dirigee BOOLEAN NOT NULL,
    client_key BIGINT NOT NULL,
    CONSTRAINT fk_sku_client
        FOREIGN KEY (client_key)
        REFERENCES omega_bi.dim_client(client_key),
    CONSTRAINT chk_sku_poids CHECK (poids_kg >= 0)
);

-- 2. DIMENSION DES STATUTS DE COMMANDES
CREATE TABLE omega_bi.dim_statut_commande (
    statut_commande_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    libelle_statut VARCHAR(50) NOT NULL UNIQUE
);

-- 3. FAIT COMMANDE : grain = une ligne de commande
CREATE TABLE omega_bi.fait_commande (
    fait_commande_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_ligne_source INTEGER NOT NULL UNIQUE,
    id_commande_source INTEGER NOT NULL,
    client_key BIGINT NOT NULL,
    site_key BIGINT NOT NULL,
    temps_key INTEGER NOT NULL,
    sku_key BIGINT NOT NULL,
    statut_commande_key BIGINT NOT NULL,
    quantite INTEGER NOT NULL,
    poids_unitaire_kg NUMERIC(6,2) NOT NULL,
    poids_total_kg NUMERIC(12,2) NOT NULL,

    CONSTRAINT fk_fc_client
        FOREIGN KEY (client_key)
        REFERENCES omega_bi.dim_client(client_key),
    CONSTRAINT fk_fc_site
        FOREIGN KEY (site_key)
        REFERENCES omega_bi.dim_site(site_key),
    CONSTRAINT fk_fc_temps
        FOREIGN KEY (temps_key)
        REFERENCES omega_bi.dim_temps(temps_key),
    CONSTRAINT fk_fc_sku
        FOREIGN KEY (sku_key)
        REFERENCES omega_bi.dim_sku(sku_key),
    CONSTRAINT fk_fc_statut
        FOREIGN KEY (statut_commande_key)
        REFERENCES omega_bi.dim_statut_commande(statut_commande_key),
    CONSTRAINT chk_fc_quantite CHECK (quantite > 0),
    CONSTRAINT chk_fc_poids CHECK (
        poids_unitaire_kg >= 0 AND poids_total_kg >= 0
    )
);

-- 4. FAIT STOCK : grain = une observation de stock
CREATE TABLE omega_bi.fait_stock (
    fait_stock_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_stock_source INTEGER NOT NULL UNIQUE,
    sku_key BIGINT NOT NULL,
    site_key BIGINT NOT NULL,
    temps_key INTEGER NOT NULL,
    quantite INTEGER NOT NULL,
    poids_unitaire_kg NUMERIC(6,2) NOT NULL,
    poids_total_kg NUMERIC(12,2) NOT NULL,

    CONSTRAINT fk_fs_sku
        FOREIGN KEY (sku_key)
        REFERENCES omega_bi.dim_sku(sku_key),
    CONSTRAINT fk_fs_site
        FOREIGN KEY (site_key)
        REFERENCES omega_bi.dim_site(site_key),
    CONSTRAINT fk_fs_temps
        FOREIGN KEY (temps_key)
        REFERENCES omega_bi.dim_temps(temps_key),
    CONSTRAINT chk_fs_quantite CHECK (quantite >= 0),
    CONSTRAINT chk_fs_poids CHECK (
        poids_unitaire_kg >= 0 AND poids_total_kg >= 0
    )
);

-- 5. CHARGEMENT DIMENSION SKU
INSERT INTO omega_bi.dim_sku (
    id_produit_source,
    sku,
    libelle,
    categorie,
    poids_kg,
    temperature_dirigee,
    client_key
)
SELECT
    p.id,
    p.sku,
    p.libelle,
    p.categorie,
    p.poids_kg,
    p.temperature_dirigee,
    dc.client_key
FROM public.produits p
JOIN public.clients c
    ON c.id = p.client_id
JOIN omega_bi.dim_client dc
    ON dc.nom_client = c.nom
   AND dc.est_courant = TRUE;

-- 6. CHARGEMENT DES STATUTS DE COMMANDES
INSERT INTO omega_bi.dim_statut_commande (libelle_statut)
SELECT DISTINCT statut
FROM public.commandes
ORDER BY statut;

-- 7. CHARGEMENT FAIT COMMANDE
INSERT INTO omega_bi.fait_commande (
    id_ligne_source,
    id_commande_source,
    client_key,
    site_key,
    temps_key,
    sku_key,
    statut_commande_key,
    quantite,
    poids_unitaire_kg,
    poids_total_kg
)
SELECT
    lc.id,
    co.id,
    dc.client_key,
    ds.site_key,
    dt.temps_key,
    sku.sku_key,
    dsc.statut_commande_key,
    lc.quantite,
    p.poids_kg,
    lc.quantite * p.poids_kg
FROM public.lignes_commande lc
JOIN public.commandes co
    ON co.id = lc.commande_id
JOIN public.produits p
    ON p.id = lc.produit_id
JOIN public.clients c
    ON c.id = co.client_id
JOIN public.entrepots e
    ON e.id = co.entrepot_id
JOIN omega_bi.dim_client dc
    ON dc.nom_client = c.nom
   AND dc.est_courant = TRUE
JOIN omega_bi.dim_site ds
    ON ds.nom_site = e.ville
JOIN omega_bi.dim_temps dt
    ON dt.date_complete = co.date_commande
JOIN omega_bi.dim_sku sku
    ON sku.id_produit_source = p.id
JOIN omega_bi.dim_statut_commande dsc
    ON dsc.libelle_statut = co.statut;

-- 8. CHARGEMENT FAIT STOCK
INSERT INTO omega_bi.fait_stock (
    id_stock_source,
    sku_key,
    site_key,
    temps_key,
    quantite,
    poids_unitaire_kg,
    poids_total_kg
)
SELECT
    st.id,
    sku.sku_key,
    ds.site_key,
    dt.temps_key,
    st.quantite,
    p.poids_kg,
    st.quantite * p.poids_kg
FROM public.stocks st
JOIN public.produits p
    ON p.id = st.produit_id
JOIN public.entrepots e
    ON e.id = st.entrepot_id
JOIN omega_bi.dim_sku sku
    ON sku.id_produit_source = p.id
JOIN omega_bi.dim_site ds
    ON ds.nom_site = e.ville
JOIN omega_bi.dim_temps dt
    ON dt.date_complete = st.date_maj;

-- 9. CONTROLES BLOQUANTS AVANT VALIDATION
DO $$
DECLARE
    n_sku INTEGER;
    n_statuts INTEGER;
    n_commandes INTEGER;
    n_stocks INTEGER;
BEGIN
    SELECT COUNT(*) INTO n_sku
    FROM omega_bi.dim_sku;

    SELECT COUNT(*) INTO n_statuts
    FROM omega_bi.dim_statut_commande;

    SELECT COUNT(*) INTO n_commandes
    FROM omega_bi.fait_commande;

    SELECT COUNT(*) INTO n_stocks
    FROM omega_bi.fait_stock;

    IF n_sku <> 30 THEN
        RAISE EXCEPTION 'Nombre de SKU inattendu : %', n_sku;
    END IF;

    IF n_statuts <> 4 THEN
        RAISE EXCEPTION 'Nombre de statuts inattendu : %', n_statuts;
    END IF;

    IF n_commandes <> 4186 THEN
        RAISE EXCEPTION 'Nombre de lignes de commande inattendu : %', n_commandes;
    END IF;

    IF n_stocks <> 90 THEN
        RAISE EXCEPTION 'Nombre de lignes de stock inattendu : %', n_stocks;
    END IF;
END $$;

COMMIT;

-- 10. RESULTATS DE CHARGEMENT
SELECT 'dim_sku' AS table_name, COUNT(*) AS nombre
FROM omega_bi.dim_sku
UNION ALL
SELECT 'dim_statut_commande', COUNT(*)
FROM omega_bi.dim_statut_commande
UNION ALL
SELECT 'fait_commande', COUNT(*)
FROM omega_bi.fait_commande
UNION ALL
SELECT 'fait_stock', COUNT(*)
FROM omega_bi.fait_stock
ORDER BY table_name;
