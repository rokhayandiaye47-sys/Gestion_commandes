
from abc import ABC, abstractmethod
from database.connexion import db


class BaseDAO(ABC):

    def __init__(self):
        self.db = db

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, id):
        pass

    @abstractmethod
    def ajouter(self, objet):
        pass

    @abstractmethod
    def modifier(self, objet):
        pass

    def delete_by_id(self, table, id):

        try:
            query = f"DELETE FROM {table} WHERE id = %s"
            lignes = self.db.execute_query(query, (id,))
            return lignes > 0
        except Exception as e:
            raise Exception(f"Erreur suppression dans {table} : {e}")
