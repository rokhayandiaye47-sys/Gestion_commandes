
from database.connexion import DatabaseConnection


def create_tables():
    db = DatabaseConnection()

    queries = [
        # 1. Table Fournisseur
        """
        CREATE TABLE IF NOT EXISTS fournisseur (
            id             INT AUTO_INCREMENT PRIMARY KEY,
            code           VARCHAR(20) UNIQUE NOT NULL,
            raison_sociale VARCHAR(100) NOT NULL,
            email          VARCHAR(100),
            telephone      VARCHAR(20),
            adresse        TEXT,
            date_creation  DATE DEFAULT (CURRENT_DATE)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,

        # 2. Table Produit
        """
        CREATE TABLE IF NOT EXISTS produit (
            id            INT AUTO_INCREMENT PRIMARY KEY,
            reference     VARCHAR(20) UNIQUE NOT NULL,
            designation   VARCHAR(100) NOT NULL,
            prix_unitaire DECIMAL(10,2) NOT NULL CHECK (prix_unitaire > 0),
            stock         INT DEFAULT 0 CHECK (stock >= 0),
            date_creation DATE DEFAULT (CURRENT_DATE)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,

        # 3. Table Commande
        """
        CREATE TABLE IF NOT EXISTS commande (
            id             INT AUTO_INCREMENT PRIMARY KEY,
            numero         VARCHAR(20) UNIQUE NOT NULL,
            date_commande  DATE DEFAULT (CURRENT_DATE),
            fournisseur_id INT NOT NULL,
            montant_total  DECIMAL(10,2) DEFAULT 0.00,
            statut         VARCHAR(20) DEFAULT 'EN_ATTENTE',
            date_creation  DATE DEFAULT (CURRENT_DATE),
            CONSTRAINT fk_commande_fournisseur FOREIGN KEY (fournisseur_id)
                REFERENCES fournisseur(id) ON DELETE RESTRICT,
            CONSTRAINT chk_statut CHECK (statut IN ('EN_ATTENTE', 'VALIDEE', 'LIVREE', 'ANNULEE'))
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,

        # 4. Table Ligne_Commande
        """
        CREATE TABLE IF NOT EXISTS ligne_commande (
            id            INT AUTO_INCREMENT PRIMARY KEY,
            commande_id   INT NOT NULL,
            produit_id    INT NOT NULL,
            quantite      INT NOT NULL CHECK (quantite > 0),
            prix_unitaire DECIMAL(10,2) NOT NULL,
            CONSTRAINT fk_ligne_commande FOREIGN KEY (commande_id)
                REFERENCES commande(id) ON DELETE CASCADE,
            CONSTRAINT fk_ligne_produit  FOREIGN KEY (produit_id)
                REFERENCES produit(id) ON DELETE RESTRICT
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,

        # 5. Index pour l'optimisation des performances
        "CREATE INDEX IF NOT EXISTS idx_commande_fournisseur ON commande(fournisseur_id);",
        "CREATE INDEX IF NOT EXISTS idx_ligne_commande_commande ON ligne_commande(commande_id);",
        "CREATE INDEX IF NOT EXISTS idx_ligne_commande_produit ON ligne_commande(produit_id);"
    ]

    try:
        connection = db.get_connection()
        cursor = db.get_cursor()

        print("⚡ Début de la création des tables MySQL...")
        for query in queries:
            cursor.execute(query)

        connection.commit()
        print(" Toutes les tables et index ont été créés avec succès en base de données !")

    except Exception as e:
        if connection:
            connection.rollback()
        print(f" Erreur lors de la création des tables : {e}")

    finally:
        db.close()


if __name__ == "__main__":
    create_tables()