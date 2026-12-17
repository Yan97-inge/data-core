-- ============================================================
-- DATA CORE - OMEGA LOGISTICS
-- Bloc 3 : création du Data Warehouse OMEGA BI
-- Source : public.historique_expeditions
-- Modèle : étoile
-- Grain : une ligne par expédition historique
-- ============================================================

BEGIN;

CREATE SCHEMA omega_bi;

-- ------------------------------------------------------------
-- DIMENSION CLIENT
-- Préparée pour le suivi historique SCD Type 2.
-- Une nouvelle ligne sera créée à chaque changement suivi.
-- date_fin_validite est une borne exclusive.
-- ------------------------------------------------------------
CREATE TABLE omega_bi.dim_client (
    client_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nom_client VARCHAR(100) NOT NULL,
    date_debut_validite DATE NOT NULL,
    date_fin_validite DATE,
    est_courant BOOLEAN NOT NULL DEFAULT TRUE,

    CONSTRAINT chk_client_validite
        CHECK (
            date_fin_validite IS NULL
            OR date_fin_validite > date_debut_validite
        ),

    CONSTRAINT chk_client_version_courante
        CHECK (est_courant = (date_fin_validite IS NULL))
);

-- Un seul enregistrement courant par client.
CREATE UNIQUE INDEX uq_dim_client_courant
    ON omega_bi.dim_client(nom_client)
    WHERE est_courant = TRUE;

-- ------------------------------------------------------------
-- DIMENSION SITE
-- ------------------------------------------------------------
CREATE TABLE omega_bi.dim_site (
    site_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nom_site VARCHAR(100) NOT NULL UNIQUE
);

-- ------------------------------------------------------------
-- DIMENSION PRODUIT
-- La source historique contient des catégories,
-- et non des références de produits individuels.
-- ------------------------------------------------------------
CREATE TABLE omega_bi.dim_produit (
    produit_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    categorie_produit VARCHAR(100) NOT NULL UNIQUE
);

-- ------------------------------------------------------------
-- DIMENSION TEMPS
-- Clé déterministe au format AAAAMMJJ.
-- Exemple : 15 décembre 2026 = 20261215.
-- ------------------------------------------------------------
CREATE TABLE omega_bi.dim_temps (
    temps_key INTEGER PRIMARY KEY,
    date_complete DATE NOT NULL UNIQUE,
    jour INTEGER NOT NULL,
    mois INTEGER NOT NULL,
    nom_mois VARCHAR(20) NOT NULL,
    trimestre INTEGER NOT NULL,
    annee INTEGER NOT NULL,

    CONSTRAINT chk_temps_cle_date
        CHECK (
            temps_key =
            (EXTRACT(YEAR FROM date_complete)::INTEGER * 10000
             + EXTRACT(MONTH FROM date_complete)::INTEGER * 100
             + EXTRACT(DAY FROM date_complete)::INTEGER)
        ),

    CONSTRAINT chk_temps_mois
        CHECK (mois BETWEEN 1 AND 12),

    CONSTRAINT chk_temps_trimestre
        CHECK (trimestre BETWEEN 1 AND 4)
);

-- ------------------------------------------------------------
-- DIMENSION STATUT
-- ------------------------------------------------------------
CREATE TABLE omega_bi.dim_statut (
    statut_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    libelle_statut VARCHAR(50) NOT NULL UNIQUE
);

-- ------------------------------------------------------------
-- TABLE DE FAITS
-- Une ligne par identifiant source d'expédition historique.
-- ------------------------------------------------------------
CREATE TABLE omega_bi.fait_expedition_historique (
    expedition_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_source BIGINT NOT NULL UNIQUE,

    client_key BIGINT NOT NULL,
    site_key BIGINT NOT NULL,
    produit_key BIGINT NOT NULL,
    temps_key INTEGER NOT NULL,
    statut_key BIGINT NOT NULL,

    poids_kg NUMERIC(10,2) NOT NULL,
    delai_livraison_jours INTEGER NOT NULL,
    cout_transport_eur NUMERIC(12,2) NOT NULL,

    CONSTRAINT fk_fait_client
        FOREIGN KEY (client_key)
        REFERENCES omega_bi.dim_client(client_key),

    CONSTRAINT fk_fait_site
        FOREIGN KEY (site_key)
        REFERENCES omega_bi.dim_site(site_key),

    CONSTRAINT fk_fait_produit
        FOREIGN KEY (produit_key)
        REFERENCES omega_bi.dim_produit(produit_key),

    CONSTRAINT fk_fait_temps
        FOREIGN KEY (temps_key)
        REFERENCES omega_bi.dim_temps(temps_key),

    CONSTRAINT fk_fait_statut
        FOREIGN KEY (statut_key)
        REFERENCES omega_bi.dim_statut(statut_key),

    CONSTRAINT chk_fait_poids
        CHECK (poids_kg >= 0),

    CONSTRAINT chk_fait_delai
        CHECK (delai_livraison_jours >= 0),

    CONSTRAINT chk_fait_cout
        CHECK (cout_transport_eur >= 0)
);

-- Index pour les jointures et analyses fréquentes.
CREATE INDEX idx_fait_client
    ON omega_bi.fait_expedition_historique(client_key);

CREATE INDEX idx_fait_site
    ON omega_bi.fait_expedition_historique(site_key);

CREATE INDEX idx_fait_produit
    ON omega_bi.fait_expedition_historique(produit_key);

CREATE INDEX idx_fait_temps
    ON omega_bi.fait_expedition_historique(temps_key);

CREATE INDEX idx_fait_statut
    ON omega_bi.fait_expedition_historique(statut_key);

COMMIT;
