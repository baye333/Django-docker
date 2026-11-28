from django.test import TestCase
from .models import Produit


class ProduitModelTests(TestCase):
    def test_string_representation_uses_product_name(self):
        produit = Produit.objects.create(nom="Produit test", prix="10.00")

        self.assertEqual(str(produit), "Produit test")

    def test_initial_products_are_available(self):
        self.assertEqual(
            set(Produit.objects.values_list("nom", flat=True)),
            {"Ordinateur portable", "Souris sans fil"},
        )
