from models.product import Product

class Catalog:
    """Каталог доступных товаров для заказа."""

    def __init__(self):
        self._products = [
            Product("Компьютерная мышь Logitech", 1200.00),
            Product("Коврик для мыши тканевый", 450.00),
            Product("Наушники беспроводные Sony", 5500.00),
            Product("Механическая клавиатура", 3500.00),
            Product("Веб-камера Logitech C270", 2800.00),
            Product("USB-хаб на 4 порта", 750.00),
            Product("Подставка для ноутбука с охлаждением", 1900.00),
        ]

    def get_products(self) -> list[Product]:
        """Возвращает список всех товаров в каталоге."""
        return self._products

    def get_product_by_index(self, index: int) -> Product:
        """Возвращает товар по его порядковому номеру."""
        if index < 0 or index >= len(self._products):
            raise ValueError("Товара с таким номером нет в каталоге")
        return self._products[index]