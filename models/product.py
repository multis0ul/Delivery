class Product:
    """Товар в каталоге (справочнике)."""

    def __init__(self, title: str, price: float):
        if not title.strip():
            raise ValueError("Название товара не может быть пустым")
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._title = title.strip()
        self._price = price

    @property
    def title(self) -> str:
        return self._title

    @property
    def price(self) -> float:
        return self._price

    def __str__(self) -> str:
        return f"{self._title} — {self._price:.2f} руб."