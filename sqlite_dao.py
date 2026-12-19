import sqlite3

from dao import BoutiqueDAO, BoutiqueErreur


class SQLiteDAO(BoutiqueDAO):
    def __init__(self, fichier="boutique.db"):
        try:
            connexion = sqlite3.connect(fichier)
        except sqlite3.Error as erreur:
            raise BoutiqueErreur(str(erreur)) from erreur
        super().__init__(connexion, sqlite3.Error)
        try:
            with self.curseur(True) as cur:
                cur.execute("CREATE TABLE IF NOT EXISTS produits (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT NOT NULL, prix REAL NOT NULL)")
                cur.execute("CREATE TABLE IF NOT EXISTS clients (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT NOT NULL, email TEXT NOT NULL)")
        except BoutiqueErreur:
            connexion.close()
            raise
