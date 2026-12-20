import json
import logging
from pathlib import Path
from .database import (
    load_orders,
    load_rejected_orders,
    stage_orders
)


# --------------------------------------------------
# 1. Logging Configuration
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# 2. Extract Orders
# --------------------------------------------------

def extract_orders():

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "orders.json"
    )

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            orders = json.load(file)

        if not isinstance(orders, list):
            raise ValueError("JSON data must contain a list of orders.")

        logger.info("Successfully extracted %s orders.", len(orders))

        return orders

    except FileNotFoundError:
        logger.error("Orders JSON file was not found: %s", file_path)
        raise

    except json.JSONDecodeError:
        logger.error("Invalid JSON format in orders file.")
        raise


# --------------------------------------------------
# 3. Validate Individual Order
# --------------------------------------------------

def validate_order(order):

    if not isinstance(order, dict):
        return False, "Order must be a dictionary."

    if order.get("order_id") is None:
        return False, "Missing order ID."

    customer_id = order.get("customer_id")

    if customer_id is None:
        return False, "Missing customer ID."

    if isinstance(customer_id, bool) or not isinstance(customer_id, int):
        return False, "Customer ID must be an integer."

    amount = order.get("amount")

    if (
        isinstance(amount, bool)
        or not isinstance(amount, (int, float))
    ):
        return False, "Amount must be numeric."

    if amount <= 0:
        return False, "Amount must be greater than zero."

    status = order.get("status")

    if not isinstance(status, str) or not status.strip():
        return False, "Missing or invalid order status."

    return True, None


# --------------------------------------------------
# 4. Validate All Orders
# --------------------------------------------------

def validate_orders(orders):

    valid_orders = []
    rejected_orders = []

    for order in orders:

        is_valid, reason = validate_order(order)

        if is_valid:
            valid_orders.append(order)

        else:
            rejected_orders.append({
                "order": order,
                "reason": reason
            })

    logger.info("Valid orders: %s", len(valid_orders))
    logger.info("Rejected orders: %s", len(rejected_orders))

    return valid_orders, rejected_orders


# --------------------------------------------------
# 5. Process Orders
# --------------------------------------------------

def process_orders():

    logger.info("Starting e-commerce order processing.")

    orders = extract_orders()

    valid_orders, rejected_orders = validate_orders(orders)
    staged_count = stage_orders(valid_orders, rejected_orders)
    logger.info("Orders staged: %s", staged_count)

    total_orders = len(orders)
    valid_count = len(valid_orders)
    rejected_count = len(rejected_orders)

    valid_revenue = sum(
        order["amount"] for order in valid_orders
    )

    rejection_percentage = (
        rejected_count / total_orders * 100
        if total_orders > 0
        else 0
    )

    result = {
        "total_orders": total_orders,
        "valid_orders": valid_orders,
        "rejected_orders": rejected_orders,
        "valid_count": valid_count,
        "rejected_count": rejected_count,
        "valid_revenue": valid_revenue,
        "staged_count": staged_count,
        "rejection_percentage": round(rejection_percentage, 2)
    }

    logger.info("Order processing completed.")
    logger.info("Total orders: %s", total_orders)
    logger.info("Valid revenue: %s", valid_revenue)
    logger.info("Rejection percentage: %s%%", rejection_percentage)

    return result


# --------------------------------------------------
# 6. Complete Pipeline Integration
# --------------------------------------------------

def run_complete_pipeline():

    logger.info("Starting complete e-commerce pipeline.")

    result = process_orders()

    loaded_count = load_orders(result["valid_orders"])

    rejected_loaded_count = load_rejected_orders(
        result["rejected_orders"]
    )

    result["loaded_count"] = loaded_count
    result["rejected_loaded_count"] = rejected_loaded_count

    logger.info("Valid orders loaded: %s", loaded_count)
    logger.info("Rejected orders loaded: %s", rejected_loaded_count)

    logger.info("Complete pipeline finished successfully.")

    return result


# --------------------------------------------------
# 7. Main Function
# --------------------------------------------------

def main():

    result = run_complete_pipeline()

    print("\n========== PIPELINE SUMMARY ==========")

    print("Total Orders:", result["total_orders"])
    print("Valid Orders:", result["valid_count"])
    print("Rejected Orders:", result["rejected_count"])
    print("Loaded Orders:", result["loaded_count"])
    print("Valid Revenue:", result["valid_revenue"])
    print("Rejected Orders Stored:", result["rejected_loaded_count"])
    print("Rejection Percentage:", result["rejection_percentage"], "%")

    print("\nRejected Order Details:")

    for rejected in result["rejected_orders"]:
        print(
            "Order ID:",
            rejected["order"].get("order_id"),
            "| Reason:",
            rejected["reason"]
        )


if __name__ == "__main__":
    main()
