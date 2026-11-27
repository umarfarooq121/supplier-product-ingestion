from decimal import Decimal

from validators.product_validator import validate_product


product = {
    "name": "   ",
    "price": Decimal("19.99"),
    "stock": -1,
}

errors = validate_product(product)

print(errors)