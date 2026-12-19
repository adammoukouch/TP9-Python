import os

from dao import BoutiqueDAO, BoutiqueErreur


class MySQLDAO(BoutiqueDAO):
    marque = "%s"

    def __init__(self):
        try:
            import mysql.connector
        except ImportError as erreur:
            raise BoutiqueErreur("Installez mysql-connector-python pour utiliser MySQL.") from erreur

        config = {
            "host": os.getenv("MYSQL_HOST", "localhost"),
            "port": int(os.getenv("MYSQL_PORT", "3306")),
            "user": os.getenv("MYSQL_USER", "root"),
            "password": os.getenv("MYSQL_PASSWORD", ""),
        }
        try:
            connexion = mysql.connector.connect(**config)
            super().__init__(connexion, mysql.connector.Error)
            try:
                with self.curseur(True) as cur:
                    cur.execute("CREATE DATABASE IF NOT EXISTS boutique")
                    cur.execute("USE boutique")
                    cur.execute("CREATE TABLE IF NOT EXISTS produits (id INT PRIMARY KEY AUTO_INCREMENT, nom VARCHAR(150) NOT NULL, prix DECIMAL(12,2) NOT NULL)")
                    cur.execute("CREATE TABLE IF NOT EXISTS clients (id INT PRIMARY KEY AUTO_INCREMENT, nom VARCHAR(150) NOT NULL, email VARCHAR(255) NOT NULL)")
            except BoutiqueErreur:
                connexion.close()
                raise
        except mysql.connector.Error as erreur:
            raise BoutiqueErreur(str(erreur)) from erreur
