# -*- coding: utf-8 -*-
"""Testy unittest dla klasy Product.

Uruchomienie: python -m unittest test_product_unittest -v
"""

import unittest
from product import Product


class TestProduct(unittest.TestCase):

    def setUp(self):
        """Przygotuj instancje Product do testow."""
        self.product = Product("Laptop", 2999.99, 10)

    # --- Testy add_stock ---

    def test_add_stock_positive(self):
        """Sprawdz, czy dodanie towaru zwieksza quantity."""
        self.product.add_stock(5)
        self.assertEqual(self.product.quantity, 15)

    def test_add_stock_zero(self):
        """Dodanie zera nie zmienia quantity."""
        self.product.add_stock(0)
        self.assertEqual(self.product.quantity, 10)

    def test_add_stock_negative_raises(self):
        """Sprawdz, czy ujemna wartosc rzuca ValueError."""
        with self.assertRaises(ValueError):
            self.product.add_stock(-1)

    # --- Testy remove_stock ---

    def test_remove_stock_positive(self):
        """Sprawdz, czy usuniecie towaru zmniejsza quantity."""
        self.product.remove_stock(3)
        self.assertEqual(self.product.quantity, 7)

    def test_remove_stock_all(self):
        """Mozna usunac dokladnie tyle ile jest w magazynie."""
        self.product.remove_stock(10)
        self.assertEqual(self.product.quantity, 0)

    def test_remove_stock_too_much_raises(self):
        """Sprawdz, czy proba usuniecia wiecej niz jest dostepne rzuca ValueError."""
        with self.assertRaises(ValueError):
            self.product.remove_stock(11)

    def test_remove_stock_negative_raises(self):
        """Sprawdz, czy ujemna wartosc rzuca ValueError."""
        with self.assertRaises(ValueError):
            self.product.remove_stock(-5)

    # --- Testy is_available ---

    def test_is_available_when_in_stock(self):
        """Sprawdz, czy produkt z quantity > 0 jest dostepny."""
        self.assertTrue(self.product.is_available())

    def test_is_not_available_when_empty(self):
        """Sprawdz, czy produkt z quantity == 0 nie jest dostepny."""
        empty = Product("Nic", 10.0, 0)
        self.assertFalse(empty.is_available())

    def test_is_available_after_removing_all(self):
        """Po usunieciu calego stanu produkt jest niedostepny."""
        self.product.remove_stock(10)
        self.assertFalse(self.product.is_available())

    # --- Testy total_value ---

    def test_total_value(self):
        """Sprawdz, czy total_value zwraca price * quantity."""
        self.assertAlmostEqual(self.product.total_value(), 2999.99 * 10)

    def test_total_value_empty(self):
        """total_value dla pustego magazynu == 0."""
        empty = Product("Test", 50.0, 0)
        self.assertEqual(empty.total_value(), 0.0)

    # --- Testy apply_discount (zadanie dodatkowe) ---

    def test_apply_discount_50_percent(self):
        """Rabat 50% obniza cene o polowe."""
        p = Product("Krzeslo", 100.0, 1)
        p.apply_discount(50)
        self.assertAlmostEqual(p.price, 50.0)

    def test_apply_discount_0_percent(self):
        """Rabat 0% nie zmienia ceny."""
        p = Product("Krzeslo", 100.0, 1)
        p.apply_discount(0)
        self.assertAlmostEqual(p.price, 100.0)

    def test_apply_discount_100_percent(self):
        """Rabat 100% obniza cene do 0."""
        p = Product("Krzeslo", 100.0, 1)
        p.apply_discount(100)
        self.assertAlmostEqual(p.price, 0.0)

    def test_apply_discount_negative_raises(self):
        """Ujemny procent rzuca ValueError."""
        with self.assertRaises(ValueError):
            self.product.apply_discount(-10)

    def test_apply_discount_over_100_raises(self):
        """Procent > 100 rzuca ValueError."""
        with self.assertRaises(ValueError):
            self.product.apply_discount(101)

    # --- Testy konstruktora ---

    def test_negative_price_raises(self):
        """Ujemna cena przy tworzeniu rzuca ValueError."""
        with self.assertRaises(ValueError):
            Product("Zly", -1.0, 5)

    def test_negative_quantity_raises(self):
        """Ujemna ilosc przy tworzeniu rzuca ValueError."""
        with self.assertRaises(ValueError):
            Product("Zly", 10.0, -3)


if __name__ == "__main__":
    unittest.main()
