products = [
    {"name": "Laptop", "price": 55000, "quantity": 5},
    {"name": "Mouse", "price": 500, "quantity": 20},
    {"name": "Keyboard", "price": 1200, "quantity": 10},
    {"name": "Monitor", "price": 12000, "quantity": 3},
    {"name": "Headphones", "price": 2500, "quantity": 8}
]


# Calculate total value of each product
product_values = list(map(
    lambda product: {
        "name": product["name"],
        "total_value": product["price"] * product["quantity"]
    },
    products
))

# Find products worth more than ₹10,000
high_value_products = list(filter(
    lambda product: product["total_value"] > 10000,
    product_values
))

# Calculate total inventory value
total_inventory_value = sum(
    product["total_value"] for product in product_values
)

print("Product Inventory Report")
print("-" * 30)

for product in product_values:
    print(f'{product["name"]}: ₹{product["total_value"]}')

print("\nHigh-Value Products:")
for product in high_value_products:
    print(f'{product["name"]}: ₹{product["total_value"]}')

print(f"\nTotal Inventory Value: ₹{total_inventory_value}")