from Services.Order_service import OrderService
from UI.console_ui import ConsoleUI


def main() -> None:
    service = OrderService()
    ui = ConsoleUI(service)
    ui.run()


if __name__ == "__main__":
    main()
