from database.connexion import db
from menu.interface import Interface


def main():
    print("======================================================")
    print("   GESTION DES COMMANDES FOURNISSEURS - ISI Dakar")
    print("======================================================")
    print(" Connexion à la base de données...")

    try:
        db.connecter()

        interface = Interface()
        interface.menu_principal()

    except KeyboardInterrupt:
        print("\n Interruption détectée. Fermeture propre...")
    except Exception as e:
        print(f"\n Impossible de démarrer : {e}")
    finally:
        db.close()


if __name__ == "__main__":
    main()