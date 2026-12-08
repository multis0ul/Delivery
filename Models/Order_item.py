class OrderItem:
    """Позиция заказа: товар, количество, цена."""

    def __init__(self, title: str, quantity: int, price: float):
        if not title.strip():
            raise ValueError("Название товара не может быть пустым")
        if quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._title = title.strip()
        self._quantity = quantity
        self._price = price

    @property
    def title(self) -> str:
        return self._title

    @property
    def quantity(self) -> int:
        return self._quantity

    @property
    def price(self) -> float:
        return self._price

    @property
    def total(self) -> float:
        return self._quantity * self._price

    def __str__(self) -> str:
        return f"{self._title} x{self._quantity} = {self.total:.2f} руб."