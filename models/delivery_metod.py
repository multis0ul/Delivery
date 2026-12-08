from abc import ABC, abstractmethod


class DeliveryMethod(ABC):
    """Общий контракт для способа доставки."""

    @abstractmethod
    def get_name(self) -> str:
        """Название способа доставки."""
        ...

    @abstractmethod
    def calculate_cost(self, order_total: float) -> float:
        """Стоимость доставки с учётом суммы заказа."""
        ...

    @abstractmethod
    def calculate_term(self) -> str:
        """Ориентировочный срок доставки."""
        ...

    @abstractmethod
    def requires_courier(self) -> bool:
        """Нужен ли курьер для этого способа доставки."""
        ...


class StandardDelivery(DeliveryMethod):
    """Стандартная доставка курьером."""

    def get_name(self) -> str:
        return "Стандартная доставка"

    def calculate_cost(self, order_total: float) -> float:
        return 300.0

    def calculate_term(self) -> str:
        return "2-3 дня"

    def requires_courier(self) -> bool:
        return True


class ExpressDelivery(DeliveryMethod):
    """Экспресс-доставка."""

    def get_name(self) -> str:
        return "Экспресс-доставка"

    def calculate_cost(self, order_total: float) -> float:
        return 500.0

    def calculate_term(self) -> str:
        return "в течение 3 часов"

    def requires_courier(self) -> bool:
        return True


class PickupDelivery(DeliveryMethod):
    """Самовывоз."""

    def get_name(self) -> str:
        return "Самовывоз"

    def calculate_cost(self, order_total: float) -> float:
        return 0.0

    def calculate_term(self) -> str:
        return "самостоятельно из пункта выдачи"

    def requires_courier(self) -> bool:
        return False