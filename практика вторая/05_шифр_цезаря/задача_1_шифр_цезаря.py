"""Шифрование и дешифрование шифром Цезаря для русского и английского текстов."""

import string

RUSSIAN_ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
ENGLISH_ALPHABET = string.ascii_lowercase


def detect_language(text: str) -> str:
    """Определить язык текста по встречающимся кириллическим/латинским буквам."""
    has_russian = any(char.lower() in RUSSIAN_ALPHABET for char in text)
    has_english = any(char.lower() in ENGLISH_ALPHABET for char in text)
    if has_russian and has_english:
        return "mixed"
    if has_russian:
        return "русский"
    if has_english:
        return "английский"
    raise ValueError("В тексте нет букв русского или английского алфавита.")


def _shift_char(char: str, shift: int) -> str:
    """Сдвинуть букву в её алфавите, оставив регистр и прочие символы."""
    if char.lower() in RUSSIAN_ALPHABET:
        alphabet = RUSSIAN_ALPHABET
    else:
        alphabet = ENGLISH_ALPHABET
    index = alphabet.find(char.lower())
    if index < 0:
        return char
    shifted = alphabet[(index + shift) % len(alphabet)]
    return shifted.upper() if char.isupper() else shifted


def encrypt(text: str, shift: int = 3) -> str:
    """Зашифровать текст; русские и английские буквы сдвигать в своих алфавитах."""
    detect_language(text)
    return "".join(_shift_char(char, shift) for char in text)


def decrypt(text: str, shift: int = 3) -> str:
    """Расшифровать текст с заданным сдвигом."""
    detect_language(text)
    return "".join(_shift_char(char, -shift) for char in text)


def main() -> None:
    """Предоставить простой интерактивный интерфейс шифрования."""
    text = input("Введите текст: ")
    try:
        language = detect_language(text)
        print(f"Определённый язык: {language}")
        action = input("Шифровать или дешифровать? (ш/д): ").strip().lower()
        shift = int(input("Шаг сдвига [3]: ").strip() or "3")
        if action == "ш":
            result = encrypt(text, shift)
        elif action == "д":
            result = decrypt(text, shift)
        else:
            print("Выберите «ш» или «д».")
            return
        print(f"Результат: {result}")
    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
