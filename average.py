"""Калькулятор середнього бала за 12-бальною шкалою."""

from decimal import Decimal, ROUND_HALF_UP


def average_grade(text):
    tokens = text.split()
    if not tokens:
        raise ValueError("Введіть хоча б одну оцінку.")
    if not all(token.isascii() and token.isdecimal() for token in tokens):
        raise ValueError("Вводьте цілі оцінки через пробіл.")
    grades = [int(token) for token in tokens]
    if not all(1 <= grade <= 12 for grade in grades):
        raise ValueError("Кожна оцінка має бути від 1 до 12.")
    mean = Decimal(sum(grades)) / Decimal(len(grades))
    return mean.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    try:
        text = input("Оцінки через пробіл: ")
        print(f"Середній бал: {average_grade(text)}")
    except ValueError as error:
        raise SystemExit(str(error))
