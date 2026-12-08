class Client:
    """Клиент службы доставки."""

    def __init__(self, name: str, phone: str):
        if not name.strip():
            raise ValueError("Имя клиента не может быть пустым")
        if not phone.strip():
            raise ValueError("Телефон клиента не может быть пустым")
        self._name = name.strip()
        self._phone = phone.strip()

    @property
    def name(self) -> str:
        return self._name

    @property
    def phone(self) -> str:
        return self._phone

    def __str__(self) -> str:
        return f"{self._name} ({self._phone})"