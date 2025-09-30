"""Ejemplo del uso de SUPER"""
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hola, mi nombre es {self.name} y tengo {self.age} años.")

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # Llama al constructor de la clase base (Person)
        self.student_id = student_id

    def study(self):
        print(f"{self.name} está estudiando.")
    
    def greet(self):
        super().greet()  # Llama al método greet de la clase base (Person)
        print(f"Soy un estudiante con ID: {self.student_id}")