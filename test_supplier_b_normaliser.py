from decimal import Decimal

from normalisers.supplier_b_normaliser import normalise_supplier_b


def test_supplier_b_product_is_normalised():
    raw_product = {
        "product_code": "B-001",
        "name": "Wireless Mouse",
        "product_category": "Accessories",
        "unit_price": 18.50,
        "currency_code": "USD",
        "quantity_available": 35,
    }

    product = normalise_supplier_b(raw_product)

    assert product["supplier"] == "supplier_b"
    assert product["source_id"] == "B-001"
    assert product["name"] == "Wireless Mouse"
    assert product["category"] == "Accessories"
    assert product["price"] == Decimal("18.50")
    assert product["currency"] == "USD"
    assert product["stock"] == 35