"""Небольшой калькулятор для задач 1, 3 и 4 из раздела настройки рабочего места."""


def add(first: float, second: float) -> float:
    """Вернуть сумму двух чисел."""
    return first + second


def subtract(first: float, second: float) -> float:
    """Вычесть второе число из первого."""
    return first - second


def multiply(first: float, second: float) -> float:
    """Перемножить два числа."""
    return first * second


def divide(dividend: float, divisor: float) -> float:
    """Разделить делимое на делитель; сообщить об ошибке при делении на ноль."""
    if divisor == 0:
        raise ZeroDivisionError("На ноль делить нельзя.")
    return dividend / divisor


def main() -> None:
    """Прочитать два числа и действие, затем вывести результат вычисления."""
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    try:
        first = float(input("Первое число: "))
        operation = input("Действие (+, -, *, /): ").strip()
        second = float(input("Второе число: "))
        if operation not in operations:
            print("Неизвестное действие.")
            return
        print(f"Результат: {operations[operation](first, second)}")
    except ValueError:
        print("Введите числа в правильном формате.")
    except ZeroDivisionError as error:
        print(error)


if __name__ == "__main__":
    main()
