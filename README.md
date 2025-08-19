
#  Gestion et Analyse d’un Système de Ventes Multi-Bases

## Description 

Projet de Data Engineering & Data Analysis simulant un système complet de gestion des ventes, de la modélisation à l’analyse et au reporting, en passant par la migration multi-SGBD (PostgreSQL, MySQL, SQL Server). 

Objectif : modéliser, implémenter, migrer et analyser une base multi-SGBD (PostgreSQL, MySQL, SQL Server) afin de reproduire un cas réel d’entreprise et démontrer une maîtrise de bout en bout (de la modélisation au reporting).

## Objectifs du projet

   . Modélisation avec PowerDesigner (MCD/MLD/MPD).

   . Implémentation PostgreSQL (tables + données fictives).

   . Requêtes SQL (jointures, agrégations, vues, fonctions).

   . Migration vers MySQL & SQL Server.

   . Analyse avec Python & pandas.

   . Reporting Excel avec dashboard interactif.

## Structure du dépôt

📂 sql               → scripts SQL (schéma PostgreSQL, inserts, etc.)
📂 python            → scripts Python pour l’insertion et l’analyse de données : 
                       - fichiers `.py` : scripts exécutables directement dans Python  
                       - notebooks `.ipynb` : versions interactives Jupyter Notebook pour visualiser et exécuter le code pas à pas  
📂 requetes_sql      → requêtes PostgreSQL
📂 powerdesigner     → fichier .pdm du modèle
📂 excel             → (vide pour l’instant, dashboard à venir)
📂 docs_Captures_Images → Captures d'ecran (images) de mon travail 
 README.md            → documentation du projet


## Avancement du projet

✅ Phase 1 : Modélisation (MCD, MLD, script SQL PostgreSQL)

✅ Phase 2 : Implémentation PostgreSQL + insertion données fictives

✅ Phase 2 bis : Requêtes SQL (jointures, agrégations, vues)

🔜 Phase 3 : Migration vers MySQL & SQL Server

🔜 Phase 4 : Analyse Python & pandas

🔜 Phase 5 : Reporting Excel (dashboard)

🔜 Phase 6 : Documentation finale

## Exemples de requêtes déjà faites

<!-- Chiffre d’affaires par mois -->

SELECT DATE_TRUNC('month', date_paiement) AS mois, 
       SUM(montant_paiement) AS ca
FROM paiement
GROUP BY mois
ORDER BY mois;


## Prochaines étapes

Développer un script Python ETL pour :
- Extraire les données de PostgreSQL avec pandas
- Charger automatiquement les données dans MySQL et SQL Server
- Éviter les exports CSV manuels
- Réaliser les analyses (top clients, top produits, évolution mensuelle)

Implémenter les mêmes requêtes sur MySQL & SQL Server.

Construire un dashboard Excel.

⚠️ Important : avant d’exécuter les scripts Python, pensez à remplacer
`mot_de_passe_postgres` par votre propre mot de passe PostgreSQL.