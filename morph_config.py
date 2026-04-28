import re
import pymorphy3

morph = pymorphy3.MorphAnalyzer()

def is_valid_word(word: str) -> bool:
    if not re.fullmatch(r"[а-яёА-ЯЁ-]+", word):
        return False

    parses = morph.parse(word)

    for p in parses:
        is_noun = p.tag.POS == 'NOUN'
        is_singular = 'sing' in p.tag
        is_known = p.is_known
        is_good_score = p.score > 0.3

        is_valid_form = (
            '-' not in p.normal_form and
            ' ' not in p.normal_form
        )

        if is_noun and is_singular and is_known and is_good_score and is_valid_form:
            return True

    return False
