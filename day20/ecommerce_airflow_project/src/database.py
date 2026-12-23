
import logging
import psycopg2
import os
from psycopg2.extras import execute_values


logger = logging.getLogger(__name__)


# --------------------------------------------------
# 1. Database Connection
# --------------------------------------------------

def get_connection():

    try:
        connection = psycopg2.connect(
            host=os.environ.get("PGHOST", "localhost"),
            port=os.environ.get("PGPORT", "5432"),
            database=os.environ.get(
                "PGDATABASE",
                "ecommerce_airflow_db"
            ),
            user=os.environ.get("PGUSER", "postgres"),
            password=os.environ["PGPASSWORD"]
        )

        logger.info("PostgreSQL connection successful.")

        return connection

    except psycopg2.Error:
        logger.exception("PostgreSQL connection failed.")
        raise


# --------------------------------------------------
# 2. Load Valid Orders
# --------------------------------------------------

def load_orders(valid_orders):

    if not valid_orders:
        logger.info("No valid orders to load.")
        return 0

    insert_query = """
        INSERT INTO orders
            (order_id, customer_id, amount, status)
        VALUES %s
        ON CONFLICT (order_id)
        DO UPDATE SET
            customer_id = EXCLUDED.customer_id,
            amount = EXCLUDED.amount,
            status = EXCLUDED.status;
    """

    records = [
        (
            order["order_id"],
            order["customer_id"],
            order["amount"],
            order["status"]
        )
        for order in valid_orders
    ]

    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            execute_values(
                cursor,
                insert_query,
                records
            )

        connection.commit()

        logger.info(
            "Successfully loaded %s valid orders.",
            len(records)
        )

        return len(records)

    except psycopg2.Error:
        connection.rollback()
        logger.exception("Failed to load orders.")
        raise

    finally:
        connection.close()
        logger.info("Database connection closed.")


# --------------------------------------------------
# 3. Load Rejected Orders
# --------------------------------------------------

def load_rejected_orders(rejected_orders):

    if not rejected_orders:
        logger.info("No rejected orders to load.")
        return 0

    insert_query = """
     INSERT INTO rejected_orders
        (order_id, customer_id, amount, status, rejection_reason)
       VALUES %s
       ON CONFLICT (order_id)
       DO UPDATE SET
        customer_id = EXCLUDED.customer_id,
        amount = EXCLUDED.amount,
        status = EXCLUDED.status,
        rejection_reason = EXCLUDED.rejection_reason,
        rejected_at = CURRENT_TIMESTAMP;
"""

    records = [
        (
            rejected["order"].get("order_id"),
            rejected["order"].get("customer_id"),
            rejected["order"].get("amount"),
            rejected["order"].get("status"),
            rejected["reason"]
        )
        for rejected in rejected_orders
    ]

    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            execute_values(
                cursor,
                insert_query,
                records
            )

        connection.commit()

        logger.info(
            "Successfully loaded %s rejected orders.",
            len(records)
        )

        return len(records)

    except psycopg2.Error:
        connection.rollback()
        logger.exception("Failed to load rejected orders.")
        raise

    finally:
        connection.close()
        logger.info("Rejected-orders database connection closed.")



# --------------------------------------------------
# 4. Stage Processed Orders
# --------------------------------------------------

def stage_orders(valid_orders, rejected_orders):

    records = []

    for order in valid_orders:
        records.append((
            order["order_id"],
            order["customer_id"],
            order["amount"],
            order["status"],
            True,
            None
        ))

    for rejected in rejected_orders:
        order = rejected["order"]

        records.append((
            order.get("order_id"),
            order.get("customer_id"),
            order.get("amount"),
            order.get("status"),
            False,
            rejected["reason"]
        ))

    if not records:
        logger.info("No orders to stage.")
        return 0

    insert_query = """
        INSERT INTO order_pipeline_staging
            (order_id, customer_id, amount, status,
             is_valid, rejection_reason)
        VALUES %s
        ON CONFLICT (order_id)
        DO UPDATE SET
            customer_id = EXCLUDED.customer_id,
            amount = EXCLUDED.amount,
            status = EXCLUDED.status,
            is_valid = EXCLUDED.is_valid,
            rejection_reason = EXCLUDED.rejection_reason,
            processed_at = CURRENT_TIMESTAMP;
    """

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            execute_values(cursor, insert_query, records)

        connection.commit()

        logger.info("Successfully staged %s orders.", len(records))
        return len(records)

    except psycopg2.Error:
        connection.rollback()
        logger.exception("Failed to stage orders.")
        raise

    finally:
        connection.close()


# --------------------------------------------------
# 5. Retrieve Staged Orders
# --------------------------------------------------

def get_staged_orders(is_valid):

    query = """
        SELECT order_id, customer_id, amount, status, rejection_reason
        FROM order_pipeline_staging
        WHERE is_valid = %s
        ORDER BY order_id;
    """

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(query, (is_valid,))
            rows = cursor.fetchall()

        return rows

    except psycopg2.Error:
        logger.exception("Failed to retrieve staged orders.")
        raise

    finally:
        connection.close()
