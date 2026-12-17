from data import products


def sort_by_price(products) -> list:
    return sorted(products, key=lambda product: product['price'])


def get_top_rated(products, n=3) -> list:
    return sorted(products, key=lambda product: product['rating'], reverse=True)[:n]


def get_in_stock(products) -> list:
    return list(filter(lambda product: product['stock'] > 0, products))


def get_by_category(products, category) -> list:
    return list(filter(lambda product: product['category'] == category, products))


def get_products_name(products) -> list:
    return list(map(lambda product: product['name'], products))


def discounted(products, percent):
    return list(map(
        lambda product: (
            product["name"],
            product["price"] * (100 - percent) // 100
        ),
        products
    ))


def get_most_expensive(products):
    return max(products, key=lambda product: product['price'])


def get_most_cheaper(products):
    return min(products, key=lambda product: product['price'])


def stock_value(products):
    return sum(
        product["price"] * product["stock"]
        for product in products
    )


def price_label() -> list:
    price_label = lambda price: "cheap" if price < 30000 else "expensive"
    return list(map(
        lambda product: (product["name"], price_label(product["price"])),
        products
    ))

def low_stock(products, limit=10):
    return list(filter(
        lambda product: 0 < product["stock"] < limit,
        products
    ))

def sort_by_category_then_price(products):
    return sorted(
        products,
        key=lambda product: (
            product["category"],
            product["price"]
        )
    )