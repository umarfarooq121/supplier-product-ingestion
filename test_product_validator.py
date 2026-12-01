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