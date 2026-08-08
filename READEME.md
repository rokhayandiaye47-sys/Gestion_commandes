#  Projet de Gestion des Commandes Fournisseurs

Application Python développée dans le cadre des cours de L2 IAGE (SEMESTRE 2).  
Ce projet met en œuvre une architecture basée sur le **Pattern DAO** (Data Access Object) avec une base de données **MySQL**.

##  Structure du Projet
- `database/` : Fichiers de configuration, de connexion et script SQL.
- `dao/` : Classes DAO pour l'accès aux données (`BaseDAO`, `FournisseurDAO`, `CommandeDAO`).
- `models/` : Modèles de données orientés objet.
- `menu/` : Interfaces en mode console.
- `main.py` : Point d'entrée de l'application.

##  Installation et Exécution

1. **Cloner le dépôt :**
   ```bash
   git clone [https://github.com/rokhayandiaye47-sys/gestion_commandes.git](https://github.com/VOTRE_NOM_UTILISATEUR/gestion_commandes.git)
   cd gestion_commandes