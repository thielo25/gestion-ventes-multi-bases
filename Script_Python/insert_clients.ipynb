import psycopg2  # Librairie pour se connecter à PostgreSQL
from faker import Faker  # Librairie pour générer des données fictives
import random  # Librairie pour générer des valeurs aléatoires (non utilisé ici mais utile pour d'autres scripts)

# Connexion à la base de données PostgreSQL
# Insertion de 150 clients avec Faker
conn = psycopg2.connect(
    host="localhost",
    database="gestion_vente_client",
    user="postgres",
    password="mot_de_pass_de_postgres"  # 🔑 Remplacer par ton mot de passe PostgreSQL
)
cursor = conn.cursor()  # Création d'un curseur pour exécuter les requêtes SQL

fake = Faker()  # Initialisation de Faker pour générer des données fictives

# Boucle pour insérer 150 clients fictifs dans la table clients
for i in range(150):  
    cursor.execute(
        """
        INSERT INTO clients (nom_client, email, ville, date_inscription)
        VALUES (%s, %s, %s, %s)
        """,
        (
            fake.name(),          # Nom complet aléatoire
            fake.email(),         # Email aléatoire
            fake.city(),          # Ville aléatoire
            fake.date_this_year() # Date d'inscription aléatoire cette année
        )
    )

# Valider les changements dans la base de données
conn.commit()

# Fermer le curseur et la connexion
cursor.close()
conn.close()

print("150 clients ajoutés !")
