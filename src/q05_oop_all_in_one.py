# q05_oop_all_in_one.py
class Author:
    def __init__(self, name: str, nationality: str):
        self.name = name
        self.nationality = nationality

    def __str__(self):
        return f"{self.name} ({self.nationality})"

class Book:
    def __init__(self, title: str, author: Author, price: float, discount: float = 0.0):
        self.title = title
        self.author = author
        self.price = float(price)
        self._discount = float(discount)

    def get_price_after_discount(self) -> float:
        return round(self.price * (1.0 - self._discount), 2)

    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author.name == other.author.name

    def __str__(self):
        return f"'{self.title}' by {self.author}"

    @classmethod
    def from_dict(cls, data: dict):
        author = Author(data["author"], data.get("nationality", "Unknown"))
        return cls(data["title"], author, data["price"], data.get("discount", 0.0))

class EBook(Book):
    def __init__(self, title: str, author: Author, price: float, file_size: float, discount: float = 0.0):
        super().__init__(title, author, price, discount)
        self.file_size = float(file_size)

    def __str__(self):
        return f"EBook: {self.title} ({self.file_size}MB)"

if __name__ == "__main__":
    author = Author("Robert C. Martin", "USA")
    b1 = Book("Clean Code", author, 799.0, 0.1)
    b2 = Book.from_dict({"title": "Clean Code", "author": "Robert C. Martin", "price": 799.0})
    ebook = EBook("Clean Architecture", author, 899.0, 3.0, discount=0.15)

    print(b1)
    print("Discounted price:", b1.get_price_after_discount())
    print("Equality check:", b1 == b2)
    print(ebook)
