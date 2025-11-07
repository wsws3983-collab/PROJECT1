class Product:
    
    def __init__(self, product_id, name, price, quantity):
        
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_summary(self):
       
        return f"ID: {self.id}, Name: {self.name}, Price: ${self.price:.2f}, Quantity: {self.quantity}"

    def update_price(self, new_price):
       
        if new_price > 0:
            self.price = new_price
            print(f"Updated price for {self.name} to ${self.price:.2f}.")
        else:
            print("Error: Price must be positive.")

    def update_name(self, new_name):
       
        self.name = new_name
        print(f"Updated name for product ID {self.id} to {self.name}.")
class Inventory:
    
    def __init__(self):
        
        self.products = {} 

    def add_product(self, product):
       
        if product.id not in self.products:
            self.products[product.id] = product
            print(f"Product '{product.name}' added successfully.")
        else:
            print(f"Error: Product with ID {product.id} already exists.")

    def update_stock(self, product_id, new_quantity):
       
        if product_id in self.products:
            self.products[product_id].quantity = new_quantity
            print(f"Stock for product ID {product_id} updated to {new_quantity}.")
        else:
            print(f"Error: Product with ID {product_id} not found.")

    def find_product_by_id(self, product_id):
        
        return self.products.get(product_id)

    def list_all_products(self):
       
        if not self.products:
            print("Inventory is currently empty.")
            return

        print("Current Inventory")
        for product in self.products.values():
            print(product.get_summary())
      
class Electronics(Product):
    
    def __init__(self, product_id, name, price, quantity, warranty_period):
       
        super().__init__(product_id, name, price, quantity)
        self.warranty_period = warranty_period

    def get_summary(self):
       
        base_summary = super().get_summary()
        return f"{base_summary}, Warranty: {self.warranty_period} months"


class Clothing(Product):
    
    def __init__(self, product_id, name, price, quantity, size, color):
        super().__init__(product_id, name, price, quantity)
        self.size = size  
        self.color = color 

    def get_summary(self):
        
        base_summary = super().get_summary()
        return f"{base_summary}, Size: {self.size}, Color: {self.color}"
    def main_menu():
    
     inventory = Inventory() 

    while True:
        print("\n--- GadgetGrove Inventory Menu ---")
        print("1. Add a New Product")
        print("2. Update Stock for a Product")
        print("3. Look Up Product Details")
        print("4. List All Products")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            
            prod_type = input("Enter product type (standard, electronics, clothing): ").lower()
            try:
                p_id = int(input("Enter product ID: "))
                name = input("Enter product name: ")
                price = float(input("Enter price: "))
                quantity = int(input("Enter quantity: "))

                if prod_type == 'standard':
                    new_prod = Product(p_id, name, price, quantity)
                elif prod_type == 'electronics':
                    warranty = int(input("Enter warranty period (months): "))
                    new_prod = Electronics(p_id, name, price, quantity, warranty)
                elif prod_type == 'clothing':
                    size = input("Enter size: ")
                    color = input("Enter color: ")
                    new_prod = Clothing(p_id, name, price, quantity, size, color)
                else:
                    print("Invalid product type. Please try again.")
                    continue

                inventory.add_product(new_prod)

            except ValueError:
                print("Invalid input. Please enter correct values for ID, price, and quantity.")

        elif choice == '2':
            
            try:
                p_id = int(input("Enter the product ID to update stock: "))
                new_qty = int(input("Enter the new stock quantity: "))
                inventory.update_stock(p_id, new_qty)
            except ValueError:
                print("Invalid input. Please enter a number for ID and quantity.")

        elif choice == '3':
            
            try:
                p_id = int(input("Enter the product ID to find: "))
                product = inventory.find_product_by_id(p_id)
                if product:
                    print("--- Product Found ---")
                    print(product.get_summary())
                else:
                    print("Product not found.")
            except ValueError:
                print("Invalid ID. Please enter a number.")

        elif choice == '4':
            
         inventory.list_all_products()

        elif choice == '5':
            
            print("Exiting the Inventory System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
     main_menu()
