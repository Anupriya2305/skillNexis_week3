class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total(self):
        return self.price * self.quantity


class Bill:

    def __init__(self):
        self.products = []
        self.tax_rate = 5

    def add_product(self, product):
        self.products.append(product)

    def generate_bill(self):

        subtotal = sum(
            product.get_total()
            for product in self.products
        )

        tax = subtotal * self.tax_rate / 100
        final_total = subtotal + tax

        print("\n========== FINAL BILL ==========")
        print("Product       Price    Qty    Total")
        print("--------------------------------")

        for product in self.products:
            print(
                f"{product.name:<13} "
                f"{product.price:<8.2f} "
                f"{product.quantity:<6} "
                f"{product.get_total():.2f}"
            )

        print("--------------------------------")
        print("Subtotal:", subtotal)
        print("Tax (5%):", tax)
        print("Final Amount:", final_total)
        print("================================")


# Main program
bill = Bill()

while True:
    print("\n--- BILLING SYSTEM ---")
    print("1. Add Product")
    print("2. Generate Bill")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        try:
            name = input("Enter product name: ")
            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))

            if price <= 0 or quantity <= 0:
                print("Price and quantity must be positive!")
                continue

            product = Product(name, price, quantity)
            bill.add_product(product)

            print("Product added successfully!")

        except ValueError:
            print("Please enter valid price and quantity!")

    elif choice == "2":
        if bill.products:
            bill.generate_bill()
        else:
            print("No products added!")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")