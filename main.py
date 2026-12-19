from dao import BoutiqueErreur
from modeles import Client, Produit
from mysql_dao import MySQLDAO
from sqlite_dao import SQLiteDAO


def menu(dao):
    while True:
        print("\n1. Ajouter un produit\n2. Ajouter un client\n3. Produits\n4. Clients")
        print("5. Chercher un client\n6. Modifier un prix\n0. Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix == "1":
                nom = input("Nom : ")
                prix = float(input("Prix : "))
                print("Produit ajoute :", dao.ajouter_produit(Produit(None, nom, prix)))
            elif choix == "2":
                nom = input("Nom : ")
                email = input("Email : ")
                print("Client ajoute :", dao.ajouter_client(Client(None, nom, email)))
            elif choix == "3":
                for produit in dao.lister_produits():
                    print(produit)
            elif choix == "4":
                for client in dao.lister_clients():
                    print(client)
            elif choix == "5":
                client = dao.rechercher_client(input("Email : "))
                print(client if client else "Client introuvable")
            elif choix == "6":
                numero = int(input("Id produit : "))
                prix = float(input("Nouveau prix : "))
                print("Prix modifie" if dao.modifier_prix(numero, prix) else "Produit introuvable")
            elif choix == "0":
                return
            else:
                print("Choix inconnu")
        except (ValueError, BoutiqueErreur) as erreur:
            print("Erreur :", erreur)


def main():
    print("1. SQLite\n2. MySQL")
    choix = input("Base : ").strip()
    if choix not in ("1", "2"):
        print("Choix inconnu")
        return
    try:
        dao = SQLiteDAO() if choix == "1" else MySQLDAO()
        try:
            menu(dao)
        finally:
            dao.fermer()
    except (BoutiqueErreur, ValueError) as erreur:
        print("Erreur de base :", erreur)


if __name__ == "__main__":
    main()
