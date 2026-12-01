def find_duplicates(products):
    seen = set()
    unique_products = []
    duplicate_products = []

    for product in products:
        key = (product["supplier"], product["source_id"])

        if key in seen:
            duplicate_products.append(product)
        else:
            seen.add(key)
            unique_products.append(product)
            
    return unique_products, duplicate_products