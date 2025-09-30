class Vehicle:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        self.is_available = True
        
    def sell(self):
        if self.is_available:
            self.is_available = False
            print(f"El vehículo {self.brand} {self.model} ha sido vendido")
        else:
            print(f"El vehículo {self.brand} {self.model} no está disponible")

    def check_availability(self):
        return self.is_available

    def get_price(self):
        return self.price
    
    def start_engine(self):
        """
        notImplementedError: Este método debe ser implementado por subclases
         Si una subclase no implementa este método, se lanzará un error al intentar llamarlo.
        """
        raise NotImplementedError("Este método debe ser implementado por subclases")
    def stop_engine(self):
        raise NotImplementedError("Este método debe ser implementado por subclases")
    
class Car(Vehicle):
    def start_engine(self):
        if not self.is_available:
            print(f"El motor del auto {self.brand} {self.model} no puede arrancar porque el auto no está disponible")
        else:
            print(f"El motor del auto {self.brand} {self.model} ha sido encendido")

    def stop_engine(self):
        if not self.is_available:
            print(f"El motor del auto {self.brand} {self.model} no puede apagarse porque el auto no está disponible")
        else:
            print(f"El motor del auto {self.brand} {self.model} ha sido apagado")
class Motorcycle(Vehicle):
    def start_engine(self):
        if not self.is_available:
            print(f"El motor de la moto {self.brand} {self.model} no puede arrancar porque la moto no está disponible")
        else:
            print(f"El motor de la moto {self.brand} {self.model} ha sido encendido")

    def stop_engine(self):
        if not self.is_available:
            print(f"El motor de la moto {self.brand} {self.model} no puede apagarse porque la moto no está disponible")
        else:
            print(f"El motor de la moto {self.brand} {self.model} ha sido apagado")
            
car1 = Car("Toyota", "Corolla", 20000)
car2 = Car("Honda", "Civic", 22000)
moto1 = Motorcycle("Yamaha", "MT-07", 7500)
moto2 = Motorcycle("Kawasaki", "Ninja 400", 5000)

car1.start_engine()  # El motor del auto Toyota Corolla ha sido encendido
car1.stop_engine()   # El motor del auto Toyota Corolla ha sido apagado
car1.sell()         # El vehículo Toyota Corolla ha sido vendido
car1.start_engine()  # El motor del auto Toyota Corolla no puede arrancar porque el
