
import logging
import traceback
import json
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Read orders from a JSON file
def load_orders(file_path):
    """Read orders from a JSON file."""

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            orders = json.load(file)

        if not isinstance(orders, list):
            raise ValueError("JSON data must contain a list of orders")

        logging.info(
            "Successfully loaded orders from %s",
            file_path
        )

        return orders

    except FileNotFoundError:
        logging.error("File not found: %s", file_path)
        raise

    except json.JSONDecodeError:
        logging.error("Invalid JSON format in file: %s", file_path)
        raise

    except ValueError as error:
        logging.error("Invalid data structure: %s", error)
        raise


def validate_order(order):
    """Validate one order and return its result and rejection reason."""

    if not isinstance(order, dict):
        return False, "Invalid record type"

    if not order.get("order_id"):
        return False, "Missing order ID"

    if not order.get("customer_id"):
        return False, "Missing customer ID"

    amount = order.get("amount")

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        return False, "Amount must be numeric"

    if amount <= 0:
        return False, "Amount must be greater than zero"

    return True, None


def extract_orders():
    """Extract orders from the JSON source file."""

    data_file = Path(__file__).parent / "data" / "orders.json"

    orders = load_orders(data_file)

    logging.info(
        "Order extraction completed. Records loaded: %s",
        len(orders)
    )

    return orders


def validate_orders(orders):
    """Validate a batch and separate valid and rejected orders."""

    valid_orders = []
    rejected_orders = []

    logging.info(
        "Starting batch validation. Total orders: %s",
        len(orders)
    )

    for order in orders:

        try:
            is_valid, reason = validate_order(order)

        except Exception as error:
            logging.error(
                "Unexpected error while validating order: %s",
                error
            )
            logging.error(traceback.format_exc())
            continue

        if is_valid:
            valid_orders.append(order)

            logging.info(
                "Order %s passed validation",
                order.get("order_id")
            )

        else:
            rejected_orders.append({
                "order": order,
                "reason": reason
            })

            logging.warning(
                "Order %s rejected: %s",
                order.get("order_id"),
                reason
            )

    logging.info("Batch validation completed")

    return valid_orders, rejected_orders


# NEW: Reusable processing function
def process_orders():
    """Extract and validate orders."""

    orders = extract_orders()

    valid_orders, rejected_orders = validate_orders(orders)

    logging.info(
        "Processing completed. Valid: %s, Rejected: %s",
        len(valid_orders),
        len(rejected_orders)
    )

    return orders, valid_orders, rejected_orders


def main():

    # Process the batch using the reusable function
    orders, valid_orders, rejected_orders = process_orders()

    # Display valid and rejected records
    print("\nValid Orders:", valid_orders)
    print("\nRejected Orders:", rejected_orders)

    # Batch statistics
    print("\nTotal Orders:", len(orders))
    print("Valid Count:", len(valid_orders))
    print("Rejected Count:", len(rejected_orders))

    # Calculate rejection percentage safely
    if len(orders) > 0:
        rejection_percentage = (
            len(rejected_orders) / len(orders)
        ) * 100
    else:
        rejection_percentage = 0

    print("Rejection Percentage:", rejection_percentage, "%")

    # Calculate revenue from valid orders only
    total_revenue = sum(
        order["amount"] for order in valid_orders
    )

    print("Total Valid Revenue:", total_revenue)

    # Display individual rejection reasons
    print("\nRejection Details:")

    for rejected in rejected_orders:
        print(
            "Order:",
            rejected["order"],
            "| Reason:",
            rejected["reason"]
        )

    # Rejection summary grouped by reason
    print("\nRejection Summary:")

    rejection_summary = {}

    for rejected in rejected_orders:
        reason = rejected["reason"]

        if reason in rejection_summary:
            rejection_summary[reason] += 1
        else:
            rejection_summary[reason] = 1

    for reason, count in rejection_summary.items():
        print(reason, ":", count)


if __name__ == "__main__":
    main()