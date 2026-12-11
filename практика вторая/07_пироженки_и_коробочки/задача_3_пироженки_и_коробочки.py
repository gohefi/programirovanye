"""Отчёт о том, как расфасовать пирожные по коробкам на 3 или 5 штук."""


def print_pack_report(amount: int) -> None:
    """Вывести варианты фасовки от amount до 1 включительно."""
    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 1:
        raise ValueError("Количество должно быть целым числом больше единицы.")

    for number in range(amount, 0, -1):
        if number % 3 == 0 and number % 5 == 0:
            message = "расфасуем по 3 или по 5"
        elif number % 5 == 0:
            message = "расфасуем по 5"
        elif number % 3 == 0:
            message = "расфасуем по 3"
        else:
            message = "не заказываем!"
        print(f"{number} - {message}")


if __name__ == "__main__":
    try:
        print_pack_report(int(input("Количество пирожных (больше 1): ")))
    except ValueError as error:
        print(f"Ошибка: {error}")
