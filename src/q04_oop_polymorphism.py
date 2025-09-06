# q04_oop_polymorphism.py
class Book:
    def __init__(self, title: str, author: str, price: float):
        self.title = title
        self.author = author
        self.price = float(price)

    def get_details(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price:.2f}"

class EBook(Book):
    def __init__(self, title: str, author: str, price: float, file_size: float):
        super().__init__(title, author, price)
        self.file_size = float(file_size)

    def get_details(self) -> str:
        return f"{super().get_details()}, File Size: {self.file_size}MB"

def print_details(obj):
    if not hasattr(obj, "get_details"):
        print("Object has no get_details method")
    else:
        print(obj.get_details())

if __name__ == "__main__":
    items = [
        Book("The Mythical Man-Month", "Fred Brooks", 350.0),
        EBook("Deep Learning", "Ian Goodfellow", 2500.0, 5.2),
        Book("Design Patterns", "Gamma et al.", 999.0),
    ]
    for it in items:
        print_details(it)
