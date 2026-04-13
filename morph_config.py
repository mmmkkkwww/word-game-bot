import pymorphy3

morph = pymorphy3.MorphAnalyzer()

def is_valid_word(word: str) -> bool:
    parsed = morph.parse(word)[0]
    is_noun = 'NOUN' in parsed.tag
    is_singular = 'sing' in parsed.tag
    is_valid_form = (
        '-' not in parsed.normal_form and
        ' ' not in parsed.normal_form and
        not any(c.isdigit() for c in word)
    )
    return is_noun and is_singular and is_valid_form
