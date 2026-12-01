def load_products(connection, products):
    with connection.cursor() as cursor:
        for product in products:
            cursor.execute(
                """
                INSERT INTO products
                    (supplier, source_id, name, category, price, currency, stock)
                VALUES
                    (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    product["supplier"],
                    product["source_id"],
                    product["name"],
                    product["category"],
                    product["price"],
                    product["currency"],
                    product["stock"],
                ),
            )

    connection.commit()