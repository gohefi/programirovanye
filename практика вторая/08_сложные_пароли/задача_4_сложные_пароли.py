"""Генератор надёжных паролей с настройками и интерфейсом командной строки."""

import secrets
import string


def generate_password(
    length: int = 16,
    lowercase: bool = True,
    uppercase: bool = True,
    digits: bool = True,
    symbols: bool = True,
) -> str:
    """Создать случайный пароль, включающий каждый выбранный класс символов."""
    groups = []
    if lowercase:
        groups.append(string.ascii_lowercase)
    if uppercase:
        groups.append(string.ascii_uppercase)
    if digits:
        groups.append(string.digits)
    if symbols:
        groups.append("!@#$%^&*()-_=+[]{};:,.?/")

    if not groups:
        raise ValueError("Включите хотя бы один тип символов.")
    if length < len(groups):
        raise ValueError("Длина должна быть не меньше числа выбранных типов символов.")
    alphabet = "".join(groups)
    password_chars = [secrets.choice(group) for group in groups]
    password_chars.extend(secrets.choice(alphabet) for _ in range(length - len(groups)))
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def _ask_yes_no(prompt: str, default: bool) -> bool:
    """Спросить настройку да/нет; пустой ввод выбирает значение по умолчанию."""
    suffix = "Д/н" if default else "д/Н"
    answer = input(f"{prompt} ({suffix}): ").strip().lower()
    if not answer:
        return default
    if answer in {"д", "да", "y", "yes"}:
        return True
    if answer in {"н", "нет", "n", "no"}:
        return False
    raise ValueError("Ответьте «д» или «н».")


def main() -> None:
    """Собрать настройки и напечатать сгенерированный пароль."""
    print("╔══════════════════════════════╗")
    print("║      ГЕНЕРАТОР ПАРОЛЕЙ       ║")
    print("╚══════════════════════════════╝")
    try:
        length = int(input("Длина пароля [16]: ").strip() or "16")
        lowercase = _ask_yes_no("Добавить строчные буквы?", True)
        uppercase = _ask_yes_no("Добавить заглавные буквы?", True)
        digits = _ask_yes_no("Добавить цифры?", True)
        symbols = _ask_yes_no("Добавить специальные символы?", True)
        password = generate_password(length, lowercase, uppercase, digits, symbols)
        print(f"\nВаш пароль: {password}")
    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
