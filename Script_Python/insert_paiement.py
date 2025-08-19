import psycopg2  # Librairie pour se connecter à PostgreSQL
from faker import Faker  # Librairie pour générer des données fictives
import random  # Librairie pour générer des valeurs aléatoires

# Connexion à la base de données PostgreSQL
# Insertion de 150 paiements avec Faker

conn = psycopg2.connect(
    host="localhost",
    database="gestion_vente_client",
    user="postgres",
    password="mot_de_pass_de_postgres"  # 🔑 Remplacer par ton mot de passe PostgreSQL
)
cursor = conn.cursor()  # Création d'un curseur pour exécuter les requêtes SQL

fake = Faker()  # Initialisation de Faker pour générer des données fictives

# Récupération des IDs minimum et maximum des commandes existantes
cursor.execute("SELECT MIN(id_commande), MAX(id_commande) FROM commandes")
min_idc, max_idc = cursor.fetchone()  # Stockage pour générer des paiements aléatoires

# Liste des modes de paiement possibles
modes = ["Carte bancaire", "Virement", "Espèces", "Chèque"]

# Boucle pour insérer 150 paiements aléatoires
for i in range(150):
    cursor.execute(
        """
        INSERT INTO paiement (id_commande, mode_paiement, date_paiement, montant_paiement)
        VALUES (%s, %s, %s, %s)
        """,
        (
            random.randint(min_idc, max_idc),        # ID commande aléatoire existant
            random.choice(modes),                     # Mode de paiement aléatoire
            fake.date_this_year(),                    # Date de paiement aléatoire cette année
            round(random.uniform(50, 5000), 2)       # Montant aléatoire entre 50 et 5000
        )
    )

# Valider les changements dans la base de données
conn.commit()

# Fermer le curseur et la connexion
cursor.close()
conn.close()

print("150 paiements ajoutés !")
