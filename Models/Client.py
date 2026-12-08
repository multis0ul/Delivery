import re

# Разрешаем русские/английские буквы, пробелы и дефисы
NAME_PATTERN = re.compile(r"^[А-Яа-яЁёA-Za-z\s\-]+$")
# Разрешаем цифры, пробелы, плюс, минус и скобки
PHONE_PATTERN = re.compile(r"^[\d\s\+\-\(\)]+$")


class Client:
    """Клиент службы доставки."""

    def __init__(self, name: str, phone: str, address: str):
        name_stripped = name.strip()
        phone_stripped = phone.strip()
        address_stripped = address.strip()

        # Проверка имени
        if not name_stripped:
            raise ValueError("Имя клиента не может быть пустым")
        if not NAME_PATTERN.fullmatch(name_stripped):
            raise ValueError("Имя может содержать только буквы, пробелы и дефисы (без цифр)")

        # Проверка телефона
        if not PHONE_PATTERN.fullmatch(phone_stripped):
            raise ValueError("Телефон может содержать только цифры и символы + - ( )")

        # Проверка адреса
        if not address_stripped:
            raise ValueError("Адрес клиента не может быть пустым")

        self._name = name_stripped
        self._phone = phone_stripped
        self._address = address_stripped

    @property
    def name(self) -> str:
        return self._name

    @property
    def phone(self) -> str:
        return self._phone

    @property
    def address(self) -> str:
        return self._address

    def __str__(self) -> str:
        return f"{self._name} ({self._phone}), адрес: {self._address}"