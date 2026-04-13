import random
from collections import Counter

ALPHABET = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'

def new_letters(n):
    return [random.choice(ALPHABET) for _ in range(n)]

def contains_letters_exact(word: str, letters: list[str]) -> bool:
    word_counts = Counter(word.lower())
    letter_counts = Counter(letter.lower() for letter in letters)
    return all(word_counts[char] >= count for char, count in letter_counts.items())
