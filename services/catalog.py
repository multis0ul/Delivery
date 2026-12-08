from models.product import Product

class Catalog:
    """Каталог доступных товаров для заказа."""

    def __init__(self):
        # Здесь мы задаем базовый список товаров "из магазина"
        self._products = [
            Product("Хлеб", 50.0),
            Product("Молоко", 80.0),
            Product("Сыр", 350.0),
            Product("Яблоки", 120.0),
            Product("Кола", 150.0),
        ]

    def get_products(self) -> list[Product]:
        """Возвращает список всех товаров в каталоге."""
        return self._products

    def get_product_by_index(self, index: int) -> Product:
        """Возвращает товар по его порядковому номеру."""
        if index < 0 or index >= len(self._products):
            raise ValueError("Товара с таким номером нет в каталоге")
        return self._products[index]