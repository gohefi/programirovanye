"""Конвертация чисел в римскую систему и обратно (диапазон 1–3999)."""

ROMAN_VALUES = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)


def to_roman(number: int) -> str:
    """Преобразовать целое число от 1 до 3999 в римскую запись."""
    valid_type = isinstance(number, int) and not isinstance(number, bool)
    if not valid_type or not 1 <= number <= 3999:
        raise ValueError("Введите целое число от 1 до 3999.")
    result = []
    for value, numeral in ROMAN_VALUES:
        count, number = divmod(number, value)
        result.append(numeral * count)
    return "".join(result)


def from_roman(numeral: str) -> int:
    """Преобразовать корректную каноническую римскую запись в целое число."""
    numeral = numeral.strip().upper()
    if not numeral:
        raise ValueError("Римская запись не должна быть пустой.")

    values = {symbol: value for value, symbol in ROMAN_VALUES if len(symbol) == 1}
    total = 0
    index = 0
    while index < len(numeral):
        if numeral[index] not in values:
            raise ValueError(f"Недопустимый римский символ: {numeral[index]}")
        has_next = index + 1 < len(numeral)
        next_value = values.get(numeral[index + 1], 0) if has_next else 0
        if next_value > values[numeral[index]]:
            if numeral[index:index + 2] not in {"IV", "IX", "XL", "XC", "CD", "CM"}:
                raise ValueError("Некорректная римская запись.")
            total += values[numeral[index + 1]] - values[numeral[index]]
            index += 2
        else:
            total += values[numeral[index]]
            index += 1

    if not 1 <= total <= 3999 or to_roman(total) != numeral:
        raise ValueError("Некорректная римская запись.")
    return total


def main() -> None:
    """Предложить выбрать направление конвертации."""
    print("1 — обычное число → римское; 2 — римское → обычное")
    choice = input("Выберите действие: ").strip()
    try:
        if choice == "1":
            print(to_roman(int(input("Введите число: "))))
        elif choice == "2":
            print(from_roman(input("Введите римское число: ")))
        else:
            print("Выберите 1 или 2.")
    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
