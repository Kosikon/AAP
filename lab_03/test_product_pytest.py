# -*- coding: utf-8 -*-
"""Testy pytest dla klasy Product.

Uruchomienie: pytest test_product_pytest.py -v
"""

import pytest
from product import Product


# --- Fixture ---

@pytest.fixture
def product():
    """Tworzy instancje Product do testow (odpowiednik setUp)."""
    return Product("Laptop", 2999.99, 10)


# --- Testy z fixture ---

def test_is_available(product):
    """Sprawdz dostepnosc produktu."""
    assert product.is_available() is True


def test_is_not_available_when_empty():
    """Produkt z quantity=0 nie jest dostepny."""
    empty = Product("Ghost", 10.0, 0)
    assert empty.is_available() is False


def test_total_value(product):
    """Sprawdz wartosc calkowita."""
    assert product.total_value() == pytest.approx(2999.99 * 10)


def test_total_value_empty():
    """total_value dla pustego stanu == 0."""
    p = Product("Nic", 50.0, 0)
    assert p.total_value() == 0.0


# --- Testy z parametryzacja ---

@pytest.mark.parametrize("amount, expected_quantity", [
    (5,   15),    # dodanie 5 do poczatkowych 10 = 15
    (0,   10),    # dodanie 0 = brak zmiany
    (100, 110),   # duze dodanie
    (1,   11),    # dodanie 1
])
def test_add_stock_parametrized(product, amount, expected_quantity):
    """Testuje add_stock z roznymi wartosciami."""
    product.add_stock(amount)
    assert product.quantity == expected_quantity


@pytest.mark.parametrize("amount, expected_quantity", [
    (3, 7),
    (0, 10),
    (10, 0),
])
def test_remove_stock_parametrized(product, amount, expected_quantity):
    """Testuje remove_stock z roznymi wartosciami."""
    product.remove_stock(amount)
    assert product.quantity == expected_quantity


# --- Testy bledow ---

def test_remove_stock_too_much_raises(product):
    """Sprawdz, czy proba usuniecia za duzej ilosci rzuca ValueError."""
    with pytest.raises(ValueError):
        product.remove_stock(100)


def test_add_stock_negative_raises(product):
    """Sprawdz, czy ujemna wartosc w add_stock rzuca ValueError."""
    with pytest.raises(ValueError):
        product.add_stock(-1)


def test_remove_stock_negative_raises(product):
    """Ujemna wartosc w remove_stock rzuca ValueError."""
    with pytest.raises(ValueError):
        product.remove_stock(-5)


def test_negative_price_raises():
    """Ujemna cena w konstruktorze rzuca ValueError."""
    with pytest.raises(ValueError):
        Product("Zly", -1.0, 5)


def test_negative_quantity_raises():
    """Ujemna ilosc w konstruktorze rzuca ValueError."""
    with pytest.raises(ValueError):
        Product("Zly", 10.0, -3)


# --- Testy apply_discount (zadanie dodatkowe) ---

@pytest.mark.parametrize("percent, expected_price", [
    (0,   100.0),
    (50,   50.0),
    (100,   0.0),
    (25,   75.0),
    (10,   90.0),
])
def test_apply_discount_parametrized(percent, expected_price):
    """Testuje apply_discount z roznymi procentami rabatu."""
    p = Product("Test", 100.0, 1)
    p.apply_discount(percent)
    assert p.price == pytest.approx(expected_price)


def test_apply_discount_negative_raises(product):
    """Ujemny procent rzuca ValueError."""
    with pytest.raises(ValueError):
        product.apply_discount(-1)


def test_apply_discount_over_100_raises(product):
    """Procent > 100 rzuca ValueError."""
    with pytest.raises(ValueError):
        product.apply_discount(101)
