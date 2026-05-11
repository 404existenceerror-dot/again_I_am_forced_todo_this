class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = []

    def add_to_cart(self, product):
        self.cart.append(product)

    def remove_from_cart(self, product):
        if product in self.cart:
            self.cart.remove(product)

    def checkout(self):
        total = 0
        for product in self.cart:
            product.apply_discount()
            total += product.price
        return total