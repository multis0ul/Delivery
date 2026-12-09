from models.client import Client
from models.courier import Courier
from models.order import Order, OrderStatus
from models.order_item import OrderItem
from models.delivery_metod import DeliveryMethod


class OrderService:
    """Сервис управления заказами."""

    def __init__(self):
        self._orders: dict[int, Order] = {}
        self._next_number = 1

    @property
    def orders(self) -> list[Order]:
        return list(self._orders.values())

    def create_order(self, client: Client, address: str) -> Order: # <--- АРГУМЕНТ ADDRESS
        order = Order(self._next_number, client, address)
        self._orders[self._next_number] = order
        self._next_number += 1
        return order

    def get_order(self, number: int) -> Order:
        order = self._orders.get(number)
        if order is None:
            raise ValueError(f"Заказ №{number} не найден")
        return order

    def add_item(self, order_number: int, item: OrderItem) -> None:
        self.get_order(order_number).add_item(item)

    def remove_item(self, order_number: int, item_index: int) -> None:
        self.get_order(order_number).remove_item(item_index)

    def set_delivery(self, order_number: int, method: DeliveryMethod) -> None:
        self.get_order(order_number).set_delivery_method(method)

    def assign_courier(self, order_number: int, courier: Courier) -> None:
        self.get_order(order_number).assign_courier(courier)

    def change_status(self, order_number: int, status: OrderStatus) -> None:
        self.get_order(order_number).change_status(status)