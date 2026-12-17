from os import name

from analytics import (sort_by_price,get_top_rated,get_in_stock,get_by_category,
                       discounted, get_most_expensive, get_most_cheaper,stock_value,
                       price_label, low_stock, sort_by_category_then_price)
from data import products

def show_names(products):
    return [product["name"] for product in products]
def show_in_stock(products) -> list:
    return list(map(lambda product: product["name"], products))
def show_products_name(products) -> list:
    return list(map(lambda product: product["name"], products))
print("=== TezBozor report ===")
print("1. By price:", show_names(sort_by_price(products)))
print("2. Top 3 rated:", show_names(get_top_rated(products)))
print("3. In stock:", show_in_stock(get_in_stock(products)))
print("4. Drinks:", show_products_name(get_by_category(products, "drinks")))
print("5. 10% discount:", discounted(get_by_category(products, 'dairy'), 10))
print("6. Most expensive:", get_most_expensive(products)["name"],
      "| Cheapest:", get_most_cheaper(products)["name"])
print("7. Stock value:", stock_value(products), "UZS")
print("8. Labels:", price_label()[:4])
print("9. Low stock:", show_names(low_stock(products)))
print("10. Category, then price:", show_names(sort_by_category_then_price(products)))