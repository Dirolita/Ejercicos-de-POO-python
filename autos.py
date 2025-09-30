class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        self.is_available = True

    def sell(self):
        if self.is_available:
            self.is_available = False
            print(f"El auto {self.brand} {self.model} ha sido vendido")
        else:
            print(f"El auto {self.brand} {self.model} no está disponible")
    
    def check_availability(self):
        return self.is_available
    
    def get_price(self):
        return self.price

class Customer:
    def __init__(self, name):
        self.name = name
        self.purchased_cars = []
    
    def buy_car(self, car):
        if car.check_availability():
            car.sell()
            self.purchased_cars.append(car)
        else:
            print(f"El auto {car.brand} {car.model} no está disponible")
    
    def inquiere_car(self,car):
        availability = "disponible" if car.check_availability() else "no disponible"
        print(f"El auto {car.brand} {car.model} está {availability} y cuesta ${car.get_price()}")
        
class Dealership:
    def __init__(self):
        self.inventory = []
        self.customers = []
    
    def add_car(self, car):
        self.inventory.append(car)
        print(f"El auto {car.brand} {car.model} ha sido agregado al inventario")
        
    def register_customer(self, customer):
        self.customers.append(customer)
        print(f"El cliente {customer.name} ha sido registrado")
        
    def show_available_cars(self):
        print("Autos disponibles en el inventario:")
        for car in self.inventory:
            if car.check_availability():
                print(f"- {car.brand} {car.model} por ${car.price}")

Car1 = Car("Toyota", "Corolla", 20000)
Car2 = Car("Honda", "Civic", 22000) 
Customer1 = Customer("Alice")
Customer1.buy_car(Car1)  # Alice compra el Toyota Corolla
Customer1.inquiere_car(Car2)  # Alice consulta por el Honda Civic