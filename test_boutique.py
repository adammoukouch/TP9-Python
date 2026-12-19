import unittest

from modeles import Client, Produit
from sqlite_dao import SQLiteDAO


class TestBoutique(unittest.TestCase):
    def setUp(self):
        self.dao = SQLiteDAO(":memory:")

    def tearDown(self):
        self.dao.fermer()

    def test_produit(self):
        numero = self.dao.ajouter_produit(Produit(None, "Carnet", 18))
        self.assertEqual(self.dao.lister_produits()[0].nom, "Carnet")
        self.assertTrue(self.dao.modifier_prix(numero, 22.5))
        self.assertEqual(self.dao.lister_produits()[0].prix, 22.5)
        self.assertFalse(self.dao.modifier_prix(999, 10))

    def test_client(self):
        self.dao.ajouter_client(Client(None, "Sara", "sara@example.com"))
        self.assertEqual(len(self.dao.lister_clients()), 1)
        self.assertEqual(self.dao.rechercher_client("sara@example.com").nom, "Sara")
        self.assertIsNone(self.dao.rechercher_client("absent@example.com"))


if __name__ == "__main__":
    unittest.main()
