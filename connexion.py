import mysql.connector

class DatabaseConnection:
    def __init__(self):
        self.connection = None

    def connecter(self):
        if not self.connection or not self.connection.is_connected():
            try:
                self.connection = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="",
                    database="gestion_commandes"
                )
                print(" Connexion à la base de données réussie.")
            except mysql.connector.Error as err:
                print(f" Erreur de connexion : {err}")
                raise err

    def execute_query(self, query, params=None):

        if not self.connection or not self.connection.is_connected():
            self.connecter()

        cursor = self.connection.cursor(buffered=True)
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            query_type = query.strip().upper()
            if query_type.startswith("SELECT"):
                resultats = cursor.fetchall()
                cursor.close()
                return resultats

            self.connection.commit()
            last_id = cursor.lastrowid
            cursor.close()

            if query_type.startswith("INSERT"):
                return last_id

            return True

        except Exception as e:
            if self.connection:
                self.connection.rollback()
            cursor.close()
            raise e

    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print(" Connexion fermée.")

db = DatabaseConnection()