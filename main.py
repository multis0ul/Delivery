from services.order_service import OrderService
from ui.console_ui import ConsoleUI


def main() -> None:
    service = OrderService()
    ui = ConsoleUI(service)
    ui.run()


if __name__ == "__main__":
    main()
