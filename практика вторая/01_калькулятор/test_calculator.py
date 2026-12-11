"""Тесты калькулятора, включая обязательный тест сложения из задачи 3."""

import unittest

from calculator import add, divide, multiply, subtract


class CalculatorTests(unittest.TestCase):
    """Проверки основных арифметических операций."""

    def test_addition(self) -> None:
        """Сложение возвращает сумму аргументов."""
        self.assertEqual(add(2, 3), 5)

    def test_subtraction(self) -> None:
        self.assertEqual(subtract(7, 2), 5)

    def test_multiplication(self) -> None:
        self.assertEqual(multiply(4, 3), 12)

    def test_division(self) -> None:
        self.assertEqual(divide(12, 3), 4)

    def test_division_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)


if __name__ == "__main__":
    unittest.main()
