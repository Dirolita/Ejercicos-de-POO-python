class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True
    def borrow(self):
        if self.available == True:
            self.available = False
            print(f"El libro {self.title} ha sido prestado")
        else:
            print(f"El libro {self.title} no esta disponible")
    
    def return_book(self):
        self.available = True
        print(f"el libro {self.title} ha sido devuelto")
        
class User:
    def __init__(self,name,user_id):
        self.name = name
        self.user_id = user_id
        self.borrowed_books = []
    
    def borrow_book(self, book):
        if book.available:
            book.borrow()
            self.borrowed_books.append(book)
        else:
            print(f"El libro {book.title} No esta disponible")
    
    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
        else:
            print(f"El libro {book.title} No esta en la lista de prestado")
            
class Library:
    def __init__(self):
        self.books = []
        self.users = []
    def add_book(self, book):
        self.books.append(book)
        print(f"El libro {book.title} ha sido agregado")
    def register_user(self, user):
        self.users.append(user)
        """name es un atributo del objeto user, lo puedo usar
         porque user es una instancia de la clase User"""
        print(f"El usuario {user.name} ha sido registrado")
    def show_available_books(self):
        print("Libros disponibles:")
        for book in self.books:
            """Llamo la funcion available del objeto book"""
            if book.available:
                print(f"- {book.title} por {book.author}")

"""
La clase Book no necesita a Library para existir. Un libro puede existir por sí solo (ejemplo: un objeto Book("1984", "Orwell")).
La clase User tampoco necesita a Library para existir. Puedes crear un usuario sin registrar todavía en ninguna librería.
Pero la clase Library sí necesita manejar Book y User.
Su método add_book() recibe un Book.
Su método register_user() recibe un User.
👉 Eso significa que Library depende de Book y User.
"""

# Ejemplo de uso
book1 = Book("1984", "George Orwell")
book2 = Book("To Kill a Mockingbird", "Harper Lee")

User1 = User("Alice", 1)
User2 = User("Bob", 2)

library = Library()
library.add_book(book1)
library.add_book(book2)
library.register_user(User1)
library.register_user(User2)
library.show_available_books()

bool1 = book1.available
print(bool1)  # True

User1.borrow_book(book1)
library.show_available_books()