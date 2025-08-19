import psycopg2  # Librairie pour se connecter à PostgreSQL
from faker import Faker  # Librairie pour générer des données fictives
import random  # Librairie pour générer des valeurs aléatoires

# Connexion à la base de données PostgreSQL
# Insertion de 250 clients avec Faker

conn = psycopg2.connect(
    host="localhost",
    database="gestion_vente_client",
    user="postgres",
    password="mot_de_pass_de_postgres"  # 🔑 Remplacer par ton mot de passe PostgreSQL
)
cursor = conn.cursor()  # Création d'un curseur pour exécuter les requêtes SQL

fake = Faker()  # Initialisation de Faker pour générer des données fictives

# Récupération des IDs minimum et maximum des clients existants
cursor.execute("SELECT MIN(id_client), MAX(id_client) FROM clients")
min_id, max_id = cursor.fetchone()  # On stocke les valeurs pour générer des commandes aléatoires

# Liste des statuts possibles pour les commandes
statuts = ["En attente", "Payée", "Annulée", "Expédiée"]

# Boucle pour insérer 250 commandes aléatoires
for i in range(250):
    cursor.execute(
        """
        INSERT INTO commandes (id_client, date_commande, statut)
        VALUES (%s, %s, %s)
        """,
        (
            random.randint(min_id, max_id),  # ID client aléatoire existant
            fake.date_this_year(),           # Date de commande aléatoire cette année
            random.choice(statuts)           # Statut aléatoire choisi dans la liste
        )
    )

# Valider les changements dans la base de données
conn.commit()

# Fermer le curseur et la connexion
cursor.close()
conn.close()

print("250 commandes ajoutées !")
