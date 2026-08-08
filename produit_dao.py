# dao/produit_dao.py - CRUD Produit

from .base_dao import BaseDAO
from models.produit import Produit


class ProduitDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    def get_all(self):
        try:
            query = "SELECT id, reference, designation, prix_unitaire, stock, date_creation FROM produit"
            resultats = self.db.execute_query(query)
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur récupération produits : {e}")

    def get_by_id(self, id):
        try:
            query = "SELECT id, reference, designation, prix_unitaire, stock, date_creation FROM produit WHERE id = %s"
            resultats = self.db.execute_query(query, (id,))
            if resultats:
                return self._ligne_vers_objet(resultats[0])
            return None
        except Exception as e:
            raise Exception(f"Erreur récupération produit ID {id} : {e}")

    def get_by_reference(self, reference):
        try:
            query = "SELECT id, reference, designation, prix_unitaire, stock, date_creation FROM produit WHERE reference = %s"
            resultats = self.db.execute_query(query, (reference,))
            if resultats:
                return self._ligne_vers_objet(resultats[0])
            return None
        except Exception as e:
            raise Exception(f"Erreur récupération produit ref {reference} : {e}")

    def rechercher_par_designation(self, terme):
        try:
            query = """
                SELECT id, reference, designation, prix_unitaire, stock, date_creation
                FROM produit
                WHERE designation LIKE %s
            """
            resultats = self.db.execute_query(query, (f"%{terme}%",))
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur recherche produit : {e}")

    def get_stock_faible(self, seuil):
        try:
            query = """
                SELECT id, reference, designation, prix_unitaire, stock, date_creation
                FROM produit
                WHERE stock < %s
                ORDER BY stock ASC
            """
            resultats = self.db.execute_query(query, (seuil,))
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur récupération stock faible : {e}")

    def ajouter(self, produit):
        try:
            query = """
                INSERT INTO produit (reference, designation, prix_unitaire, stock, date_creation)
                VALUES (%s, %s, %s, %s, %s)
            """
            params = (
                produit.reference,
                produit.designation,
                produit.prix_unitaire,
                produit.stock,
                produit.date_creation
            )
            nouvel_id = self.db.execute_query(query, params)
            produit.id = nouvel_id
            return produit
        except Exception as e:
            raise Exception(f"Erreur ajout produit : {e}")

    def modifier(self, produit):
        try:
            query = """
                UPDATE produit
                SET reference = %s, designation = %s, prix_unitaire = %s, stock = %s
                WHERE id = %s
            """
            params = (
                produit.reference,
                produit.designation,
                produit.prix_unitaire,
                produit.stock,
                produit.id
            )
            lignes = self.db.execute_query(query, params)
            return lignes > 0
        except Exception as e:
            raise Exception(f"Erreur modification produit : {e}")

    def mettre_a_jour_stock(self, produit_id, nouveau_stock):
        try:
            query = "UPDATE produit SET stock = %s WHERE id = %s"
            lignes = self.db.execute_query(query, (nouveau_stock, produit_id))
            return lignes > 0
        except Exception as e:
            raise Exception(f"Erreur mise à jour stock : {e}")

    def supprimer(self, id):
        try:
            query_verif = "SELECT COUNT(*) FROM ligne_commande WHERE produit_id = %s"
            resultats = self.db.execute_query(query_verif, (id,))
            nb_lignes = resultats[0][0]

            if nb_lignes > 0:
                raise Exception(
                    f"Impossible de supprimer : ce produit apparaît dans {nb_lignes} commande(s)."
                )

            return self.delete_by_id("produit", id)
        except Exception as e:
            raise Exception(f"Erreur suppression produit : {e}")

    def _ligne_vers_objet(self, ligne):
        return Produit(
            id=ligne[0],
            reference=ligne[1],
            designation=ligne[2],
            prix_unitaire=ligne[3],
            stock=ligne[4],
            date_creation=ligne[5]
        )
