from js import document

# Prices of the food
menu_prices = {
    "Cheeseburger": 200,
    "Fried Chicken": 180,
    "Pepperoni Pizza": 250,
    "BBQ Ribs": 300,
    "French Fries": 100,
    "Caesar Salad": 120,
    "Iced Tea": 60,
    "Soda": 50,
    "Milkshake": 120,
    "Apple Pie": 150
}

def create_order():
    # Get selected food
    items = document.querySelectorAll("input[name='item']:checked")
    total = 0
    order_list = []

    for item in items:
        choice = item.value
        order_list.append(choice)
        total += menu_prices[choice]

    # Get customer info
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value

    # Show the order in a simple box
    output = f"""
    <p><b>Order for:</b> {name}</p>
    <p><b>Address:</b> {address}</p>
    <p><b>Contact number:</b> {contact}</p>
    <p><b>Items:</b> {', '.join(order_list) if order_list else 'None'}</p>
    <p><b>Total:</b> ₱ {total:.2f}</p>
    """
    document.getElementById("output").innerHTML = output