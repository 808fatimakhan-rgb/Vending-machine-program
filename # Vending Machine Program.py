# Vending Machine Program 
# Beginner-friendly with multi-item cart, stock control, and smart suggestions

# Items in the vending machine 
items = {
    "D1": {"name": "Coffee", "price": 5.00, "category": "Hot Drinks", "stock": 3},
    "D2": {"name": "Tea", "price": 4.00, "category": "Hot Drinks", "stock": 4},
    "D3": {"name": "Cola", "price": 3.00, "category": "Cold Drinks", "stock": 5},
    "D4": {"name": "Water", "price": 2.00, "category": "Cold Drinks", "stock": 2},

    "S1": {"name": "Chips", "price": 4.00, "category": "Snacks", "stock": 3},
    "S2": {"name": "Biscuits", "price": 3.00, "category": "Snacks", "stock": 2},
    "S3": {"name": "Chocolate", "price": 3.50, "category": "Sweets", "stock": 4},
    "S4": {"name": "Candy", "price": 2.50, "category": "Sweets", "stock": 1}
}

# Simple intelligence system for suggestions
suggestions = {
    "Coffee": "Biscuits",
    "Tea": "Biscuits",
    "Cola": "Chips",
    "Water": "Candy",
    "Chocolate": "Cola",
    "Chips": "Cola"
}

# Display menu
def display_menu():
    print("\n--- VENDING MACHINE MENU ---")
    for code, item in items.items():
        print(f"{code} - {item['name']} (AED {item['price']}) | Stock: {item['stock']}")

# Get suggested item object
def get_suggested_item(item_name):
    if item_name in suggestions:
        suggested_name = suggestions[item_name]
        for item in items.values():
            if item["name"] == suggested_name:
                return item
    return None

# Calculate total price
def calculate_total(cart):
    total = 0
    for item in cart:
        total += item["price"]
    return round(total, 2)

# Handle payment
def process_payment(total_price):
    while True:
        try:
            money = float(input(f"\nTotal: AED {total_price}\nInsert money (AED): "))
            if money < total_price:
                print("Not enough money. Please insert more.")
            else:
                return round(money - total_price, 2)
        except ValueError:
            print("Invalid input. Please enter a number.")

# Dispense items
def dispense_items(cart):
    print("\n--- DISPENSING ITEMS ---")
    for item in cart:
        item["stock"] -= 1
        print(f"Dispensing: {item['name']}")
    print("Thank you for your purchase!")

# Main program
print("🇦🇪 Welcome to the UAE Vending Machine!")

running = True

while running:
    cart = []

    display_menu()

    while True:
        code = input("\nEnter item code: ").upper()

        if code in items:
            selected_item = items[code]

            # Count how many times this item is already in cart
            count_in_cart = cart.count(selected_item)

            if selected_item["stock"] > count_in_cart:
                cart.append(selected_item)
                print(f"\n{selected_item['name']} added to your cart.")

                # Suggest another item
                suggested_item = get_suggested_item(selected_item["name"])
                if suggested_item:
                    suggested_count = cart.count(suggested_item)

                    if suggested_item["stock"] > suggested_count:
                        print(f"\nSuggestion: You may also like {suggested_item['name']} (AED {suggested_item['price']})")
                        add_suggested = input("Would you like to add the suggested item? (y/n): ").lower()

                        if add_suggested == "y":
                            cart.append(suggested_item)
                            print(f"{suggested_item['name']} added to your cart.")
                    else:
                        print(f"\nSuggestion: {suggested_item['name']} is currently out of stock.")

                # Ask if user wants anything else
                more = input("\nWould you like to add another item? (y/n): ").lower()
                if more != "y":
                    break
                else:
                    display_menu()

            else:
                print(f"Sorry, {selected_item['name']} is out of stock.")

        else:
            print("Invalid code. Please try again.")

    # Checkout
    if len(cart) == 0:
        print("\nNo items selected.")
    else:
        total = calculate_total(cart)
        change = process_payment(total)
        dispense_items(cart)
        print(f"Your change: AED {change}")

    # Another transaction?
    again = input("\nWould you like to make another purchase? (y/n): ").lower()
    if again != "y":
        print("Thank you for using the vending machine. Goodbye!")
        running = False
