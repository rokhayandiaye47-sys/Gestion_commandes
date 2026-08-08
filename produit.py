
from datetime import date


class Produit:

    def __init__(self, reference, designation, prix_unitaire, stock=0,
                 id=None, date_creation=None):
        self.id = id
        self.reference = reference
        self.designation = designation
        self.prix_unitaire = float(prix_unitaire)
        self.stock = int(stock)
        self.date_creation = date_creation or date.today()

    def __str__(self):
        return f"[{self.id}] {self.reference} - {self.designation} | {self.prix_unitaire} FCFA | Stock: {self.stock}"
