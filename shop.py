# Constant (Tuple) with store info
STORE_INFO = ("Louai Store", 0.19)  # (name, tax rate)

# List to store products (List of Dictionaries)
products = []

# Functions
def add_product():
    try:
        name = input("Enter product name: ").strip()
        
        # Check for duplicates using Set
        if name in {p['name'] for p in products}:
            print("❌ Product already exists!")
            return
        
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))
        
        # Conditionals
        if quantity <= 0:
            print("❌ Cannot add a product with zero or negative quantity")
            return
        
        if price > 1000:
            print("💎 Luxury product!")
        
        products.append({"name": name, "price": price, "quantity": quantity})
        print("✅ Product added successfully!")
    except ValueError:
        print("⚠️ Please enter valid numbers for price and quantity.")

def calculate_total():
    subtotal = sum(p['price'] * p['quantity'] for p in products)
    tax = subtotal * STORE_INFO[1]
    total = subtotal + tax
    return subtotal, tax, total

def show_invoice():
    if not products:
        print("📭 No products in the invoice.")
        return
    
    print(f"\n🛒 Invoice - {STORE_INFO[0]}")
    print("-" * 30)
    for p in products:
        print(f"{p['name']} - {p['price']} x {p['quantity']} = {p['price'] * p['quantity']}")
    subtotal, tax, total = calculate_total()
    print("-" * 30)
    print(f"Subtotal: {subtotal}")
    print(f"Tax: {tax}")
    print(f"Total: {total}\n")

# Loop
while True:
    print("\n1. Add Product")
    print("2. Show Invoice")
    print("3. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        add_product()
    elif choice == "2":
        show_invoice()
    elif choice == "3":
        print("👋 Thank you for using the program.")
        break
    else:
        print("❌ Invalid option, please try again.")
