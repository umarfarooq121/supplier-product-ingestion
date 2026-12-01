def load_products(connection, products):
    with connection.cursor() as cursor:
        for product in products:
            cursor.execute(
                """
                SELECT price
                FROM products
                WHERE supplier = %s AND source_id = %s
                """,
                (product["supplier"], product["source_id"]),
            )
            existing_row = cursor.fetchone()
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
                RETURNING id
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
            product_id = cursor.fetchone()[0]
            if existing_row is None or existing_row[0] != product["price"]:
                cursor.execute(
                    """
                    INSERT INTO price_history (product_id, price, currency)
                    VALUES (%s, %s, %s)
                    """,
                    (product_id, product["price"], product["currency"]),
                )

    connection.commit()