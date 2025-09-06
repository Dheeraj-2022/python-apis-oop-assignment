# q02_oop_encapsulation.py
class Book:
    def __init__(self, title: str, author: str, price: float, discount: float = 0.1):
        self.title = title
        self.author = author
        self.price = float(price)
        self._discount = None
        self.discount = discount

    @property
    def discount(self) -> float:
        return self._discount

    @discount.setter
    def discount(self, value: float) -> None:
        if not isinstance(value, (int, float)):
            raise TypeError("discount must be a number")
        if value < 0.0 or value > 0.9:
            raise ValueError("discount must be between 0.0 and 0.9 inclusive")
        self._discount = float(value)

    def get_price_after_discount(self) -> float:
        return round(self.price * (1.0 - self.discount), 2)

    def get_details(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price:.2f}, Discount: {self.discount:.2f}"

if __name__ == "__main__":
    book = Book("Refactoring", "Martin Fowler", 1200.0)
    print(book.get_details())
    print("Price after default discount:", book.get_price_after_discount())
    book.discount = 0.25
    print("Updated discount set to 0.25")
    print("Price after discount:", book.get_price_after_discount())
