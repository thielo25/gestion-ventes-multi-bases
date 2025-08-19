import psycopg2  # Librairie pour se connecter à PostgreSQL
from faker import Faker  # Librairie pour générer des données fictives
import random  # Librairie pour générer des nombres aléatoires

# Connexion à la base de données PostgreSQL
# Insertion de 150  detailcommande avec Faker
conn = psycopg2.connect(
    host="localhost",
    database="gestion_vente_client",
    user="postgres",
    password="mot_de_pass_de_postgres"  # 🔑 Remplacer par ton mot de passe PostgreSQL
)
cursor = conn.cursor()  # Création d'un curseur pour exécuter les requêtes SQL

fake = Faker()  # Initialisation de Faker pour générer des données fictives

# Récupérer les ID minimum et maximum des produits pour éviter les erreurs
cursor.execute("SELECT min(id_produit), max(id_produit) FROM produits")
min_id, max_id = cursor.fetchone()

# Récupérer les ID minimum et maximum des commandes pour éviter les erreurs
cursor.execute("SELECT min(id_commande), max(id_commande) FROM commandes")
min_idc, max_idc = cursor.fetchone()

# Générer et insérer 150 lignes aléatoires dans la table detailcommande
for i in range(150):
    cursor.execute(
        """
        INSERT INTO detailcommande (id_commande, id_produit, quantite, prix_unitaire)
        VALUES (%s, %s, %s, %s)
        """,
        (
            random.randint(min_idc, max_idc),  # ID de commande aléatoire existant
            random.randint(min_id, max_id),    # ID de produit aléatoire existant
            random.randint(1, 10),             # Quantité aléatoire entre 1 et 10
            round(random.uniform(500, 1500), 2) # Prix unitaire aléatoire arrondi à 2 décimales
        )
    )

# Valider les changements dans la base
conn.commit()

# Fermer le curseur et la connexion
cursor.close()
conn.close()

print("150 lignes insérées dans la table detailcommande avec succès !")
