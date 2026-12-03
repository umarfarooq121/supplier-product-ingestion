from validators.duplicate_checker import find_duplicates

def test_second_copy_of_a_product_is_a_duplicate():
    products = [
        {"supplier": "supplier_a", "source_id": "A-001", "name": "First copy"},
        {"supplier": "supplier_a", "source_id": "A-002", "name": "Other product"},
        {"supplier": "supplier_a", "source_id": "A-001", "name": "Second copy"},
    ]

    unique_products, duplicate_products = find_duplicates(products)

    assert len(unique_products) == 2
    assert len(duplicate_products) == 1
    assert duplicate_products[0]["name"] == "Second copy"


def test_same_source_id_from_different_suppliers_is_not_a_duplicate():
    products = [
        {"supplier": "supplier_a", "source_id": "001", "name": "From A"},
        {"supplier": "supplier_b", "source_id": "001", "name": "From B"},
    ]

    unique_products, duplicate_products = find_duplicates(products)

    assert len(unique_products) == 2
    assert duplicate_products == []