from contextlib import contextmanager

from modeles import Client, Produit


class BoutiqueErreur(Exception):
    pass


class BoutiqueDAO:
    marque = "?"

    def __init__(self, connexion, erreurs):
        self.connexion = connexion
        self.erreurs = erreurs

    @contextmanager
    def curseur(self, ecriture=False):
        try:
            curseur = self.connexion.cursor()
            try:
                yield curseur
                if ecriture:
                    self.connexion.commit()
            finally:
                curseur.close()
        except self.erreurs as erreur:
            if ecriture:
                self.connexion.rollback()
            raise BoutiqueErreur(str(erreur)) from erreur

    def ajouter_produit(self, produit):
        with self.curseur(True) as cur:
            cur.execute(f"INSERT INTO produits (nom, prix) VALUES ({self.marque}, {self.marque})", (produit.nom, produit.prix))
            return cur.lastrowid

    def ajouter_client(self, client):
        with self.curseur(True) as cur:
            cur.execute(f"INSERT INTO clients (nom, email) VALUES ({self.marque}, {self.marque})", (client.nom, client.email))
            return cur.lastrowid

    def lister_produits(self):
        with self.curseur() as cur:
            cur.execute("SELECT id, nom, prix FROM produits ORDER BY id")
            return [Produit(*ligne) for ligne in cur.fetchall()]

    def lister_clients(self):
        with self.curseur() as cur:
            cur.execute("SELECT id, nom, email FROM clients ORDER BY id")
            return [Client(*ligne) for ligne in cur.fetchall()]

    def rechercher_client(self, email):
        with self.curseur() as cur:
            cur.execute(f"SELECT id, nom, email FROM clients WHERE email = {self.marque}", (email,))
            ligne = cur.fetchone()
            return Client(*ligne) if ligne else None

    def modifier_prix(self, id_produit, prix):
        with self.curseur(True) as cur:
            cur.execute(f"UPDATE produits SET prix = {self.marque} WHERE id = {self.marque}", (prix, id_produit))
            return cur.rowcount > 0

    def fermer(self):
        self.connexion.close()
