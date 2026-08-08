from datetime import date


class LigneCommande:

    def __init__(self, commande_id, produit_id, quantite, prix_unitaire, id=None):
        self.id = id
        self.commande_id = commande_id
        self.produit_id = produit_id
        self.quantite = int(quantite)
        self.prix_unitaire = float(prix_unitaire)

    @property
    def sous_total(self):
        return self.quantite * self.prix_unitaire

    def __str__(self):
        return f"Produit ID:{self.produit_id} x{self.quantite} = {self.sous_total} FCFA"


class Commande:

    STATUTS = ["EN_ATTENTE", "VALIDEE", "LIVREE", "ANNULEE"]

    def __init__(self, numero, fournisseur_id, statut="EN_ATTENTE",
                 montant_total=0.0, date_commande=None, id=None, date_creation=None):
        self.id = id
        self.numero = numero
        self.fournisseur_id = fournisseur_id
        self.statut = statut
        self.montant_total = float(montant_total)
        self.date_commande = date_commande or date.today()
        self.date_creation = date_creation or date.today()
        self.lignes = []  # liste de LigneCommande

    def peut_changer_statut(self, nouveau_statut):

        if nouveau_statut == "ANNULEE":
            return self.statut not in ("LIVREE",)
        try:
            idx_actuel = self.STATUTS.index(self.statut)
            idx_nouveau = self.STATUTS.index(nouveau_statut)
            return idx_nouveau > idx_actuel
        except ValueError:
            return False

    def __str__(self):
        return f"[{self.id}] {self.numero} | Fournisseur:{self.fournisseur_id} | {self.statut} | {self.montant_total} FCFA"
