
from dao.fournisseur_dao import FournisseurDAO
from dao.produit_dao import ProduitDAO
from dao.commande_dao import CommandeDAO
from models.fournisseur import Fournisseur
from models.produit import Produit
from models.commande import Commande, LigneCommande


class Interface:

    def __init__(self):
        self.fournisseur_dao = FournisseurDAO()
        self.produit_dao = ProduitDAO()
        self.commande_dao = CommandeDAO()

    # ------------------------------------------------------------------ #
    #  Utilitaires                                                         #
    # ------------------------------------------------------------------ #

    def _saisir_entier(self, message, min_val=None, max_val=None):
        while True:
            try:
                valeur = int(input(message))
                if min_val is not None and valeur < min_val:
                    print(f" La valeur doit être >= {min_val}")
                    continue
                if max_val is not None and valeur > max_val:
                    print(f" La valeur doit être <= {max_val}")
                    continue
                return valeur
            except ValueError:
                print(" Veuillez entrer un nombre entier valide.")

    def _saisir_decimal(self, message, min_val=0.0):
        while True:
            try:
                valeur = float(input(message))
                if valeur <= min_val:
                    print(f" La valeur doit être > {min_val}")
                    continue
                return valeur
            except ValueError:
                print(" Veuillez entrer un nombre valide.")

    def _afficher_separateur(self, titre=""):
        print("\n" + "=" * 55)
        if titre:
            print(f"    {titre}")
            print("=" * 55)

    # ------------------------------------------------------------------ #
    #  Menu principal                                                      #
    # ------------------------------------------------------------------ #

    def menu_principal(self):
        while True:
            self._afficher_separateur("GESTION DES COMMANDES FOURNISSEURS")
            print("1. Gérer les fournisseurs")
            print("2. Gérer les produits")
            print("3. Gérer les commandes")
            print("4. Rapports et statistiques")
            print("5. Quitter")
            print("-" * 55)

            choix = input("Votre choix : ")

            if choix == "1":
                self.menu_fournisseurs()
            elif choix == "2":
                self.menu_produits()
            elif choix == "3":
                self.menu_commandes()
            elif choix == "4":
                self.menu_rapports()
            elif choix == "5":
                print("CIAO CIAO !!!")
                break
            else:
                print("Choix invalide, veuillez réessayer.")



    def menu_fournisseurs(self):
        while True:
            print("======GESTION DES FOURNISSEURS======")
            print("1. Ajouter un fournisseur")
            print("2. Lister tous les fournisseurs")
            print("3. Voir le détail d'un fournisseur")
            print("4. Modifier un fournisseur")
            print("5. Supprimer un fournisseur")
            print("6. Rechercher un fournisseur")
            print("7. Retour au menu principal")

            choix = input("Votre choix : ")

            if choix == "1":
                self._ajouter_fournisseur()
            elif choix == "2":
                self._lister_fournisseurs()
            elif choix == "3":
                self._detail_fournisseur()
            elif choix == "4":
                self._modifier_fournisseur()
            elif choix == "5":
                self._supprimer_fournisseur()
            elif choix == "6":
                self._rechercher_fournisseur()
            elif choix == "7":
                self.menu_principal()
                break
            else:
                print("Choix invalide.")


    def _ajouter_fournisseur(self):
        print("\n AJOUT D'UN FOURNISSEUR")
        try:
            code = input("Code (ex: F001) : ").strip()
            raison_sociale = input("Raison sociale  : ").strip()
            email = input("Email           : ").strip()
            telephone = input("Téléphone       : ").strip()
            adresse = input("Adresse         : ").strip()

            if not code or not raison_sociale:
                print(" Le code et la raison sociale sont obligatoires.")
                return

            fournisseur = Fournisseur(
                code=code, raison_sociale=raison_sociale,
                email=email, telephone=telephone, adresse=adresse
            )
            resultat = self.fournisseur_dao.ajouter(fournisseur)
            print(f" Fournisseur ajouté avec succès (ID: {resultat.id})")
        except Exception as e:
            print(f" Erreur : {e}")
    def _lister_fournisseurs(self):
        try:
            fournisseurs = self.fournisseur_dao.get_all()
            if not fournisseurs:
                print(" Aucun fournisseur enregistré.")
                return
            print(f"\n Liste des fournisseurs ({len(fournisseurs)}) :")
            print("--------------------------------------------------------------------" )
            for f in fournisseurs:
                print(f"  Identifiant:[{f.id}] | Code:{f.code} |Raison sociale:{f.raison_sociale}")
                print(f"       Email: {f.email} | Tél: {f.telephone}")
            print("--------------------------------------------------------------------" )
        except Exception as e:
            print(f" Erreur : {e}")

    def _detail_fournisseur(self):
        try:
            id_f = self._saisir_entier("ID du fournisseur : ", min_val=1)
            f = self.fournisseur_dao.get_by_id(id_f)
            if f:
                print(f"\n Détail du fournisseur [{f.id}]")
                print(f"  Code          : {f.code}")
                print(f"  Raison sociale: {f.raison_sociale}")
                print(f"  Email         : {f.email}")
                print(f"  Téléphone     : {f.telephone}")
                print(f"  Adresse       : {f.adresse}")
                print(f"  Date création : {f.date_creation}")
            else:
                print(" Fournisseur introuvable.")
        except Exception as e:
            print(f" Erreur : {e}")


    def _modifier_fournisseur(self):
        try:
            id_f = self._saisir_entier("ID du fournisseur à modifier : ", min_val=1)
            f = self.fournisseur_dao.get_by_id(id_f)
            if not f:
                print(" Fournisseur introuvable.")
                return

            print(f"\n  Modification de {f.code} (appuyez sur Entrée pour garder la valeur actuelle)")
            nouveau_code = input(f"Code ({f.code}) : ").strip()
            nouvelle_raison = input(f"Raison sociale ({f.raison_sociale}) : ").strip()
            nouvel_email = input(f"Email ({f.email}) : ").strip()
            nouveau_tel = input(f"Téléphone ({f.telephone}) : ").strip()
            nouvelle_adresse = input(f"Adresse ({f.adresse}) : ").strip()

            # Garder les anciennes valeurs si l'utilisateur n'a rien saisi
            if nouveau_code:
                f.code = nouveau_code
            if nouvelle_raison:
                f.raison_sociale = nouvelle_raison
            if nouvel_email:
                f.email = nouvel_email
            if nouveau_tel:
                f.telephone = nouveau_tel
            if nouvelle_adresse:
                f.adresse = nouvelle_adresse

            self.fournisseur_dao.modifier(f)
            print(" Fournisseur modifié avec succès.")
        except Exception as e:
            print(f" Erreur : {e}")

    def _supprimer_fournisseur(self):
        try:
            id_f = self._saisir_entier("ID du fournisseur à supprimer : ", min_val=1)
            confirmation = input(" Confirmer la suppression ? (oui/non) : ").strip().lower()
            if confirmation == "oui":
                self.fournisseur_dao.supprimer(id_f)
                print(" Fournisseur supprimé.")
            else:
                print(" Suppression annulée.")
        except Exception as e:
            print(f" {e}")

    def _rechercher_fournisseur(self):
        try:
            terme = input("Entrez le code ou la raison sociale : ").strip()
            resultats = self.fournisseur_dao.rechercher(terme)
            if resultats:
                print(f"\n {len(resultats)} résultat(s) :")
                for f in resultats:
                    print(f"  [{f.id}] {f.code} - {f.raison_sociale}")
                    print(f"       Email: {f.email} | Télèphone: {f.telephone}")
            else:
                print(" Aucun résultat trouvé.")
        except Exception as e:
            print(f" Erreur : {e}")

    # ------------------------------------------------------------------ #
    #  Menu Produits                                                       #
    # ------------------------------------------------------------------ #

    def menu_produits(self):

        while True:
            print("\n--- GESTION DES PRODUITS ---")
            print("1. Ajouter un produit")
            print("2. Lister tous les produits")
            print("3. Voir le détail d'un produit")
            print("4. Modifier un produit")
            print("5. Supprimer un produit")
            print("6. Rechercher par désignation")
            print("7. Alerte stock faible")
            print("8. Retour au menu principal")

            choix = input("Votre choix : ")

            if choix == "1":
                self._ajouter_produit()

            elif choix == "2":
                self._lister_produits()

            elif choix == "3":
                self._detail_produit()

            elif choix == "4":
                self._modifier_produit()

            elif choix == "5":
                self._supprimer_produit()

            elif choix == "6":
                self._rechercher_produit()

            elif choix == "7":
                self.stock_faible()
            elif choix == "8":
                break
            else:
                print(" Choix invalide.")


    def _ajouter_produit(self):
        print("\n AJOUT D'UN PRODUIT")
        try:
            reference = input("Référence (ex: REF001) : ").strip()
            designation = input("Désignation           : ").strip()

            if not reference or not designation:
                print(" La référence et la désignation sont obligatoires.")
                return

            prix = self._saisir_decimal("Prix unitaire (FCFA)  : ", min_val=0)
            stock = self._saisir_entier("Stock initial         : ", min_val=0)

            produit = Produit(
                reference=reference, designation=designation,
                prix_unitaire=prix, stock=stock
            )
            resultat = self.produit_dao.ajouter(produit)
            print(f" Produit ajouté avec succès (ID: {resultat.id})")
        except Exception as e:
            print(f" Erreur : {e}")

    def _lister_produits(self):
        try:
            produits = self.produit_dao.get_all()
            if not produits:
                print(" Aucun produit enregistré.")
                return
            print(f"\n Liste des produits ({len(produits)}) :")
            print("-" * 65)
            print(f"  {'ID':<4} {'Référence':<10} {'Désignation':<25} {'Prix':>10} {'Stock':>6}")
            print("-" * 65)
            for p in produits:
                print(f"  [{p.id:<3}] {p.reference:<10} {p.designation:<25} {p.prix_unitaire:>9.0f}F {p.stock:>5}")
            print("-" * 65)
        except Exception as e:
            print(f" Erreur : {e}")

    def _detail_produit(self):
        """Affiche le détail complet d'un produit"""
        try:
            id_p = self._saisir_entier("ID du produit : ", min_val=1)
            p = self.produit_dao.get_by_id(id_p)
            if p:
                print(f"\n Détail du produit [{p.id}]")
                print(f"  Référence     : {p.reference}")
                print(f"  Désignation   : {p.designation}")
                print(f"  Prix unitaire : {p.prix_unitaire} FCFA")
                print(f"  Stock         : {p.stock} unités")
                print(f"  Date création : {p.date_creation}")
            else:
                print(" Produit introuvable.")
        except Exception as e:
            print(f" Erreur : {e}")


    def _modifier_produit(self):
        try:
            id_p = self._saisir_entier("ID du produit à modifier : ", min_val=1)
            p = self.produit_dao.get_by_id(id_p)
            if not p:
                print(" Produit introuvable.")
                return

            print(f"\n  Modification de {p.reference} (Entrée pour garder la valeur actuelle)")
            nouvelle_ref = input(f"Référence ({p.reference}) : ").strip()
            nouvelle_desig = input(f"Désignation ({p.designation}) : ").strip()
            nouveau_prix = input(f"Prix unitaire ({p.prix_unitaire}) : ").strip()
            nouveau_stock = input(f"Stock ({p.stock}) : ").strip()

            if nouvelle_ref:
                p.reference = nouvelle_ref
            if nouvelle_desig:
                p.designation = nouvelle_desig
            if nouveau_prix:
                try:
                    p.prix_unitaire = float(nouveau_prix)
                except ValueError:
                    print(" Prix invalide, valeur conservée.")
            if nouveau_stock:
                try:
                    p.stock = int(nouveau_stock)
                except ValueError:
                    print(" Stock invalide, valeur conservée.")

            self.produit_dao.modifier(p)
            print(" Produit modifié avec succès.")
        except Exception as e:
            print(f" Erreur : {e}")

    def _supprimer_produit(self):
        try:
            id_p = self._saisir_entier("ID du produit à supprimer : ", min_val=1)
            confirmation = input("  Confirmer la suppression ? (oui/non) : ").strip().lower()
            if confirmation == "oui":
                self.produit_dao.supprimer(id_p)
                print(" Produit supprimé.")
            else:
                print(" Suppression annulée.")
        except Exception as e:
            print(f" {e}")

    def _rechercher_produit(self):
        try:
            terme = input("Désignation à rechercher : ").strip()
            resultats = self.produit_dao.rechercher_par_designation(terme)
            if resultats:
                print(f"\n {len(resultats)} résultat(s) :")
                for p in resultats:
                    print(f"  [{p.id}] {p.reference} - {p.designation} | {p.prix_unitaire} FCFA | Stock: {p.stock}")
            else:
                print(" Aucun résultat trouvé.")
        except Exception as e:
            print(f" Erreur : {e}")

    def stock_faible(self):
        try:
            seuil = self._saisir_entier("Seuil d'alerte (stock minimum) : ", min_val=0)
            produits = self.produit_dao.get_stock_faible(seuil)
            if produits:
                print(f"\n  {len(produits)} produit(s) en stock faible (< {seuil}) :")
                print("-" * 55)
                for p in produits:
                    print(f"  [{p.id}] {p.reference} - {p.designation} = Stock: {p.stock}")
            else:
                print(f" Tous les produits ont un stock >= {seuil}.")
        except Exception as e:
            print(f" Erreur : {e}")

    # ------------------------------------------------------------------ #
    #  Menu Commandes                                                      #
    # ------------------------------------------------------------------ #

    def menu_commandes(self):
        while True:
            print("\n--- GESTION DES COMMANDES ---")
            print("1. Créer une nouvelle commande")
            print("2. Lister toutes les commandes")
            print("3. Voir le détail d'une commande")
            print("4. Changer le statut d'une commande")
            print("5. Annuler une commande")
            print("6. Supprimer une commande")
            print("7. Retour au menu principal")

            choix = input("Votre choix : ")

            if choix == "1":
                self._creer_commande()
            elif choix == "2":
                self._detail_commande()
            elif choix == "3":
                self._lister_commandes()
            elif choix == "4":
                self._changer_statut()
            elif choix == "5":
                self._annuler_commande()
            elif choix == "6":
                self._supprimer_commande()
            elif choix == "7":
                break
            else:
                print(" Choix invalide.")

    def _lister_commandes(self):
        try:
            commandes = self.commande_dao.get_all()
            if not commandes:
                print(" Aucune commande enregistrée.")
                return
            print(f"\n Liste des commandes ({len(commandes)}) :")
            print("-" * 70)
            print(f"  {'ID':<4} {'Numéro':<10} {'Fournisseur':<20} {'Montant':>12} {'Statut':<12}")
            print("-" * 70)
            for c in commandes:
                print(f"  [{c.id:<3}] {c.numero:<10} {c.raison_sociale:<20} {c.montant_total:>10.0f}F {c.statut:<12}")
            print("-" * 70)
        except Exception as e:
            print(f" Erreur : {e}")

    def _detail_commande(self):
        try:
            id_c = self._saisir_entier("ID de la commande : ", min_val=1)
            c = self.commande_dao.get_by_id(id_c)
            if not c:
                print(" Commande introuvable.")
                return

            print(f"\n Commande {c.numero}")
            print(f"  Fournisseur   : {c.raison_sociale}")
            print(f"  Date          : {c.date_commande}")
            print(f"  Statut        : {c.statut}")
            print(f"  Montant total : {c.montant_total} FCFA")
            print("\n  Lignes de commande :")
            print("  " + "-" * 50)
            if c.lignes:
                for ligne in c.lignes:
                    print(f"  - {ligne.designation} | x{ligne.quantite} | {ligne.prix_unitaire} FCFA | Sous-total: {ligne.sous_total} FCFA")
            else:
                print("  (aucune ligne)")
            print("  " + "-" * 50)
        except Exception as e:
            print(f" Erreur : {e}")

    def _creer_commande(self):
        print("\n CRÉATION D'UNE COMMANDE")
        try:
            numero = input("Numéro de commande (ex: CMD001) : ").strip()
            if not numero:
                print(" Le numéro est obligatoire.")
                return

            if self.commande_dao.get_by_numero(numero):
                print(f" Le numéro {numero} existe déjà.")
                return

            self._lister_fournisseurs()
            fournisseur_id = self._saisir_entier("ID du fournisseur : ", min_val=1)
            if not self.fournisseur_dao.get_by_id(fournisseur_id):
                print(" Fournisseur introuvable.")
                return

            lignes_a_ajouter = []

            print("\n  Ajout des produits (entrez 0 pour terminer) :")
            while True:
                self._lister_produits()
                produit_id = self._saisir_entier("  ID du produit (0 pour terminer) : ", min_val=0)
                if produit_id == 0:
                    break

                produit = self.produit_dao.get_by_id(produit_id)
                if not produit:
                    print(" Produit introuvable.")
                    continue

                deja_saisi = sum(l['quantite'] for l in lignes_a_ajouter if l['produit_id'] == produit_id)
                stock_effectif = produit.stock - deja_saisi

                quantite = self._saisir_entier(f"  Quantité (stock disponible: {stock_effectif}) : ", min_val=1)

                if quantite > stock_effectif:
                    print(f" Stock insuffisant (disponible: {stock_effectif}).")
                    continue

                lignes_a_ajouter.append({
                    'produit_id': produit.id,
                    'quantite': quantite,
                    'prix_unitaire': produit.prix_unitaire,
                    'designation': produit.designation
                })
                print(f"  {produit.designation} x{quantite} ajouté au panier.")

            if not lignes_a_ajouter:
                print(" Aucun produit sélectionné. Création de commande annulée.")
                return

            commande = Commande(numero=numero, fournisseur_id=fournisseur_id)
            commande = self.commande_dao.ajouter(commande)

            for item in lignes_a_ajouter:
                ligne = LigneCommande(
                    commande_id=commande.id,
                    produit_id=item['produit_id'],
                    quantite=item['quantite'],
                    prix_unitaire=item['prix_unitaire']
                )
                self.commande_dao.ajouter_ligne(ligne)

                produit = self.produit_dao.get_by_id(item['produit_id'])
                self.produit_dao.mettre_a_jour_stock(produit.id, produit.stock - item['quantite'])

            print(f"\n Commande {numero} créée avec succès (ID: {commande.id})")

        except Exception as e:
            print(f" Erreur lors de la création : {e}")

    def _supprimer_commande(self):
        try:
            id_c = self._saisir_entier("ID de la commande à supprimer : ", min_val=1)
            c = self.commande_dao.get_by_id(id_c)
            if not c:
                print(" Commande introuvable.")
                return

            confirmation = input(f"  Supprimer définitivement la commande {c.numero} ? (oui/non) : ").strip().lower()
            if confirmation != "oui":
                print(" Suppression annulée.")
                return

            if c.statut != "ANNULEE":
                for ligne in c.lignes:
                    produit = self.produit_dao.get_by_id(ligne.produit_id)
                    if produit:
                        self.produit_dao.mettre_a_jour_stock(
                            produit.id, produit.stock + ligne.quantite
                        )

            self.commande_dao.supprimer(id_c)
            print(" Commande supprimée et stocks réajustés.")

        except Exception as e:
            print(f" Erreur : {e}")
    def _changer_statut(self):
        """Change le statut d'une commande"""
        try:
            id_c = self._saisir_entier("ID de la commande : ", min_val=1)
            c = self.commande_dao.get_by_id(id_c)
            if not c:
                print(" Commande introuvable.")
                return

            print(f"\n  Commande {c.numero} | Statut actuel : {c.statut}")
            print("  Nouveaux statuts possibles :")
            print("  1. VALIDEE")
            print("  2. LIVREE")

            choix = input("  Votre choix : ").strip()
            statuts = {"1": "VALIDEE", "2": "LIVREE"}

            if choix not in statuts:
                print(" Choix invalide.")
                return

            nouveau_statut = statuts[choix]
            self.commande_dao.changer_statut(id_c, nouveau_statut)
            print(f" Statut mis à jour : {c.statut} → {nouveau_statut}")

        except Exception as e:
            print(f" {e}")

    def _annuler_commande(self):
        try:
            id_c = self._saisir_entier("ID de la commande à annuler : ", min_val=1)
            c = self.commande_dao.get_by_id(id_c)
            if not c:
                print(" Commande introuvable.")
                return

            if c.statut == "ANNULEE":
                print(" Cette commande est déjà annulée.")
                return

            if c.statut == "LIVREE":
                print(" Impossible d'annuler une commande déjà livrée.")
                return

            confirmation = input(f"⚠  Annuler la commande {c.numero} ? (oui/non) : ").strip().lower()
            if confirmation != "oui":
                print(" Annulation abandonnée.")
                return

            for ligne in c.lignes:
                produit = self.produit_dao.get_by_id(ligne.produit_id)
                if produit:
                    self.produit_dao.mettre_a_jour_stock(
                        produit.id, produit.stock + ligne.quantite
                    )

            self.commande_dao.changer_statut(id_c, "ANNULEE")
            print(f" Commande {c.numero} annulée. Stocks remis à jour.")

        except Exception as e:
            print(f" {e}")



    # ------------------------------------------------------------------ #
    #  Menu Rapports                                                       #
    # ------------------------------------------------------------------ #

    def menu_rapports(self):
        while True:
            print("\n--- RAPPORTS ET STATISTIQUES ---")
            print("1. Commandes par fournisseur")
            print("2. Commandes en attente de validation")
            print("3. Valeur totale du stock")
            print("4. Top 5 des produits les plus commandés")
            print("5. Chiffre d'affaires total")
            print("6. Retour au menu principal")

            choix = input("Votre choix : ")

            if choix == "1":
                self._rapport_commandes_par_fournisseur()
            elif choix == "2":
                self._rapport_commandes_en_attente()
            elif choix == "3":
                self._rapport_valeur_stock()
            elif choix == "4":
                self._rapport_top5_produits()
            elif choix == "5":
                self._rapport_chiffre_affaires()
            elif choix == "6":
                break
            else:
                print(" Choix invalide.")

    def _rapport_commandes_par_fournisseur(self):
        try:
            self._lister_fournisseurs()
            fournisseur_id = self._saisir_entier("ID du fournisseur : ", min_val=1)
            f = self.fournisseur_dao.get_by_id(fournisseur_id)
            if not f:
                print(" Fournisseur introuvable.")
                return

            commandes = self.commande_dao.get_par_fournisseur(fournisseur_id)
            print(f"\n Commandes de {f.raison_sociale} ({len(commandes)}) :")
            print("-" * 55)
            for c in commandes:
                print(f"  {c.numero} | {c.date_commande} | {c.statut} | {c.montant_total} FCFA")
            if not commandes:
                print("  Aucune commande pour ce fournisseur.")
        except Exception as e:
            print(f" Erreur : {e}")

    def _rapport_commandes_en_attente(self):
        try:
            commandes = self.commande_dao.get_en_attente()
            if not commandes:
                print(" Aucune commande en attente.")
                return
            print(f"\n Commandes EN ATTENTE ({len(commandes)}) :")
            print("-" * 55)
            for c in commandes:
                print(f"  [{c.id}] {c.numero} | {c.raison_sociale} | {c.montant_total} FCFA")
        except Exception as e:
            print(f" Erreur : {e}")

    def _rapport_valeur_stock(self):
        try:
            valeur = self.commande_dao.get_valeur_stock()
            print(f"\n Valeur totale du stock : {valeur:,.0f} FCFA")
        except Exception as e:
            print(f" Erreur : {e}")

    def _rapport_top5_produits(self):
        try:
            top5 = self.commande_dao.get_top5_produits()
            if not top5:
                print(" Aucune donnée disponible.")
                return
            print("\n Top 5 des produits les plus commandés :")
            print("-" * 50)
            for i, ligne in enumerate(top5, start=1):
                print(f"  {i}. {ligne[0]} - {ligne[1]} → {ligne[2]} unités commandées")
        except Exception as e:
            print(f" Erreur : {e}")

    def _rapport_chiffre_affaires(self):
        try:
            ca = self.commande_dao.get_chiffre_affaires()
            print(f"\n Chiffre d'affaires total (VALIDEE + LIVREE) : {ca:,.0f} FCFA")
        except Exception as e:
            print(f" Erreur : {e}")
