import csv
from pathlib import Path


ORDERS_FILE = Path(__file__).with_name("orders.csv")
DEMO_CUSTOMER = "C001"


def lookup_status(order_number, customer_id, orders):
    order_number = order_number.strip().upper()
    if not order_number:
        return "Please enter an order number."

    for order in orders:
        if order["order_id"] == order_number and order["customer_id"] == customer_id:
            status = order["status"].strip()
            if status:
                return f"{order_number}: {status}."
            return "Your order is on file. Please contact support for a status update."

    return "No matching order on this account. Check the number or contact support."


def main():
    print(f"Order Status Helper | Demo customer {DEMO_CUSTOMER}")
    order_number = input("Enter an order number (for example, ORD-101): ")
    with ORDERS_FILE.open(encoding="utf-8", newline="") as order_file:
        print(lookup_status(order_number, DEMO_CUSTOMER, csv.DictReader(order_file)))


if __name__ == "__main__":
    main()
