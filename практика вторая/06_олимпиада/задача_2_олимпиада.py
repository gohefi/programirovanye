"""Проверка, вошёл ли результат участника олимпиады в тройку лучших."""


def check_winners(scores: list[int], student_score: int) -> None:
    """Напечатать сообщение в зависимости от места участника; ничего не возвращать."""
    top_three = sorted(scores, reverse=True)[:3]
    if student_score in top_three:
        print("Вы в тройке победителей!")
    else:
        print("Вы не попали в тройку победителей.")


if __name__ == "__main__":
    example_scores = [20, 48, 52, 38, 36, 13, 7, 41, 34, 24, 5, 51, 9, 14, 28]
    student_score = int(input("Сколько баллов набрал Стас? "))
    check_winners(example_scores, student_score)
