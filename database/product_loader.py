def load_products(connection, products):
    with connection.cursor() as cursor:
        for product in products:
            cursor.execute(
                                """
                INSERT INTO products
                    (supplier, source_id, name, category, price, currency, stock)
                VALUES
                    (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (supplier, source_id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    category = EXCLUDED.category,
                    price = EXCLUDED.price,
                    currency = EXCLUDED.currency,
                    stock = EXCLUDED.stock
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