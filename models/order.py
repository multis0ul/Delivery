from enum import Enum
from models.client import Client
from models.courier import Courier
from models.order_item import OrderItem
from models.delivery_metod import DeliveryMethod


class OrderStatus(Enum):
    CREATED = "Создан"
    PROCESSING = "В обработке"
    DELIVERING = "Доставляется"
    COMPLETED = "Завершён"
    CANCELLED = "Отменён"


ALLOWED_TRANSITIONS = {
    OrderStatus.CREATED: {OrderStatus.PROCESSING, OrderStatus.CANCELLED},
    OrderStatus.PROCESSING: {OrderStatus.DELIVERING, OrderStatus.CANCELLED},
    OrderStatus.DELIVERING: {OrderStatus.COMPLETED, OrderStatus.CANCELLED},
    OrderStatus.COMPLETED: set(),
    OrderStatus.CANCELLED: set(),
}


class Order:
    """Заказ с инкапсулированным состоянием."""

    def __init__(self, number: int, client: Client, address: str):
        if not address.strip():
            raise ValueError("Адрес доставки не может быть пустым")

        self._number = number
        self._client = client
        self._address = address.strip()  # Сохраняем адрес
        self._items: list[OrderItem] = []
        self._delivery_method: DeliveryMethod | None = None
        self._courier: Courier | None = None
        self._status = OrderStatus.CREATED

    @property
    def number(self) -> int:
        return self._number

    @property
    def client(self) -> Client:
        return self._client

    @property
    def address(self) -> str:  # <--- НОВОЕ СВОЙСТВО
        return self._address

    @property
    def items(self) -> list[OrderItem]:
        return list(self._items)

    @property
    def delivery_method(self) -> DeliveryMethod | None:
        return self._delivery_method

    @property
    def courier(self) -> Courier | None:
        return self._courier

    @property
    def status(self) -> OrderStatus:
        return self._status

    @property
    def total(self) -> float:
        return sum(item.total for item in self._items)

    def add_item(self, item: OrderItem) -> None:
        if self._status in (OrderStatus.COMPLETED, OrderStatus.CANCELLED):
            raise ValueError("Нельзя добавлять позиции в завершённый или отменённый заказ")
        self._items.append(item)

    def remove_item(self, item_index: int) -> None:
        if self._status != OrderStatus.CREATED:
            raise ValueError("Удалять товары можно только из заказа в статусе 'Создан'")
        if item_index < 0 or item_index >= len(self._items):
            raise ValueError("Товара с таким номером нет в заказе")
        removed_item = self._items.pop(item_index)
        print(f"Товар '{removed_item.title}' удален из заказа.")

    def set_delivery_method(self, method: DeliveryMethod) -> None:
        if self._status in (OrderStatus.COMPLETED, OrderStatus.CANCELLED):
            raise ValueError("Нельзя изменить способ доставки у завершённого/отменённого заказа")
        self._delivery_method = method

    def assign_courier(self, courier: Courier) -> None:
        if self._delivery_method is None:
            raise ValueError("Сначала выберите способ доставки")
        if not self._delivery_method.requires_courier():
            raise ValueError("Для этого способа доставки курьер не требуется")
        self._courier = courier

    def change_status(self, new_status: OrderStatus) -> None:
        allowed = ALLOWED_TRANSITIONS.get(self._status, set())
        if new_status not in allowed:
            raise ValueError(
                f"Недопустимый переход статуса: {self._status.value} -> {new_status.value}"
            )
        if new_status == OrderStatus.DELIVERING and self._delivery_method is None:
            raise ValueError("Нельзя начать доставку без выбранного способа доставки")
        if (
                new_status == OrderStatus.DELIVERING
                and self._delivery_method.requires_courier()
                and self._courier is None
        ):
            raise ValueError("Для начала доставки требуется назначить курьера")
        self._status = new_status

    def info(self) -> str:
        lines = [
            f"Заказ №{self._number} | Статус: {self._status.value}",
            f"Клиент: {self._client}",
            f"Адрес доставки: {self._address}",  # <--- АДРЕС В ВЫВОДЕ
            f"Позиции ({len(self._items)}):",
        ]
        if self._items:
            lines.extend(f"  - {item}" for item in self._items)
        else:
            lines.append("  (нет позиций)")
        lines.append(f"Сумма товаров: {self.total:.2f} руб.")
        if self._delivery_method:
            cost = self._delivery_method.calculate_cost(self.total)
            lines.append(
                f"Доставка: {self._delivery_method.get_name()} "
                f"({cost:.2f} руб., срок: {self._delivery_method.calculate_term()})"
            )
        else:
            lines.append("Доставка: не выбрана")
        lines.append(f"Курьер: {self._courier if self._courier else 'не назначен'}")
        return "\n".join(lines)