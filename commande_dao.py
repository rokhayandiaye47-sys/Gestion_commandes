
from .base_dao import BaseDAO
from models.commande import Commande, LigneCommande


class CommandeDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    # ------------------------------------------------------------------ #
    #  CRUD Commande                                                       #
    # ------------------------------------------------------------------ #

    def get_all(self):
        try:
            query = """
                SELECT c.id, c.numero, c.date_commande, c.fournisseur_id,
                       c.montant_total, c.statut, c.date_creation,
                       f.raison_sociale
                FROM commande c
                JOIN fournisseur f ON c.fournisseur_id = f.id
                ORDER BY c.date_commande DESC
            """
            resultats = self.db.execute_query(query)
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur récupération commandes : {e}")

    def get_by_id(self, id):
        try:
            query = """
                SELECT c.id, c.numero, c.date_commande, c.fournisseur_id,
                       c.montant_total, c.statut, c.date_creation,
                       f.raison_sociale
                FROM commande c
                JOIN fournisseur f ON c.fournisseur_id = f.id
                WHERE c.id = %s
            """
            resultats = self.db.execute_query(query, (id,))
            if resultats:
                commande = self._ligne_vers_objet(resultats[0])
                commande.lignes = self.get_lignes(id)
                return commande
            return None
        except Exception as e:
            raise Exception(f"Erreur récupération commande ID {id} : {e}")

    def get_by_numero(self, numero):
        try:
            query = """
                SELECT c.id, c.numero, c.date_commande, c.fournisseur_id,
                       c.montant_total, c.statut, c.date_creation,
                       f.raison_sociale
                FROM commande c
                JOIN fournisseur f ON c.fournisseur_id = f.id
                WHERE c.numero = %s
            """
            resultats = self.db.execute_query(query, (numero,))
            if resultats:
                return self._ligne_vers_objet(resultats[0])
            return None
        except Exception as e:
            raise Exception(f"Erreur récupération commande {numero} : {e}")

    def get_par_fournisseur(self, fournisseur_id):
        try:
            query = """
                SELECT c.id, c.numero, c.date_commande, c.fournisseur_id,
                       c.montant_total, c.statut, c.date_creation,
                       f.raison_sociale
                FROM commande c
                JOIN fournisseur f ON c.fournisseur_id = f.id
                WHERE c.fournisseur_id = %s
                ORDER BY c.date_commande DESC
            """
            resultats = self.db.execute_query(query, (fournisseur_id,))
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur récupération commandes fournisseur : {e}")

    def get_en_attente(self):
        try:
            query = """
                SELECT c.id, c.numero, c.date_commande, c.fournisseur_id,
                       c.montant_total, c.statut, c.date_creation,
                       f.raison_sociale
                FROM commande c
                JOIN fournisseur f ON c.fournisseur_id = f.id
                WHERE c.statut = 'EN_ATTENTE'
            """
            resultats = self.db.execute_query(query)
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur récupération commandes en attente : {e}")

    def ajouter(self, commande):
        try:
            query = """
                INSERT INTO commande (numero, date_commande, fournisseur_id,
                                      montant_total, statut, date_creation)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            params = (
                commande.numero,
                commande.date_commande,
                commande.fournisseur_id,
                commande.montant_total,
                commande.statut,
                commande.date_creation
            )
            nouvel_id = self.db.execute_query(query, params)
            commande.id = nouvel_id
            return commande
        except Exception as e:
            raise Exception(f"Erreur ajout commande : {e}")

    def modifier(self, commande):
        try:
            query = """
                UPDATE commande
                SET numero = %s, fournisseur_id = %s,
                    montant_total = %s, statut = %s
                WHERE id = %s
            """
            params = (
                commande.numero,
                commande.fournisseur_id,
                commande.montant_total,
                commande.statut,
                commande.id
            )
            lignes = self.db.execute_query(query, params)
            return lignes > 0
        except Exception as e:
            raise Exception(f"Erreur modification commande : {e}")

    def changer_statut(self, commande_id, nouveau_statut):
        try:
            commande = self.get_by_id(commande_id)
            if not commande:
                raise Exception("Commande introuvable.")

            if not commande.peut_changer_statut(nouveau_statut):
                raise Exception(
                    f"Changement interdit : {commande.statut} → {nouveau_statut}"
                )

            query = "UPDATE commande SET statut = %s WHERE id = %s"
            self.db.execute_query(query, (nouveau_statut, commande_id))
            return True
        except Exception as e:
            raise Exception(f"Erreur changement statut : {e}")

    def supprimer(self, id):
        try:
            self.supprimer_lignes(id)
            return self.delete_by_id("commande", id)
        except Exception as e:
            raise Exception(f"Erreur suppression commande : {e}")

    # ------------------------------------------------------------------ #
    #  Gestion des lignes de commande                                      #
    # ------------------------------------------------------------------ #

    def get_lignes(self, commande_id):
        try:
            query = """
                SELECT lc.id, lc.commande_id, lc.produit_id,
                       lc.quantite, lc.prix_unitaire, p.designation
                FROM ligne_commande lc
                JOIN produit p ON lc.produit_id = p.id
                WHERE lc.commande_id = %s
            """
            resultats = self.db.execute_query(query, (commande_id,))
            lignes = []
            for ligne in resultats:
                lc = LigneCommande(
                    id=ligne[0],
                    commande_id=ligne[1],
                    produit_id=ligne[2],
                    quantite=ligne[3],
                    prix_unitaire=ligne[4]
                )
                lc.designation = ligne[5]  # attribut dynamique pour l'affichage
                lignes.append(lc)
            return lignes
        except Exception as e:
            raise Exception(f"Erreur récupération lignes commande : {e}")

    def ajouter_ligne(self, ligne):
        try:
            query = """
                INSERT INTO ligne_commande (commande_id, produit_id, quantite, prix_unitaire)
                VALUES (%s, %s, %s, %s)
            """
            params = (ligne.commande_id, ligne.produit_id, ligne.quantite, ligne.prix_unitaire)
            nouvel_id = self.db.execute_query(query, params)
            ligne.id = nouvel_id

            self._recalculer_montant(ligne.commande_id)
            return ligne
        except Exception as e:
            raise Exception(f"Erreur ajout ligne commande : {e}")

    def supprimer_lignes(self, commande_id):
        try:
            query = "DELETE FROM ligne_commande WHERE commande_id = %s"
            self.db.execute_query(query, (commande_id,))
        except Exception as e:
            raise Exception(f"Erreur suppression lignes : {e}")

    def _recalculer_montant(self, commande_id):
        try:
            query = """
                SELECT SUM(quantite * prix_unitaire)
                FROM ligne_commande
                WHERE commande_id = %s
            """
            resultats = self.db.execute_query(query, (commande_id,))
            montant = resultats[0][0] or 0.0

            update_query = "UPDATE commande SET montant_total = %s WHERE id = %s"
            self.db.execute_query(update_query, (montant, commande_id))
        except Exception as e:
            raise Exception(f"Erreur recalcul montant : {e}")

    # ------------------------------------------------------------------ #
    #  Rapports et statistiques                                            #
    # ------------------------------------------------------------------ #

    def get_valeur_stock(self):
        try:
            query = "SELECT SUM(prix_unitaire * stock) FROM produit"
            resultats = self.db.execute_query(query)
            return resultats[0][0] or 0.0
        except Exception as e:
            raise Exception(f"Erreur calcul valeur stock : {e}")

    def get_top5_produits(self):
        try:
            query = """
                SELECT p.reference, p.designation,
                       SUM(lc.quantite) AS total_commande
                FROM ligne_commande lc
                JOIN produit p ON lc.produit_id = p.id
                GROUP BY p.id, p.reference, p.designation
                ORDER BY total_commande DESC
                LIMIT 5
            """
            return self.db.execute_query(query)
        except Exception as e:
            raise Exception(f"Erreur top 5 produits : {e}")

    def get_chiffre_affaires(self):
        try:
            query = """
                SELECT SUM(montant_total)
                FROM commande
                WHERE statut IN ('VALIDEE', 'LIVREE')
            """
            resultats = self.db.execute_query(query)
            return resultats[0][0] or 0.0
        except Exception as e:
            raise Exception(f"Erreur calcul chiffre d'affaires : {e}")

    # ------------------------------------------------------------------ #
    #  Méthode utilitaire                                                  #
    # ------------------------------------------------------------------ #

    def _ligne_vers_objet(self, ligne):
        commande = Commande(
            id=ligne[0],
            numero=ligne[1],
            date_commande=ligne[2],
            fournisseur_id=ligne[3],
            montant_total=ligne[4],
            statut=ligne[5],
            date_creation=ligne[6]
        )
        commande.raison_sociale = ligne[7] if len(ligne) > 7 else ""
        return commande
