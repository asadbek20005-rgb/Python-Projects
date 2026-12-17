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

