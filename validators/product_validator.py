from decimal import Decimal


def validate_product(product):
    errors = []

    name = product.get("name")
    price = product.get("price")
    stock = product.get("stock")

    if not isinstance(name, str) or not name.strip():
        errors.append("Missing or invalid product name")

    if not isinstance(price, Decimal):
        errors.append("Price must be a Decimal")
    elif not price.is_finite():
        errors.append("Price must be finite")
    elif price < 0:
        errors.append("Price cannot be negative")

    if type(stock) is not int:
        errors.append("Stock must be an integer")
    elif stock < 0:
        errors.append("Stock cannot be negative")

    return errors