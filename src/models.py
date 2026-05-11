class Product:
    def __init__(self,name, id, price):
        self.name = name
        self.id = id
        self.price = price
    def display_info(self):
        return f'Name {self.name}, ID {self.id}, Price {self.price}'
    def apply_discount(self,precent):
        pass

class Electronics(Product):
    def __init__(self, name, id, price):
        super.__init__(name,id, price)
    def apply_discount(self,precent = 10):
        x = self.price/100
        n = x * precent
        return self.price - n
    
class Clothing(Product):
    def __init__(self, name, id, price):
        super.__init__(name, id, price)
    def apply_discount(self,precent = 20):
        x = self.price/100
        n = x * precent
        return self.price - n