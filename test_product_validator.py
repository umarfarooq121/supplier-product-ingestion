from decimal import Decimal

from validators.product_validator import validate_product


def test_blank_name_and_negative_stock_are_rejected():
    product = {
        "name": "   ",
        "price": Decimal("19.99"),
        "stock": -1,
    }

    errors = validate_product(product)

    assert "Missing or invalid product name" in errors
    assert "Stock cannot be negative" in errors


def test_valid_product_has_no_errors():
    product = {
        "name": "Wireless Mouse",
        "price": Decimal("19.99"),
        "stock": 50,
    }

    errors = validate_product(product)

    assert errors == []


def test_negative_price_is_rejected():
    product = {
        "name": "Wireless Mouse",
        "price": Decimal("-5.00"),
        "stock": 10,
    }

    errors = validate_product(product)

    assert "Price cannot be negative" in errors