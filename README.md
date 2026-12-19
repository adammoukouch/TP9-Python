# TP 9 - Boutique

Ce projet gere les produits et les clients avec Python. On peut choisir SQLite ou MySQL dans le menu.

## Fichiers

- `modeles.py` contient les classes Produit et Client.
- `dao.py` contient les operations communes.
- `sqlite_dao.py` et `mysql_dao.py` ouvrent les bases et creent les tables.
- `main.py` affiche le menu.
- `test_boutique.py` teste les operations avec SQLite.

## Lancer le projet

Avec Python 3, ouvrir un terminal dans ce dossier et lancer :

```text
python main.py
```

Choisir 1 pour SQLite. Le fichier `boutique.db` est cree automatiquement.

## Utiliser MySQL

Installer le connecteur avec `python -m pip install -r requirements.txt`.
Un serveur MySQL doit etre disponible. Par defaut, le programme utilise localhost, le port 3306 et l'utilisateur root avec un mot de passe vide.
Les variables `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER` et `MYSQL_PASSWORD` permettent de changer la connexion. Le compte doit pouvoir creer la base et les tables.
Choisir 2 dans le menu pour utiliser MySQL.

## Tests

Lancer `python -m unittest discover -v` pour tester les ajouts, la recherche et la modification du prix avec SQLite en memoire.
