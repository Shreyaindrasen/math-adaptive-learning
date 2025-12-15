# puzzle_generator.py
import random
from typing import Tuple

DIFFICULTY_LEVELS = ["Easy", "Medium", "Hard"]

def generate_puzzle(difficulty: str) -> Tuple[str, int]:
    if difficulty == "Easy":
        a, b = random.randint(1, 10), random.randint(1, 10)
        op = random.choice(["+", "-"])
    elif difficulty == "Medium":
        a, b = random.randint(5, 20), random.randint(2, 12)
        op = random.choice(["+", "-", "*"])
    else:  # Hard
        a = random.randint(10, 50)
        b = random.randint(2, 20)
        op = random.choice(["+", "-", "*", "/"])

    if op == "/":
        a = a * b

    if op == "+":
        ans = a + b
    elif op == "-":
        ans = a - b
    elif op == "*":
        ans = a * b
    else:
        ans = a // b

    question = f"{a} {op} {b} = ?"
    return question, ans
