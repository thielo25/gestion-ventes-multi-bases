import psycopg2  # Librairie pour se connecter à PostgreSQL
from faker import Faker  # Librairie pour générer des données fictives
import random  # Librairie pour générer des valeurs aléatoires

# Connexion à la base de données PostgreSQL
# Insertion de 100 produits avec Faker

conn = psycopg2.connect(
    host="localhost",
    database="gestion_vente_client",
    user="postgres",
    password="mot_de_pass_de_postgres"  # 🔑 Remplacer par ton mot de passe PostgreSQL
)
cursor = conn.cursor()  # Création d'un curseur pour exécuter les requêtes SQL

fake = Faker()  # Initialisation de Faker pour générer des données fictives

# Liste des catégories de produits
categories = ['Informatique', 'Mobilier', 'Maison', 'Electronique']

# Boucle pour insérer 100 produits aléatoires
for _ in range(100):
    cursor.execute(
        """
        INSERT INTO produits (nom_produit, categorie, prix)
        VALUES (%s, %s, %s)
        """,
        (
            fake.word().capitalize(),         # Nom du produit aléatoire
            random.choice(categories),       # Catégorie aléatoire
            round(random.uniform(10, 1500), 2)  # Prix aléatoire entre 10 et 1500
        )
    )

# Valider les changements dans la base de données
conn.commit()

# Fermer le curseur et la connexion
cursor.close()
conn.close()

print("100 produits ajoutés !")
