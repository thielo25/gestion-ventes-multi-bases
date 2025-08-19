
   📌 Requêtes SQL principales pour le projet "Gestion Vente Client"

/* ------------------------------------------------
   1️⃣ Lister les clients et leurs commandes
   ------------------------------------------------ */
SELECT c.nom_client, co.id_commande, co.date_commande, co.statut
FROM clients c
JOIN commandes co ON c.id_client = co.id_client;
/* 
👉 Retourne la liste des clients avec leurs commandes.
   Chaque ligne correspond à une commande passée par un client.
*/


/* ------------------------------------------------
   2️⃣ Calculer le total des ventes par produit
   ------------------------------------------------ */
SELECT p.nom_produit, SUM(d.quantite * d.prix_unitaire) AS total_ventes
FROM detailcommande d
JOIN produits p ON d.id_produit = p.id_produit
GROUP BY p.nom_produit
ORDER BY total_ventes DESC;
/* 
👉 Permet de savoir quels produits génèrent le plus de chiffre d’affaires.
*/


/* ------------------------------------------------
   3️⃣ Chiffre d’affaires par mois
   ------------------------------------------------ */
SELECT DATE_TRUNC('month', date_paiement) AS mois,
       SUM(montant_paiement) AS chiffre_affaires
FROM paiement
GROUP BY mois
ORDER BY mois;
/* 
👉 Montre l’évolution du CA (chiffre d’affaires) mois par mois.
*/


/* ------------------------------------------------
   4️⃣ Création de VUES pour simplifier les analyses
   ------------------------------------------------ */

-- Vue : Clients et leurs commandes
CREATE VIEW vue_clients_commandes AS
SELECT c.nom_client, co.id_commande, co.date_commande
FROM clients c
JOIN commandes co ON c.id_client = co.id_client;
/* 
👉 Vue pratique pour rapidement retrouver toutes les commandes d’un client.
*/

-- Vue : CA par produit
CREATE VIEW vue_ca_produits AS
SELECT p.nom_produit, SUM(d.quantite * d.prix_unitaire) AS total_ventes
FROM detailcommande d
JOIN produits p ON d.id_produit = p.id_produit
GROUP BY p.nom_produit;
/* 
👉 Vue qui pré-calcule les ventes par produit pour éviter de refaire la requête à chaque fois.
*/

/* ======================================================
   Fonction : calculer_remise(id_client)
   Retourne le pourcentage de remise pour un client
   ====================================================== */
CREATE OR REPLACE FUNCTION calculer_remise(p_id_client INT)
RETURNS NUMERIC AS $$
DECLARE
    nb_commandes INT;
    remise NUMERIC := 0;
BEGIN
    -- Compter le nombre de commandes du client
    SELECT COUNT(*) INTO nb_commandes
    FROM commandes
    WHERE id_client = p_id_client;

    -- Si plus de 5 commandes -> 10% de remise
    IF nb_commandes > 5 THEN
        remise := 10;
    END IF;

    RETURN remise;
END;
$$ LANGUAGE plpgsql;

-- 🔎 Exemple d’utilisation :
-- SELECT calculer_remise(3);




/* ======================================================
   Procédure : ajouter_paiement(id_commande, montant)
   Insère un paiement automatique lié à une commande
   ====================================================== */
CREATE OR REPLACE PROCEDURE ajouter_paiement(p_id_commande INT, p_montant DECIMAL)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO paiement(id_commande, mode_paiement, date_paiement, montant_paiement)
    VALUES (p_id_commande, 'Carte bancaire', CURRENT_DATE, p_montant);

    RAISE NOTICE '✅ Paiement ajouté pour la commande % avec montant %', p_id_commande, p_montant;
END;
$$;

-- 🔎 Exemple d’appel :
-- CALL ajouter_paiement(10, 250.00);
