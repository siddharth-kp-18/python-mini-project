def add_item(item, cart=[]):
    cart.append(item)
    return cart

print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))

def create_cart(owner, discount=0):
    return {"owner": owner, "items": [], "discount": discount}

def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({"name": name, "price": price, "qty": qty})

def update_price(price_tuple, new_price):
    try:
        price_tuple[0] = new_price
    except TypeError as e:
        print("Error:", e)

def calculate_total(cart):
    total = 0
    for item in cart["items"]:
        total += item["price"] * item["qty"]

    total = total - (total * cart["discount"] / 100)
    return total

cart1 = create_cart("Alice", 10)
cart2 = create_cart("Bob", 5)

add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 1000, 2)

add_to_cart(cart2, "Phone", 20000, 1)
add_to_cart(cart2, "Charger", 500, 1)

print("\nCart 1:", cart1)
print("Total Cart 1:", calculate_total(cart1))

print("\nCart 2:", cart2)
print("Total Cart 2:", calculate_total(cart2))

price_data = (1000, "Laptop")
update_price(price_data, 1200)