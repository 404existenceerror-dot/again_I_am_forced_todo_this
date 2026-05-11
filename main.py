from src.models.electronics import Electronics
from src.models.clothing import Clothing
from src.user.customer import Customer
from src.services.shop import Shop

def main():
    shop = Shop()
    phone = Electronics("Smartphone", 1, 1000)
    shirt = Clothing("T-Shirt", 2, 50)
    shop.add_product(phone)
    shop.add_product(shirt)
    print(shop.display_products())

    
    customer = Customer("Viktoria")
    customer.add_to_cart(phone)
    customer.add_to_cart(shirt)

    print("Checkout total:", customer.checkout())

if __name__ == "__main__":
    main()
