class Number:
    def _init_(self, x):
        self.x = x

    def add(self, y):
        self.x += y
        return self

    def subtract(self, y):
        self.x -= y
        return self

    def result(self):
        return self.x
# obj = Number()
# print(obj.add(5).subtract(3).result())
class ShoppingCart:
    def __init__(self):
        self.cart = {} 

    def add_product(self, product, price, quantity=1):
        """
        Add a product to the cart or update its quantity if it already exists.
        """
        if product in self.cart:
            self.cart[product]['quantity'] += quantity
        else:
            self.cart[product] = {'price': price, 'quantity': quantity}
        print(f"Added {quantity} x {product}(s) to the cart.")

    def remove_product(self, product, quantity=1):
        """
        Remove a product from the cart or reduce its quantity.
        """
        if product in self.cart:
            if self.cart[product]['quantity'] > quantity:
                self.cart[product]['quantity'] -= quantity
                print(f"Removed {quantity} x {product}(s) from the cart.")
            else:
                del self.cart[product]
                print(f"Removed all {product}(s) from the cart.")
        else:
            print(f"{product} not found in the cart.")

    def view_cart(self):
        """
        Display the contents of the cart.
        """
        if not self.cart:
            print("Your cart is empty.")
        else:
            print("Your shopping cart:")
            for product, details in self.cart.items():
                print(f"{product}: {details['quantity']} x ${details['price']} = ${details['quantity'] * details['price']}")

    def calculate_total(self):
        """
        Calculate and return the total cost of items in the cart.
        """
        total = sum(details['price'] * details['quantity'] for details in self.cart.values())
        return total


cart = ShoppingCart()

cart.add_product("Apple", 1.50, 3)
cart.add_product("Banana", 0.75, 5)
cart.add_product("Orange", 1.00, 2)


cart.view_cart()


cart.remove_product("Banana", 2)


cart.view_cart()


total_cost = cart.calculate_total()
print(f"Total cost of items in the cart: ${total_cost:.2f}")