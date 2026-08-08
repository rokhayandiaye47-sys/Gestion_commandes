
from database.connexion import db


def inserer_donnees_test():
    try:
        # ---- Fournisseurs ------------------------------------------------
        fournisseurs = [
            ("F001", "DISTRI-INFO SARL",   "contact@distriinfo.sn",  "77 700 11 22", "Plateau, Dakar"),
            ("F002", "SEN-IT SOLUTIONS",   "info@senit.sn",          "77 899 88 77", "Thiès"),
            ("F003", "COMPUTER WORLD",     "comworld@computer.sn",   "77 655 44 33", "Almadies, Dakar"),
            ("F004", "MICRO-SEN",          "contact@microsen.sn",    "77 001 12 23", "Pikine, Dakar"),
        ]

        for f in fournisseurs:
            db.execute_query(
                """
                INSERT INTO fournisseur (code, raison_sociale, email, telephone, adresse)
                VALUES (%s, %s, %s, %s, %s)
                """,
                f
            )
        print(" Fournisseurs insérés")

        # ---- Produits ----------------------------------------------------
        produits = [
            ("REF001", "Ordinateur Dell Latitude 5540", 450000, 10),
            ("REF002", "Souris Logitech MX Master",      15000, 50),
            ("REF003", "Clavier mécanique Keychron",     35000, 30),
            ("REF004", "Écran Samsung 24 pouces",        120000,  8),
            ("REF005", "Disque SSD 512 Go Samsung",       55000, 15),
            ("REF006", "Câble HDMI 2m",                   3500, 100),
            ("REF007", "Switch réseau 8 ports",           45000,  5),
        ]

        for p in produits:
            db.execute_query(
                """
                INSERT INTO produit (reference, designation, prix_unitaire, stock)
                VALUES (%s, %s, %s, %s)
                """,
                p
            )
        print(" Produits insérés")

        # ---- Commandes ---------------------------------------------------
        # Récupérer les IDs des fournisseurs insérés
        id_f1 = db.execute_query("SELECT id FROM fournisseur WHERE code = %s", ("F001",))[0][0]
        id_f2 = db.execute_query("SELECT id FROM fournisseur WHERE code = %s", ("F002",))[0][0]
        id_f3 = db.execute_query("SELECT id FROM fournisseur WHERE code = %s", ("F003",))[0][0]

        # Commande 1 - VALIDEE
        id_cmd1 = db.execute_query(
            "INSERT INTO commande (numero, fournisseur_id, statut) VALUES (%s, %s, %s)",
            ("CMD001", id_f1, "VALIDEE")
        )

        # Commande 2 - EN_ATTENTE
        id_cmd2 = db.execute_query(
            "INSERT INTO commande (numero, fournisseur_id, statut) VALUES (%s, %s, %s)",
            ("CMD002", id_f2, "EN_ATTENTE")
        )

        # Commande 3 - LIVREE
        id_cmd3 = db.execute_query(
            "INSERT INTO commande (numero, fournisseur_id, statut) VALUES (%s, %s, %s)",
            ("CMD003", id_f3, "LIVREE")
        )
        print(" Commandes insérées")

        # ---- Lignes de commande ------------------------------------------
        id_p1 = db.execute_query("SELECT id FROM produit WHERE reference = %s", ("REF001",))[0][0]
        id_p2 = db.execute_query("SELECT id FROM produit WHERE reference = %s", ("REF002",))[0][0]
        id_p3 = db.execute_query("SELECT id FROM produit WHERE reference = %s", ("REF003",))[0][0]
        id_p4 = db.execute_query("SELECT id FROM produit WHERE reference = %s", ("REF004",))[0][0]
        id_p5 = db.execute_query("SELECT id FROM produit WHERE reference = %s", ("REF005",))[0][0]

        lignes = [
            (id_cmd1, id_p1, 2, 450000),   # CMD001 : 2 Dell
            (id_cmd1, id_p2, 5, 15000),    # CMD001 : 5 souris
            (id_cmd2, id_p3, 3, 35000),    # CMD002 : 3 claviers
            (id_cmd2, id_p4, 1, 120000),   # CMD002 : 1 écran
            (id_cmd3, id_p5, 4, 55000),    # CMD003 : 4 SSD
            (id_cmd3, id_p2, 10, 15000),   # CMD003 : 10 souris
        ]

        for ligne in lignes:
            db.execute_query(
                "INSERT INTO ligne_commande (commande_id, produit_id, quantite, prix_unitaire) VALUES (%s, %s, %s, %s)",
                ligne
            )

        for id_cmd in (id_cmd1, id_cmd2, id_cmd3):
            resultats = db.execute_query(
                "SELECT SUM(quantite * prix_unitaire) FROM ligne_commande WHERE commande_id = %s",
                (id_cmd,)
            )
            montant = resultats[0][0] or 0
            db.execute_query(
                "UPDATE commande SET montant_total = %s WHERE id = %s",
                (montant, id_cmd)
            )

        print(" Lignes de commande insérées et montants calculés")
        print("\n Données de test insérées avec succès !")

    except Exception as e:
        print(f" Erreur lors de l'insertion : {e}")


if __name__ == "__main__":
    db.connecter()
    inserer_donnees_test()
    db.close()
