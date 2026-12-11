"""Консольная игра «Виселица»."""

import random

WORDS = ("питон", "программа", "алгоритм", "функция", "переменная")
MAX_MISTAKES = 6


def play_game(word: str | None = None) -> None:
    """Провести один раунд игры, показывая прогресс после каждой попытки."""
    secret_word = (word or random.choice(WORDS)).lower()
    if not secret_word or not secret_word.isalpha():
        raise ValueError("Загаданное слово должно содержать только буквы.")

    guessed: set[str] = set()
    mistakes = 0
    print("Добро пожаловать в игру «Виселица»!")

    while mistakes < MAX_MISTAKES:
        visible = " ".join(char if char in guessed else "_" for char in secret_word)
        print(f"\nСлово: {visible}   Ошибки: {mistakes}/{MAX_MISTAKES}")
        if all(char in guessed for char in secret_word):
            print("Победа! Вы отгадали слово.")
            return

        letter = input("Назовите одну букву: ").strip().lower()
        if len(letter) != 1 or not letter.isalpha():
            print("Введите одну букву.")
            continue
        if letter in guessed:
            print("Вы уже называли эту букву.")
            continue
        guessed.add(letter)
        if letter not in secret_word:
            mistakes += 1
            print("Такой буквы нет в слове.")
        else:
            print("Есть такая буква!")

    print(f"Вы проиграли. Было загадано слово: {secret_word}")


if __name__ == "__main__":
    play_game()
