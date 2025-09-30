from pyscript import display

# Restaurant Order System (Python Data Types)

# String
shop_name = "Kyler's Hobby Shop"
owner_name = "Kyler the Boss"

# Integer
year_since = 2025

# Float
tax_rate = 0.08

# Boolean
has_delivery = True
is_dine_in = True
is_takeaway = False

# List
product_names = [
    "Pokemon EX Box",
    "Jordan 11s",
    "Pokemon elite trainer box",
    "Pokemon booster box"
]

shoes = [
    "Jordan 1s",
    "Jordan 3s",
    "Jordan 4s",
    "Jordan 5s",
    "Jordan 6s",
    "Jordan 7s",
    "Jordan 8s",
    "Jordan 9s"
]

# Tuple
business_hours = (
    "Monday - Friday: 10am - 8pm",
    "Saturday: 10am - 6pm",
    "Sunday: Closed"
)

# Dictionary
menu = {
    "Pokemon EX Box": 120.00,
    "Jordan 11s": 250.00,
    "Pokemon elite trainer box": 60.00,
    "Pokemon booster box": 90.00,
    "Jordan 1s": 180.00,
    "Jordan 3s": 190.00
}

# Set
common_items = {"Pokemon cards", "Jordan shoes", "Funko Pops", "Sports cards"}

# Display Shop Information
display(shop_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display("Price List", target="heading1")

# Display Menu Items
display(product_names[0], target="prod1")
display(f"₱{menu['Pokemon EX Box']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"₱{menu['Jordan 11s']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"₱{menu['Pokemon elite trainer box']:.2f}", target="price3")

display(shoes[0], target="prod4")
display(f"₱{menu['Jordan 1s']:.2f}", target="price4")

display(shoes[1], target="prod5")
display(f"₱{menu['Jordan 3s']:.2f}", target="price5")

# Display Additional Information
display(
    f"Open: {business_hours[0]} | {business_hours[1]} | {business_hours[2]}",
    target="openingHours"
)

# Display Order Type
if is_dine_in:
    display("Dine-in Available", target="orderType")
elif is_takeaway:
    display("Takeaway Available", target="orderType")
elif has_delivery:
    display("Delivery Available", target="orderType")
else:
    display("Order Type Unavailable", target="orderType")
