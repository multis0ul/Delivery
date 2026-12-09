import re

NAME_PATTERN = re.compile(r"^[А-Яа-яЁёA-Za-z\s\-]+$")
PHONE_PATTERN = re.compile(r"^[\d\s\+\-\(\)]+$")


class Client:
    """Клиент службы доставки."""

    def __init__(self, name: str, phone: str):
        name_stripped = name.strip()
        phone_stripped = phone.strip()

        if not name_stripped:
            raise ValueError("Имя клиента не может быть пустым")
        if not NAME_PATTERN.fullmatch(name_stripped):
            raise ValueError("Имя может содержать только буквы, пробелы и дефисы")

        if not PHONE_PATTERN.fullmatch(phone_stripped):
            raise ValueError("Телефон может содержать только цифры и символы + - ( )")

        self._name = name_stripped
        self._phone = phone_stripped

    @property
    def name(self) -> str:
        return self._name

    @property
    def phone(self) -> str:
        return self._phone

    def __str__(self) -> str:
        return f"{self._name} ({self._phone})"