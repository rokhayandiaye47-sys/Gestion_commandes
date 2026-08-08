
from .base_dao import BaseDAO
from models.fournisseur import Fournisseur


class FournisseurDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    def get_all(self):
        try:
            query = "SELECT id, code, raison_sociale, email, telephone, adresse, date_creation FROM fournisseur"
            resultats = self.db.execute_query(query)
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur récupération fournisseurs : {e}")

    def get_by_id(self, id):
        try:
            query = "SELECT id, code, raison_sociale, email, telephone, adresse, date_creation FROM fournisseur WHERE id = %s"
            resultats = self.db.execute_query(query, (id,))
            if resultats:
                return self._ligne_vers_objet(resultats[0])
            return None
        except Exception as e:
            raise Exception(f"Erreur récupération fournisseur ID {id} : {e}")

    def get_by_code(self, code):
        try:
            query = "SELECT id, code, raison_sociale, email, telephone, adresse, date_creation FROM fournisseur WHERE code = %s"
            resultats = self.db.execute_query(query, (code,))
            if resultats:
                return self._ligne_vers_objet(resultats[0])
            return None
        except Exception as e:
            raise Exception(f"Erreur récupération fournisseur code {code} : {e}")

    def rechercher(self, terme):
        try:
            query = """
                SELECT id, code, raison_sociale, email, telephone, adresse, date_creation
                FROM fournisseur
                WHERE code LIKE %s OR raison_sociale LIKE %s
            """
            pattern = f"%{terme}%"
            resultats = self.db.execute_query(query, (pattern, pattern))
            return [self._ligne_vers_objet(ligne) for ligne in resultats]
        except Exception as e:
            raise Exception(f"Erreur recherche fournisseur : {e}")

    def ajouter(self, fournisseur):
        try:
            query = """
                INSERT INTO fournisseur (code, raison_sociale, email, telephone, adresse, date_creation)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            params = (
                fournisseur.code,
                fournisseur.raison_sociale,
                fournisseur.email,
                fournisseur.telephone,
                fournisseur.adresse,
                fournisseur.date_creation
            )
            nouvel_id = self.db.execute_query(query, params)
            fournisseur.id = nouvel_id
            return fournisseur
        except Exception as e:
            raise Exception(f"Erreur ajout fournisseur : {e}")

    def modifier(self, fournisseur):
        try:
            query = """
                UPDATE fournisseur
                SET code = %s, raison_sociale = %s, email = %s,
                    telephone = %s, adresse = %s
                WHERE id = %s
            """
            params = (
                fournisseur.code,
                fournisseur.raison_sociale,
                fournisseur.email,
                fournisseur.telephone,
                fournisseur.adresse,
                fournisseur.id
            )
            lignes = self.db.execute_query(query, params)
            return lignes > 0
        except Exception as e:
            raise Exception(f"Erreur modification fournisseur : {e}")

    def supprimer(self, id):
        try:
            query_verif = "SELECT COUNT(*) FROM commande WHERE fournisseur_id = %s"
            resultats = self.db.execute_query(query_verif, (id,))
            nb_commandes = resultats[0][0]

            if nb_commandes > 0:
                raise Exception(
                    f"Impossible de supprimer : ce fournisseur a {nb_commandes} commande(s) associée(s)."
                )

            return self.delete_by_id("fournisseur", id)
        except Exception as e:
            raise Exception(f"Erreur suppression fournisseur : {e}")

    def _ligne_vers_objet(self, ligne):
        return Fournisseur(
            id=ligne[0],
            code=ligne[1],
            raison_sociale=ligne[2],
            email=ligne[3],
            telephone=ligne[4],
            adresse=ligne[5],
            date_creation=ligne[6]
        )
