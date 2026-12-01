from decimal import Decimal

from normalisers.supplier_a_normaliser import normalise_supplier_a


def test_supplier_a_product_is_normalised():
    raw_product = {
        "sku": "A-001",
        "product_name": "Wireless Mouse",
        "category": "Accessories",
        "price": "19.99",
        "currency": "USD",
        "stock": "50",
    }

    product = normalise_supplier_a(raw_product)

    assert product["supplier"] == "supplier_a"
    assert product["source_id"] == "A-001"
    assert product["name"] == "Wireless Mouse"
    assert product["category"] == "Accessories"
    assert product["price"] == Decimal("19.99")
    assert product["currency"] == "USD"
    assert product["stock"] == 50