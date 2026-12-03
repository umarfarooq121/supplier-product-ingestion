from parsers.supplier_a_parser import parse_supplier_a
from parsers.supplier_b_parser import parse_supplier_b

from normalisers.supplier_a_normaliser import normalise_supplier_a
from normalisers.supplier_b_normaliser import normalise_supplier_b

from validators.product_validator import validate_product
from writers.report_writer import write_rejected_report
from validators.duplicate_checker import find_duplicates

from database.connection import get_connection
from database.product_loader import load_products

import logging
from logs.logging_setup import setup_logging



def main():
    setup_logging()
    logging.info("Pipeline started")

    supplier_a_products = parse_supplier_a()
    supplier_b_products = parse_supplier_b()

    all_products = []

    for product in supplier_a_products:
        normalised_product = normalise_supplier_a(product)
        all_products.append(normalised_product)

    for product in supplier_b_products:
        normalised_product = normalise_supplier_b(product)
        all_products.append(normalised_product)

    print("Total products loaded:", len(all_products))

    accepted_products = []
    rejected_products = []

    for product in all_products:
        errors = validate_product(product)
        errors = validate_product(product)

        if errors:
            rejected_products.append({
                "product": product,
                "errors": errors,
            })
        else:
            accepted_products.append(product)

    accepted_products, duplicate_products = find_duplicates(accepted_products)

    for product in duplicate_products:
        rejected_products.append({
            "product": product,
            "errors": ["Duplicate product in feed"],
        })
            
    write_rejected_report(rejected_products, "reports/rejected_products.json")


    load_succeeded = False

    try:
        connection = get_connection()
        load_products(connection, accepted_products)
        connection.close()
        load_succeeded = True
        logging.info("Loaded %s products into PostgreSQL", len(accepted_products))
    except Exception:
        logging.exception("Database load failed")

    print("Accepted:", len(accepted_products))
    print("Rejected:", len(rejected_products))

    logging.info(
        "Pipeline finished: total=%s accepted=%s rejected=%s database_load=%s",
        len(all_products),
        len(accepted_products),
        len(rejected_products),
        "success" if load_succeeded else "FAILED",
    )

    for rejection in rejected_products:
        product = rejection["product"]

        print("Supplier:", product["supplier"])
        print("Product ID:", product["source_id"])
        print("Errors:", rejection["errors"])

        logging.warning(
            "Rejected product: supplier=%s source_id=%s errors=%s",
            product["supplier"],
            product["source_id"],
            rejection["errors"],
        )

    
if __name__ == "__main__":
    main()