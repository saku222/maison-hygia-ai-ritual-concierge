import json
from pathlib import Path


def load_products():
    product_file = Path("data/products.json")

    with open(product_file, "r", encoding="utf-8") as file:
        products = json.load(file)

    return products


if __name__ == "__main__":
    products = load_products()

    print(f"Loaded {len(products)} products.\n")

    for product in products:
        print(
            f"{product['id']} | "
            f"{product['name']} | "
            f"${product['price']}"
        )