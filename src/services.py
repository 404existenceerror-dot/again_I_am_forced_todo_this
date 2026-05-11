class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)

    def search_product(self, keyword):
        return [p for p in self.products if keyword in p.name or keyword == str(p.product_id)]

    def display_products(self):
        for product in self.products:
            product.display_info()

    def __len__(self):
        return len(self.products)

    def __str__(self):
        return f"Shop with {len(self.products)} products"























        
        
        