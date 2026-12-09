from models.client import Client
from models.courier import Courier
from models.order import OrderStatus
from models.order_item import OrderItem
from models.delivery_metod import (
    StandardDelivery,
    ExpressDelivery,
    PickupDelivery,
)
from services.order_service import OrderService
from services.catalog import Catalog

class ConsoleUI:
    """Консольный интерфейс. Отвечает только за ввод/вывод."""

    DELIVERY_METHODS = {
        "1": StandardDelivery(),
        "2": ExpressDelivery(),
        "3": PickupDelivery(),
    }

    STATUSES = {
        "1": OrderStatus.CREATED,
        "2": OrderStatus.PROCESSING,
        "3": OrderStatus.DELIVERING,
        "4": OrderStatus.COMPLETED,
        "5": OrderStatus.CANCELLED,
    }

    def __init__(self, service: OrderService):
        self._service = service
        self._catalog = Catalog()
        self._current_client: Client | None = None

    def run(self) -> None:
        print("=== Консольный симулятор службы доставки ===")
        # Блок "авторизации"
        print("\n--- Вход в систему ---")
        while self._current_client is None:
            try:
                name = input("Введите ваше имя: ")
                phone = input("Введите ваш телефон: ")
                self._current_client = Client(name, phone)
            except ValueError as e:
                print(f"Ошибка: {e}. Попробуйте снова.")

        print(f"\nДобро пожаловать, {self._current_client.name}!")
        while True:
            self._print_menu()
            choice = input("Выберите действие: ").strip()
            try:
                if choice == "1":
                    self._create_order()
                elif choice == "2":
                    self._show_orders()
                elif choice == "3":
                    self._choose_delivery()
                elif choice == "4":
                    self._assign_courier()
                elif choice == "5":
                    self._change_status()
                elif choice == "6":
                    self._edit_order()
                elif choice == "0":
                    print("До свидания!")
                    break
                else:
                    print("Неизвестная команда. Попробуйте снова.")
            except ValueError as e:
                print(f"Ошибка: {e}")
            except Exception as e:
                print(f"Непредвиденная ошибка: {e}")

    @staticmethod
    def _print_menu() -> None:
        print("\nМеню:")
        print("1 - Создать новый заказ")
        print("2 - Показать список заказов")
        print("3 - Выбрать способ доставки")
        print("4 - Назначить курьера")
        print("5 - Изменить статус заказа")
        print("6 - Редактировать заказ (добавить/удалить товар)")
        print("0 - Выйти")

    def _read_int(self, prompt: str, min_value: int = 1) -> int:
        raw = input(prompt).strip()
        if not raw.isdigit():
            raise ValueError("Ожидается целое положительное число")
        value = int(raw)
        if value < min_value:
            raise ValueError(f"Значение должно быть не меньше {min_value}")
        return value

    def _read_float(self, prompt: str) -> float:
        raw = input(prompt).strip().replace(",", ".")
        try:
            value = float(raw)
        except ValueError:
            raise ValueError("Ожидается число (например, 199.90)")
        if value < 0:
            raise ValueError("Число не может быть отрицательным")
        return value

    def _create_order(self) -> None:
        print("\n--- Создание заказа ---")
        if self._current_client is None:
            raise ValueError("Сначала войдите в систему")

        address = input("Адрес доставки: ")

        # Передаем текущего клиента и адрес в сервис
        order = self._service.create_order(self._current_client, address)
        print(f"\nЗаказ №{order.number} создан.")

        while True:
            # Выводим каталог
            print("\nДоступные товары:")
            products = self._catalog.get_products()
            for i, product in enumerate(products, start=1):
                print(f"  {i}. {product}")
            print("  0. Завершить добавление товаров")

            try:
                choice = self._read_int("Выберите номер товара: ", min_value=0)
                if choice == 0:
                    break

                # Получаем товар из каталога (индекс с 0)
                product = self._catalog.get_product_by_index(choice - 1)

                # Спрашиваем только количество
                quantity = self._read_int("Количество: ")

                # Создаем позицию заказа на основе товара из каталога
                item = OrderItem(product.title, quantity, product.price)
                order.add_item(item)
                print(f"Товар '{product.title}' добавлен в заказ.")

            except ValueError as e:
                print(f"Ошибка: {e}")

        print("\nИтоговое состояние заказа:")
        print(order.info())

    def _edit_order(self) -> None:
        number = self._read_int("Номер заказа для редактирования: ")
        order = self._service.get_order(number)

        # Проверяем статус. Редактировать можно только "Созданные" заказы.
        # (Эта проверка уже есть внутри Order, но лучше сразу предупредить пользователя)
        if order.status.value != "Создан":
            raise ValueError("Редактировать можно только заказы в статусе 'Создан'")

        while True:
            print(f"\n--- Редактирование заказа №{number} ---")
            # Выводим текущие позиции с номерами
            if not order.items:
                print("В заказе пока нет товаров.")
            else:
                print("Текущие товары:")
                for i, item in enumerate(order.items, start=1):
                    print(f"  {i}. {item}")

            print("\nЧто вы хотите сделать?")
            print("1 - Добавить товар")
            print("2 - Удалить товар")
            print("0 - Вернуться в главное меню")

            choice = input("Выберите действие: ").strip()

            if choice == "0":
                print("Выход из режима редактирования.")
                print(order.info())  # Показываем итоговое состояние
                break


            elif choice == "1":

                # Логика добавления товара из каталога

                try:

                    # Выводим каталог

                    print("\nДоступные товары:")

                    products = self._catalog.get_products()

                    for i, product in enumerate(products, start=1):
                        print(f"  {i}. {product}")

                    print("  0. Отмена")

                    choice_item = self._read_int("Выберите номер товара: ", min_value=0)

                    if choice_item == 0:
                        continue

                    product = self._catalog.get_product_by_index(choice_item - 1)

                    quantity = self._read_int("Количество: ")

                    item = OrderItem(product.title, quantity, product.price)

                    self._service.add_item(number, item)

                    print(f"Товар '{product.title}' добавлен в заказ.")

                except ValueError as e:

                    print(f"Ошибка: {e}")

            elif choice == "2":
                # Логика удаления товара
                if not order.items:
                    print("Нечего удалять, заказ пуст.")
                    continue
                try:
                    # Просим номер товара (с 1), отнимаем 1 для Python (с 0)
                    item_idx = self._read_int("Номер товара для удаления: ") - 1
                    self._service.remove_item(number, item_idx)
                except ValueError as e:
                    print(f"Ошибка: {e}")
            else:
                print("Неизвестная команда. Попробуйте снова.")

    def _show_orders(self) -> None:
        orders = self._service.orders
        if not orders:
            print("Список заказов пуст.")
            return
        print("\n--- Список заказов ---")
        for order in orders:
            print(order.info())
            print("-" * 40)

    def _choose_delivery(self) -> None:
        number = self._read_int("Номер заказа: ")
        order = self._service.get_order(number)
        print("Доступные способы доставки:")
        for key, method in self.DELIVERY_METHODS.items():
            cost = method.calculate_cost(order.total)
            print(
                f"  {key}. {method.get_name()} — {cost:.2f} руб., "
                f"срок: {method.calculate_term()}"
            )
        key = input("Выберите способ доставки: ").strip()
        method = self.DELIVERY_METHODS.get(key)
        if method is None:
            raise ValueError("Неизвестный способ доставки")
        order.set_delivery_method(method)
        cost = method.calculate_cost(order.total)
        print(
            f"Способ доставки выбран: {method.get_name()}. "
            f"Стоимость: {cost:.2f} руб. Срок: {method.calculate_term()}"
        )

    def _assign_courier(self) -> None:
        number = self._read_int("Номер заказа: ")
        order = self._service.get_order(number)
        if order.delivery_method is None:
            raise ValueError("Сначала выберите способ доставки")
        if not order.delivery_method.requires_courier():
            raise ValueError("Для самовывоза курьер не требуется")
        name = input("Имя курьера: ")
        phone = input("Телефон курьера: ")
        courier = Courier(name, phone)
        order.assign_courier(courier)
        print(f"Назначен {courier}.")

    def _change_status(self) -> None:
        number = self._read_int("Номер заказа: ")
        order = self._service.get_order(number)
        print(f"Текущий статус: {order.status.value}")
        print("Доступные статусы:")
        for key, status in self.STATUSES.items():
            print(f"  {key}. {status.value}")
        key = input("Выберите новый статус: ").strip()
        status = self.STATUSES.get(key)
        if status is None:
            raise ValueError("Неизвестный статус")
        order.change_status(status)
        print("Статус обновлён.")
        print(order.info())