
import csv

def check_inventory(filename):
    """Find products that need to be reordered."""

    try:
        with open(filename, mode="r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required_columns = {
                "product_id",
                "category",
                "stock_level",
                "reorder_threshold"
            }

            if not required_columns.issubset(reader.fieldnames or []):
                print("Error: CSV file is missing required columns.")
                return

            reorder_items = []

            for row_number, row in enumerate(reader, start=2):
                try:
                    stock = int(row["stock_level"].strip())
                    threshold = int(row["reorder_threshold"].strip())

                    if stock < threshold:
                        reorder_items.append(row)

                except (ValueError, AttributeError):
                    print(f"Warning: Invalid stock data on row {row_number}.")

            print("\n===== INVENTORY REORDER REPORT =====")

            if reorder_items:
                print("\nProducts that need reordering:\n")

                for item in reorder_items:
                    print(
                        f"Product ID: {item['product_id']}, "
                        f"Category: {item['category']}"
                    )

                print(f"\nTotal products requiring reorder: {len(reorder_items)}")
            else:
                print("\nAll products have sufficient stock.")

    except FileNotFoundError:
        print(f"Error: Could not find {filename}.")
    except OSError as error:
        print(f"Error reading file: {error}")


if __name__ == "__main__":
    check_inventory("inventory_data.csv")
